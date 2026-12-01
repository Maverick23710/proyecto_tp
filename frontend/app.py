import customtkinter as ctk
from frontend.config import APP_TITLE, WINDOW_SIZE
from frontend.components.sidebar import Sidebar
from frontend.views.sales_view import SalesView
from frontend.views.customers_view import CustomersView
from frontend.views.products_view import ProductsView


class MainWindow(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title(APP_TITLE)
        self.geometry(WINDOW_SIZE)
        ctk.set_appearance_mode("dark")

        self.sidebar = Sidebar(
            self,
            [("sales", "Nueva venta"), ("customers", "Clientes"), ("products", "Productos")],
            self.show_view,
        )
        self.sidebar.pack(side="left", fill="y")

        self.container = ctk.CTkFrame(self, fg_color="transparent")
        self.container.pack(side="right", fill="both", expand=True, padx=20, pady=20)

        self.views = {
            "sales": SalesView(self.container),
            "customers": CustomersView(self.container),
            "products": ProductsView(self.container),
        }
        self.current = None
        self.show_view("sales")

    def show_view(self, key: str):
        if self.current is not None:
            self.current.pack_forget()
        self.current = self.views[key]
        self.current.refresh()
        self.current.pack(fill="both", expand=True)
        self.sidebar.highlight(key)
