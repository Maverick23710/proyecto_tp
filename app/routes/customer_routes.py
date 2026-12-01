from fastapi import APIRouter
from app.controllers import customer_controller as ctrl
from app.views.schemas import CustomerCreate, CustomerOut

router = APIRouter(prefix="/customers", tags=["Customers"])


@router.get("", response_model=list[CustomerOut])
def list_customers():
    return ctrl.list_customers()


@router.get("/search", response_model=CustomerOut)
def search_customer(email: str):
    return ctrl.search_customer_by_email(email)


@router.get("/{customer_id}", response_model=CustomerOut)
def get_customer(customer_id: int):
    return ctrl.get_customer(customer_id)


@router.post("", response_model=CustomerOut, status_code=201)
def create_customer(data: CustomerCreate):
    return ctrl.create_customer(data)
