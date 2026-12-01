import sqlite3
from fastapi import HTTPException
from app.models import product_model
from app.views.schemas import ProductCreate


def list_products():
    return product_model.get_all()


def get_product(product_id: int):
    product = product_model.get_by_id(product_id)
    if product is None:
        raise HTTPException(status_code=404, detail="Producto no encontrado")
    return product


def search_products(name: str):
    name = name.strip()
    if not name:
        raise HTTPException(status_code=400, detail="Ingresá un nombre para buscar")
    return product_model.search_by_name(name)  # lista vacía si no hay coincidencias


def create_product(data: ProductCreate):
    try:
        return product_model.create(data.name.strip(), data.price, data.stock)
    except sqlite3.Error as e:
        raise HTTPException(status_code=400, detail=f"No se pudo crear el producto: {e}")
