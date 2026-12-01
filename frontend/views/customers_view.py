import customtkinter as ctk
from frontend.components.cards import StatusLabel, RowList
from frontend.components.forms import LabeledEntry
from frontend.services import customer_service


class CustomersView(ctk.CTkFrame):
    def __init__(self, master):
        super().__init__(master, fg_color="transparent")
        ctk.CTkLabel(self, text="Clientes", font=ctk.CTkFont(size=22, weight="bold")).pack(anchor="w", pady=(0, 10))

        form = ctk.CTkFrame(self, fg_color="transparent")
        form.pack(anchor="w")
        self.name = LabeledEntry(form, "Nombre")
        self.email = LabeledEntry(form, "Email")
        self.phone = LabeledEntry(form, "Teléfono")
        for w in (self.name, self.email, self.phone):
            w.pack(side="left", padx=(0, 10))
        ctk.CTkButton(form, text="Agregar cliente", command=self.create).pack(side="left", pady=(18, 0))

        self.status = StatusLabel(self)
        self.status.pack(anchor="w", pady=8)
        self.table = RowList(self)
        self.table.pack(fill="both", expand=True)

    def create(self):
        if not self.name.get() or not self.email.get():
            self.status.warn("Nombre y email son obligatorios")
            return
        data, error = customer_service.create_customer(self.name.get(), self.email.get(), self.phone.get())
        if error:
            self.status.error(error)
            return
        for w in (self.name, self.email, self.phone):
            w.clear()
        self.status.ok(f"Cliente #{data['id']} creado")
        self.load()

    def load(self):
        data, error = customer_service.list_customers()
        if error:
            self.status.error(error)
            self.table.set_rows([])
            return
        self.table.set_rows(
            [f"#{c['id']}  {c['name']}  |  {c['email']}  |  {c['phone'] or '-'}  |  {c['status']}" for c in data]
        )

    def refresh(self):
        self.load()
