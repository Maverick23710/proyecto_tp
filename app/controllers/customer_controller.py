import sqlite3
from fastapi import HTTPException
from app.models import customer_model
from app.views.schemas import CustomerCreate


def list_customers():
    return customer_model.get_all()


def get_customer(customer_id: int):
    customer = customer_model.get_by_id(customer_id)
    if customer is None:
        raise HTTPException(status_code=404, detail="Cliente no encontrado")
    return customer


def search_customer_by_email(email: str):
    email = email.strip()
    if not email:
        raise HTTPException(status_code=400, detail="Ingresá un email para buscar")
    customer = customer_model.get_by_email(email)
    if customer is None:
        raise HTTPException(status_code=404, detail="No existe un cliente con ese email")
    return customer


def create_customer(data: CustomerCreate):
    try:
        return customer_model.create(data.name.strip(), data.email, data.phone)
    except sqlite3.IntegrityError:
        raise HTTPException(status_code=400, detail="Ya existe un cliente con ese email")
    except sqlite3.Error as e:
        raise HTTPException(status_code=400, detail=f"No se pudo crear el cliente: {e}")
