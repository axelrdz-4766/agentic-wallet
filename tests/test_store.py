from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from uuid import uuid4

import pytest

from wallet.catalog import load
from wallet.store import Store


@pytest.fixture
def catalog():
    return load(Path(__file__).parents[1] / "wallet/catalog.json")


def test_catalog(catalog, tmp_path):
    store = Store(tmp_path / "db", catalog)
    for category in ("mouses", "libros", "teclados"):
        pages = [store.search(category, page=n) for n in range(1, 5)]
        assert [len(p) for p in pages] == [3, 3, 3, 1]
        assert len({o["oferta_id"] for p in pages for o in p}) == 10
        assert not pages[-1][0]["hay_mas"]
    assert store.search(query="sin cable")[0]["oferta_id"] == "logitech-g305"


def test_invalid(tmp_path):
    path = tmp_path / "bad.json"
    for content in ('{"a":1,"a":2}', '{"bad key":1}', '{"a":{}}'):
        path.write_text(content)
        with pytest.raises(ValueError):
            load(path)


def test_shipping_retry_and_limits(tmp_path, catalog):
    key = next(iter(catalog))
    catalog[key] = catalog[key].model_copy(update={"envio_centavos": 4})
    store = Store(tmp_path / "db", catalog, budget=6)
    request = uuid4()
    assert store.buy(key, 1, request)["estado"] == "precio_actualizado"
    assert store.summary()["reservado_centavos"] == 0
    order = store.buy(key, 5, request)
    assert store.buy(key, 5, uuid4())["estado"] == "supera_presupuesto"
    assert store.buy(key, 1, request)["estado"] == "solicitud_incompatible"
    assert store.decide(order["folio"], True)["disponible_centavos"] == 1
    catalog.pop(key)
    assert store.buy(key, 5, request) == store.decide(order["folio"], False)
    assert store.summary()["gastado_centavos"] == 5


def test_timeout_and_rejection(tmp_path, catalog):
    now = 100
    store = Store(tmp_path / "db", catalog, clock=lambda: now)
    key = next(iter(catalog))
    one, two = [store.buy(key, 1, uuid4())["folio"] for _ in range(2)]
    assert store.lookup()["estado"] == "aclarar_pedido"
    assert store.decide(one, False)["estado"] == "rechazado"
    assert store.summary()["reservado_centavos"] == 1
    now += 600
    assert store.decide(two, True)["estado"] == "vencido"
    assert store.summary()["disponible_centavos"] == 100_000
    assert store.search(detail=key)[0]["stock"] == 3


def test_concurrent_requests(tmp_path, catalog):
    store = Store(tmp_path / "db", catalog)
    key = next(iter(catalog))
    request = uuid4()
    with ThreadPoolExecutor(6) as pool:
        results = list(pool.map(lambda r: store.buy(key, 1, r), [request] * 6))
        assert len({r["folio"] for r in results}) == 1
        results = list(pool.map(lambda _: store.buy(key, 1, uuid4()), range(6)))
    assert sum(r["estado"] == "agotado" for r in results) == 4
    assert store.summary()["reservado_centavos"] == 3
