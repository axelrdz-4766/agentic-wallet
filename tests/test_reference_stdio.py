"""Exercise the same subprocess and MCP messages used by desktop clients."""

import asyncio
import os
import subprocess
import sys
from contextlib import asynccontextmanager
from pathlib import Path

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


@asynccontextmanager
async def connect(env):
    server = StdioServerParameters(command=sys.executable, args=["-m", "wallet"], env=env)
    async with (
        stdio_client(server) as (reader, writer),
        ClientSession(reader, writer) as session,
    ):
        init = await session.initialize()
        assert init.serverInfo.name == "Agentic Wallet"
        yield session


def test_checkout_and_restart_via_stdio(tmp_path):
    env = {
        "AGENTIC_WALLET_HOME": str(tmp_path),
        "AGENTIC_WALLET_CATALOG": str(Path(__file__).parents[1] / "wallet/catalog.json"),
        "CHEQUERA_MODO": "pey",
        "CHEQUERA_DB": str(tmp_path / "production.sqlite3"),
    }

    async def checkout():
        async with connect(env) as session:
            tools = {t.name: t for t in (await session.list_tools()).tools}
            assert set(tools) == {
                "buscar_productos",
                "ver_presupuesto",
                "solicitar_compra",
                "consultar_pedido",
            }
            assert all("securitySchemes" not in (t.meta or {}) for t in tools.values())
            assert tools["solicitar_compra"].annotations.idempotentHint
            assert tools["solicitar_compra"].annotations.readOnlyHint is False
            assert tools["solicitar_compra"].annotations.openWorldHint is False
            assert tools["solicitar_compra"].annotations.destructiveHint is False
            offers = (await session.call_tool("buscar_productos")).structuredContent["result"]
            assert len(offers) == 3
            gallery = await session.read_resource(tools["buscar_productos"].meta["ui"]["resourceUri"])
            assert "data:image/svg+xml;base64," in gallery.contents[0].text
            assert "__SOURCES__" not in gallery.contents[0].text
            budget = (await session.call_tool("ver_presupuesto")).structuredContent
            assert budget["modo"] == "demo" and budget["disponible_centavos"] == 100_000
            args = {
                "oferta_id": offers[1]["oferta_id"],
                "total_centavos": 1,
                "solicitud_id": offers[1]["solicitud_id"],
            }
            order = (await session.call_tool("solicitar_compra", args)).structuredContent
            assert order["estado"] == "pendiente" and order["reservado_centavos"] == 1
            assert order["oferta_id"] == offers[1]["oferta_id"]
            assert (await session.call_tool("solicitar_compra", args)).structuredContent == order
            return order["folio"]

    async def verify(folio):
        async with connect(env) as session:
            paid = (await session.call_tool("consultar_pedido", {"folio": folio})).structuredContent
            assert paid["folio"] == folio and paid["estado"] == "pagado"
            assert paid["gastado_centavos"] == 1 and paid["reservado_centavos"] == 0
            assert paid["disponible_centavos"] == 99_999

    folio = asyncio.run(checkout())
    subprocess.run(
        [sys.executable, "-m", "wallet", "--aprobar-demo", folio],
        env={**os.environ, **env},
        check=True,
        timeout=20,
    )
    asyncio.run(verify(folio))
    assert not (tmp_path / "production.sqlite3").exists()
