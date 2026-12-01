from fastapi import APIRouter
from app.controllers import sale_controller as ctrl
from app.views.schemas import SaleCreate, SaleOut

router = APIRouter(prefix="/sales", tags=["Sales"])


@router.get("", response_model=list[SaleOut])
def list_sales():
    return ctrl.list_sales()


@router.post("", response_model=SaleOut, status_code=201)
def create_sale(data: SaleCreate):
    return ctrl.create_sale(data)
