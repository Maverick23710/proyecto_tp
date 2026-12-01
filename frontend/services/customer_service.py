from frontend.services.api import request


def list_customers():
    return request("GET", "/customers")


def search_by_email(email: str):
    return request("GET", "/customers/search", params={"email": email})


def create_customer(name: str, email: str, phone: str):
    return request("POST", "/customers", json={"name": name, "email": email, "phone": phone or None})
