import customtkinter as ctk
from frontend.components.cards import StatusLabel, RowList
from frontend.components.forms import LabeledEntry
from frontend.services import product_service


class ProductsView(ctk.CTkFrame):
    def __init__(self, master):
        super().__init__(master, fg_color="transparent")
        ctk.CTkLabel(self, text="Productos", font=ctk.CTkFont(size=22, weight="bold")).pack(anchor="w", pady=(0, 10))

        form = ctk.CTkFrame(self, fg_color="transparent")
        form.pack(anchor="w")
        self.name = LabeledEntry(form, "Nombre")
        self.price = LabeledEntry(form, "Precio", width=120)
        self.stock = LabeledEntry(form, "Stock", width=100)
        for w in (self.name, self.price, self.stock):
            w.pack(side="left", padx=(0, 10))
        ctk.CTkButton(form, text="Agregar producto", command=self.create).pack(side="left", pady=(18, 0))

        self.status = StatusLabel(self)
        self.status.pack(anchor="w", pady=8)
        self.table = RowList(self)
        self.table.pack(fill="both", expand=True)

    def create(self):
        try:
            price = float(self.price.get().replace(",", "."))
            stock = int(self.stock.get())
        except ValueError:
            self.status.warn("Precio debe ser un número y stock un entero")
            return
        if not self.name.get():
            self.status.warn("El nombre es obligatorio")
            return
        data, error = product_service.create_product(self.name.get(), price, stock)
        if error:
            self.status.error(error)
            return
        for w in (self.name, self.price, self.stock):
            w.clear()
        self.status.ok(f"Producto #{data['id']} creado")
        self.load()

    def load(self):
        data, error = product_service.list_products()
        if error:
            self.status.error(error)
            self.table.set_rows([])
            return
        self.table.set_rows([f"#{p['id']}  {p['name']}  |  ${p['price']:.2f}  |  Stock: {p['stock']}" for p in data])

    def refresh(self):
        self.load()
