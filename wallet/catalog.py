import json
import re
import unicodedata
from pathlib import Path
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field

Category = Literal["mouses", "libros", "teclados"]
Preference = Literal["inalámbrico", "ergonómico", "ligero"]


class Product(BaseModel):
    model_config = ConfigDict(strict=True, extra="forbid", frozen=True)
    nombre: str = Field(min_length=1, max_length=120)
    categoria: Category
    descripcion: str
    diferencia: str
    caracteristicas: list[str]
    foto_alt: str
    destaca_por: Preference | None = None
    precio_centavos: int = Field(gt=0, le=10**9)
    envio_centavos: int = Field(ge=0, le=10**9)
    stock_inicial: int = Field(ge=0)

    @property
    def total(self):
        return self.precio_centavos + self.envio_centavos


def unique(pairs):
    data = dict(pairs)
    if len(data) != len(pairs):
        raise ValueError("Clave de catálogo duplicada")
    return data


def load(path: Path):
    data = json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique)
    if not isinstance(data, dict) or not data or any(not re.fullmatch("[a-z0-9_-]{1,80}", k) for k in data):
        raise ValueError("Se requiere un catálogo con identificadores válidos")
    return {k: Product.model_validate(v) for k, v in data.items()}


def words(text: str) -> set[str]:
    clean = unicodedata.normalize("NFKD", text.casefold()).encode("ascii", "ignore").decode()
    clean = re.sub(r"\bsin cables?\b", "inalambrico", clean)
    stop = {
        "un",
        "una",
        "para",
        "de",
        "en",
        "con",
        "el",
        "la",
        "los",
        "las",
        "y",
        "a",
        "me",
        "mi",
        "que",
        "quiero",
        "busco",
        "libro",
        "libros",
        "mouse",
        "mouses",
        "teclado",
        "teclados",
    }
    return {word.removesuffix("s") for word in re.findall(r"[a-z0-9]+", clean) if word not in stop}


def relevance(product: Product, query: set[str]) -> int:
    title = words(product.nombre)
    terms = words(" ".join((product.diferencia, product.descripcion, *product.caracteristicas)))
    return 2 * len(query & title) + len(query & terms)
