from fastapi import APIRouter
from app.controllers import product_controller as ctrl
from app.views.schemas import ProductCreate, ProductOut

router = APIRouter(prefix="/products", tags=["Products"])


@router.get("", response_model=list[ProductOut])
def list_products():
    return ctrl.list_products()


@router.get("/search", response_model=list[ProductOut])
def search_products(name: str):
    return ctrl.search_products(name)


@router.get("/{product_id}", response_model=ProductOut)
def get_product(product_id: int):
    return ctrl.get_product(product_id)


@router.post("", response_model=ProductOut, status_code=201)
def create_product(data: ProductCreate):
    return ctrl.create_product(data)
