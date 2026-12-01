from frontend.services.api import request


def list_products():
    return request("GET", "/products")


def get_product(product_id: int):
    return request("GET", f"/products/{product_id}")


def search_by_name(name: str):
    return request("GET", "/products/search", params={"name": name})


def create_product(name: str, price: float, stock: int):
    return request("POST", "/products", json={"name": name, "price": price, "stock": stock})
