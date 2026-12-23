import secrets
import sqlite3
import time
from contextlib import contextmanager
from uuid import uuid4

from .catalog import relevance, words


class Store:
    def __init__(self, path, catalog, budget=100_000, limit=20_000, clock=time.time):
        self.path, self.catalog, self.clock = path, catalog, clock
        self.budget, self.limit = budget, limit
        with self.transaction() as (db, _):
            db.execute("""CREATE TABLE IF NOT EXISTS orders(
                folio TEXT PRIMARY KEY, request TEXT UNIQUE NOT NULL, sku TEXT NOT NULL,
                name TEXT NOT NULL, price INTEGER NOT NULL, shipping INTEGER NOT NULL,
                expires INTEGER NOT NULL, status TEXT NOT NULL
                CHECK(status IN ('pendiente','pagado','rechazado')))""")

    @contextmanager
    def transaction(self, write=True):
        db = sqlite3.connect(self.path, timeout=10)
        db.row_factory = sqlite3.Row
        try:
            with db:
                db.execute("BEGIN IMMEDIATE" if write else "BEGIN")
                yield db, int(self.clock())
        finally:
            db.close()

    def totals(self, db, now):
        paid, held = db.execute(
            """SELECT
            coalesce(sum(price+shipping) FILTER(WHERE status='pagado'),0),
            coalesce(sum(price+shipping) FILTER(WHERE status='pendiente' AND expires>?),0)
            FROM orders""",
            (now,),
        ).fetchone()
        return {
            "modo": "demo",
            "presupuesto_centavos": self.budget,
            "limite_centavos": self.limit,
            "gastado_centavos": paid,
            "reservado_centavos": held,
            "disponible_centavos": self.budget - paid - held,
        }

    def summary(self):
        with self.transaction(False) as (db, now):
            return self.totals(db, now)

    def stock(self, db, now):
        used = dict(
            db.execute(
                """SELECT sku,count(*) FROM orders WHERE status='pagado'
          OR (status='pendiente' AND expires>?) GROUP BY sku""",
                (now,),
            )
        )
        return {k: max(0, v.stock_inicial - used.get(k, 0)) for k, v in self.catalog.items()}

    def search(self, category=None, query="", preference=None, page=1, detail=None):
        with self.transaction(False) as (db, now):
            stock = self.stock(db, now)
            available = min(self.limit, self.totals(db, now)["disponible_centavos"])
        terms = words(query)
        ids = [
            k
            for k, v in self.catalog.items()
            if (k == detail if detail else category is None or v.categoria == category)
        ]
        scores = {k: relevance(self.catalog[k], terms) for k in ids}
        ids.sort(
            key=lambda k: (
                not stock[k],
                -scores[k],
                bool(preference and self.catalog[k].destaca_por != preference),
            )
        )
        start = 0 if detail else (page - 1) * 3
        result = []
        for i, k in enumerate(ids[start : start + 3], 1):
            v = self.catalog[k]
            offer = dict(
                v.model_dump(exclude={"stock_inicial"}),
                modo="demo",
                oferta_id=k,
                stock=stock[k],
                total_centavos=v.total,
                solicitud_id=str(uuid4()),
                dentro_del_limite=v.total <= available,
                hay_mas=start + 3 < len(ids),
                coincide=i == 1
                and (scores[k] > 0 if terms else bool(preference and preference == v.destaca_por)),
            )
            if not detail:
                offer["posicion"] = i
            result.append(offer)
        return result

    def view(self, db, now, row):
        if not row:
            return {"modo": "demo", "estado": "pedido_no_encontrado"}
        status = row["status"]
        if status == "pendiente" and now >= row["expires"]:
            status = "vencido"
        return dict(
            self.totals(db, now),
            folio=row["folio"],
            oferta_id=row["sku"],
            producto=row["name"],
            precio_centavos=row["price"],
            envio_centavos=row["shipping"],
            total_centavos=row["price"] + row["shipping"],
            expiracion=row["expires"],
            estado=status,
        )

    def buy(self, sku, total, request):
        with self.transaction() as (db, now):
            row = db.execute("SELECT * FROM orders WHERE request=?", (str(request),)).fetchone()
            if row:
                if row["sku"] != sku or row["price"] + row["shipping"] != total:
                    return {"modo": "demo", "estado": "solicitud_incompatible"}
                return self.view(db, now, row)
            item = self.catalog.get(sku)
            if not item:
                return {"modo": "demo", "estado": "oferta_no_encontrada"}
            if item.total != total:
                return {"modo": "demo", "estado": "precio_actualizado", "total_centavos": item.total}
            if not self.stock(db, now)[sku]:
                return {"modo": "demo", "estado": "agotado"}
            if total > min(self.limit, self.totals(db, now)["disponible_centavos"]):
                return {"modo": "demo", "estado": "supera_presupuesto"}
            while True:
                folio = f"OCT-{1_000_000 + secrets.randbelow(9_000_000)}"
                if not db.execute("SELECT 1 FROM orders WHERE folio=?", (folio,)).fetchone():
                    break
            row = db.execute(
                """INSERT INTO orders VALUES (?,?,?,?,?,?,?,'pendiente') RETURNING *""",
                (folio, str(request), sku, item.nombre, item.precio_centavos, item.envio_centavos, now + 600),
            ).fetchone()
            return self.view(db, now, row)

    def lookup(self, folio=None):
        with self.transaction(False) as (db, now):
            if folio is None:
                rows = db.execute("SELECT * FROM orders ORDER BY rowid DESC LIMIT 5").fetchall()
                if len(rows) > 1:
                    return {
                        "modo": "demo",
                        "estado": "aclarar_pedido",
                        "opciones": [{"folio": r["folio"], "producto": r["name"]} for r in rows],
                    }
                row = rows[0] if rows else None
            else:
                row = db.execute("SELECT * FROM orders WHERE folio=?", (folio,)).fetchone()
            return self.view(db, now, row)

    def decide(self, folio, approve):
        with self.transaction() as (db, now):
            db.execute(
                "UPDATE orders SET status=? WHERE folio=? AND status='pendiente' AND expires>?",
                ("pagado" if approve else "rechazado", folio, now),
            )
            return self.view(db, now, db.execute("SELECT * FROM orders WHERE folio=?", (folio,)).fetchone())
