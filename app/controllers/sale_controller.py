import sqlite3
from fastapi import HTTPException
from app.models import sale_model
from app.views.schemas import SaleCreate


def list_sales():
    return sale_model.get_all()


def create_sale(data: SaleCreate):
    items = [item.model_dump() for item in data.items]
    try:
        return sale_model.create_sale(data.customer_id, items)
    except LookupError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except sqlite3.Error as e:
        raise HTTPException(status_code=400, detail=f"Error de base de datos: {e}")
