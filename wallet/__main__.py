"""Local MCP server and simulated approval CLI."""

import argparse
import json
import os
from pathlib import Path
from typing import Annotated
from uuid import UUID

from mcp.server.fastmcp import FastMCP
from mcp.types import CallToolResult, TextContent, ToolAnnotations
from pydantic import Field

from .artwork import illustrations
from .catalog import Category, Preference, load
from .store import Store

URI = "ui://agentic-wallet/catalog.html"
READ = ToolAnnotations(readOnlyHint=True, openWorldHint=False)


def build(store: Store):
    server = FastMCP(
        "Agentic Wallet",
        instructions=(
            "Simulación local en MXN. Nunca hay pago ni envío real. Conserva el orden y los identificadores "
            "de las opciones mostradas. Solo reserva por petición explícita. El usuario decide en su terminal. "
            "Nunca ejecutes la aprobación por él. Consulta el folio antes de comunicar el estado."
        ),
    )

    @server.resource(
        URI,
        mime_type="text/html;profile=mcp-app",
        meta={"ui": {"csp": {"connectDomains": [], "resourceDomains": []}}},
    )
    def gallery() -> str:
        template = Path(__file__).with_name("catalogo.html").read_text(encoding="utf-8")
        return template.replace("__SOURCES__", json.dumps(illustrations(store.catalog)))

    @server.tool(annotations=READ, meta={"ui": {"resourceUri": URI}, "openai/outputTemplate": URI})
    def buscar_productos(
        categoria: Category | None = None,
        consulta: str = "",
        preferencia: Preference | None = None,
        pagina: Annotated[int, Field(ge=1)] = 1,
        detalle_de: str | None = None,
    ) -> CallToolResult:
        """Compara hasta tres ofertas. Usa categoria para filtrar y consulta para ordenar por afinidad.
        Avanza pagina si hay_mas. Para una ficha usa su oferta_id en detalle_de."""
        offers = store.search(categoria, consulta, preferencia, pagina, detalle_de)
        payload = {"modo": "demo", "result": offers, "ilustraciones": True}
        return CallToolResult(
            content=[TextContent(type="text", text=json.dumps(payload, ensure_ascii=False))],
            structuredContent=payload,
        )

    @server.tool(annotations=READ)
    def ver_presupuesto() -> dict[str, object]:
        """Consulta saldo y reservas del simulador en centavos de MXN."""
        return store.summary()

    @server.tool(
        annotations=ToolAnnotations(
            readOnlyHint=False, idempotentHint=True, destructiveHint=False, openWorldHint=False
        )
    )
    def solicitar_compra(
        oferta_id: str, total_centavos: Annotated[int, Field(gt=0, strict=True)], solicitud_id: UUID
    ) -> dict[str, object]:
        """Reserva diez minutos. Copia los tres campos de la oferta elegida y reutilízalos en reintentos.
        Si cambia el total vuelve a preguntar. Indica el folio para que el usuario simule el pago por CLI."""
        return store.buy(oferta_id, total_centavos, solicitud_id)

    @server.tool(annotations=READ)
    def consultar_pedido(folio: str | None = None) -> dict[str, object]:
        """Recupera el estado simulado y el presupuesto. Si hay varios pedidos especifica el folio."""
        return store.lookup(folio)

    return server


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--aprobar-demo", metavar="FOLIO")
    group.add_argument("--rechazar-demo", metavar="FOLIO")
    args = parser.parse_args()
    home = Path(os.getenv("AGENTIC_WALLET_HOME", Path.home() / ".agentic-wallet")).expanduser()
    home.mkdir(mode=0o700, parents=True, exist_ok=True)
    catalog = load(
        Path(os.getenv("AGENTIC_WALLET_CATALOG", Path(__file__).with_name("catalog.json"))).expanduser()
    )
    store = Store(home / "demo.sqlite3", catalog)
    folio = args.aprobar_demo or args.rechazar_demo
    if folio:
        print(json.dumps(store.decide(folio, bool(args.aprobar_demo)), ensure_ascii=False, indent=2))
    else:
        build(store).run(transport="stdio")


if __name__ == "__main__":
    main()
