import customtkinter as ctk
from frontend.components.cards import StatusLabel
from frontend.components.forms import SearchBar
from frontend.services import customer_service, product_service, sale_service


class SalesView(ctk.CTkFrame):
    """Nueva venta con la Pauta Desafío: búsquedas por Entry en lugar de desplegables."""

    RECENT_LIMIT = 20  # cantidad de ventas que se muestran en el panel lateral

    def __init__(self, master):
        super().__init__(master, fg_color="transparent")
        self.customer = None   # cliente fijado
        self.product = None    # producto seleccionado
        self.cart = []         # [{"product": dict, "quantity": int}]

        # Panel derecho: últimas ventas (se empaqueta primero para reservar su espacio)
        side = ctk.CTkFrame(self, width=300)
        side.pack(side="right", fill="y", padx=(12, 0))
        side.pack_propagate(False)
        ctk.CTkLabel(side, text="Últimas ventas", font=ctk.CTkFont(size=16, weight="bold")).pack(anchor="w", padx=10, pady=(10, 4))
        self.recent_frame = ctk.CTkScrollableFrame(side, fg_color="transparent")
        self.recent_frame.pack(fill="both", expand=True, padx=4, pady=(0, 6))

        # Panel izquierdo: formulario de venta
        self.main = main = ctk.CTkFrame(self, fg_color="transparent")
        main.pack(side="left", fill="both", expand=True)

        ctk.CTkLabel(main, text="Nueva Venta", font=ctk.CTkFont(size=22, weight="bold")).pack(anchor="w", pady=(0, 10))

        # --- Requerimiento A: cliente por email ---
        self.customer_search = SearchBar(main, "Email del cliente...", self.search_customer)
        self.customer_search.pack(anchor="w")
        self.customer_status = StatusLabel(main, "Sin cliente seleccionado")
        self.customer_status.pack(anchor="w", pady=(4, 12))

        # --- Requerimiento B: producto por nombre (parcial) ---
        self.product_search = SearchBar(main, "Buscar producto (ej: mesa)...", self.search_product)
        self.product_search.pack(anchor="w")
        self.results_frame = None  # se crea solo cuando hay varios resultados
        self.product_status = StatusLabel(main, "Sin producto seleccionado")
        self.product_status.pack(anchor="w", pady=(4, 6))

        # Cantidad: deshabilitada hasta fijar un producto
        qty_row = ctk.CTkFrame(main, fg_color="transparent")
        qty_row.pack(anchor="w")
        self.qty_entry = ctk.CTkEntry(qty_row, placeholder_text="Cantidad", width=100, state="disabled")
        self.qty_entry.pack(side="left", padx=(0, 8))
        self.qty_entry.bind("<Return>", lambda e: self.add_to_cart())
        self.add_button = ctk.CTkButton(qty_row, text="Agregar al carrito", state="disabled", command=self.add_to_cart)
        self.add_button.pack(side="left")

        # Carrito
        ctk.CTkLabel(main, text="Carrito", font=ctk.CTkFont(size=16, weight="bold")).pack(anchor="w", pady=(14, 2))
        self.cart_frame = ctk.CTkScrollableFrame(main, height=130)
        self.cart_frame.pack(fill="x")
        bottom = ctk.CTkFrame(main, fg_color="transparent")
        bottom.pack(fill="x", pady=8)
        self.total_label = ctk.CTkLabel(bottom, text="Total: $0.00", font=ctk.CTkFont(size=16, weight="bold"))
        self.total_label.pack(side="left")
        ctk.CTkButton(bottom, text="Confirmar venta", command=self.confirm_sale).pack(side="right")
        ctk.CTkButton(bottom, text="Vaciar", fg_color="gray40", width=80, command=self.clear_cart).pack(side="right", padx=8)
        self.sale_status = StatusLabel(main)
        self.sale_status.pack(anchor="w")
        self.render_cart()
        self.render_recent()

    # ---------- Últimas ventas ----------
    def render_recent(self):
        for child in self.recent_frame.winfo_children():
            child.destroy()
        data, error = sale_service.list_sales()
        if error:
            ctk.CTkLabel(self.recent_frame, text=error, text_color="red", wraplength=250, justify="left").pack(anchor="w")
            return
        if not data:
            ctk.CTkLabel(self.recent_frame, text="Todavía no hay ventas", text_color="gray").pack(anchor="w")
            return
        sales = sorted(data, key=lambda s: s["id"], reverse=True)[:self.RECENT_LIMIT]
        for s in sales:
            card = ctk.CTkFrame(self.recent_frame, fg_color=("gray85", "gray20"))
            card.pack(fill="x", pady=3)
            ctk.CTkLabel(card, anchor="w", text=f"Venta #{s['id']}  -  ${s['total']:.2f}",
                         font=ctk.CTkFont(weight="bold")).pack(fill="x", padx=8, pady=(6, 0))
            fecha = (s.get("date") or "-")[:16]
            ctk.CTkLabel(card, anchor="w", text=f"Cliente #{s['customer_id']}  |  {fecha}",
                         text_color="gray").pack(fill="x", padx=8, pady=(0, 6))

    # ---------- Requerimiento A ----------
    def search_customer(self, email: str):
        self.sale_status.info("")
        if not email:
            self.customer = None
            self.customer_status.warn("Ingresá un email")
            return
        data, error = customer_service.search_by_email(email)
        if error:
            self.customer = None
            self.customer_status.warn(error)
            return
        self.customer = data
        self.customer_status.ok(f"Cliente: #{data['id']} {data['name']} ({data['email']}) - Estado: {data['status']}")

    # ---------- Requerimiento B ----------
    def search_product(self, name: str):
        self.sale_status.info("")
        self._clear_results()
        self._set_product(None)
        if not name:
            self.product_status.warn("Ingresá el nombre de un producto")
            return
        data, error = product_service.search_by_name(name)
        if error:
            self.product_status.error(error)
            return
        if not data:
            self.product_status.warn(f"No se encontraron productos para '{name}'")
        elif len(data) == 1:
            self._set_product(data[0])
        else:
            self.results_frame = ctk.CTkFrame(self.main, fg_color="transparent")
            self.results_frame.pack(anchor="w", fill="x", before=self.product_status)
            for p in data:
                ctk.CTkButton(
                    self.results_frame, anchor="w", fg_color=("gray85", "gray20"), text_color=("gray10", "gray90"),
                    text=f"#{p['id']} {p['name']} (${p['price']:.2f}) [Stock: {p['stock']}]",
                    command=lambda prod=p: self._pick_from_list(prod),
                ).pack(fill="x", pady=2)
            self.product_status.info(f"Se encontraron {len(data)} productos. Elegí uno:")

    def _pick_from_list(self, product: dict):
        self._clear_results()
        self._set_product(product)

    def _clear_results(self):
        if self.results_frame is not None:
            self.results_frame.destroy()
            self.results_frame = None

    def _set_product(self, product):
        self.product = product
        if product is None:
            self.product_status.info("Sin producto seleccionado")
            self._enable_quantity(False)
            return
        self._show_product()

    def _show_product(self):
        p = self.product
        in_cart = self._qty_in_cart(p["id"])
        available = p["stock"] - in_cart
        text = f"Seleccionado: #{p['id']} {p['name']} | ${p['price']:.2f} (Stock: {p['stock']})"
        if in_cart:
            text += f" - en carrito: {in_cart}"
        if available > 0:
            self.product_status.ok(text)
            self._enable_quantity(True)
        else:
            self.product_status.warn(text + " - sin stock disponible")
            self._enable_quantity(False)

    def _enable_quantity(self, enabled: bool):
        state = "normal" if enabled else "disabled"
        self.qty_entry.configure(state=state)
        self.add_button.configure(state=state)
        if enabled:
            self.qty_entry.focus()

    # ---------- Carrito ----------
    def _qty_in_cart(self, product_id: int) -> int:
        return sum(i["quantity"] for i in self.cart if i["product"]["id"] == product_id)

    def add_to_cart(self):
        if self.product is None:
            return
        try:
            qty = int(self.qty_entry.get())
            if qty <= 0:
                raise ValueError
        except ValueError:
            self.sale_status.warn("La cantidad debe ser un entero mayor a 0")
            return

        # Stock en tiempo real: se vuelve a consultar antes de agregar
        fresh, error = product_service.get_product(self.product["id"])
        if error:
            self.sale_status.error(error)
            return
        self.product = fresh
        available = fresh["stock"] - self._qty_in_cart(fresh["id"])
        if qty > available:
            self.sale_status.warn(f"Stock insuficiente: disponible {available}")
            self._show_product()
            return

        for item in self.cart:
            if item["product"]["id"] == fresh["id"]:
                item["quantity"] += qty
                item["product"] = fresh
                break
        else:
            self.cart.append({"product": fresh, "quantity": qty})
        self.qty_entry.delete(0, "end")
        self.sale_status.ok(f"{qty} x {fresh['name']} agregado al carrito")
        self._show_product()
        self.render_cart()

    def remove_item(self, index: int):
        self.cart.pop(index)
        self.render_cart()
        if self.product:
            self._show_product()

    def clear_cart(self):
        self.cart.clear()
        self.render_cart()
        if self.product:
            self._show_product()

    def render_cart(self):
        for child in self.cart_frame.winfo_children():
            child.destroy()
        total = 0.0
        if not self.cart:
            ctk.CTkLabel(self.cart_frame, text="Carrito vacío", text_color="gray").pack(anchor="w")
        for i, item in enumerate(self.cart):
            p, q = item["product"], item["quantity"]
            subtotal = p["price"] * q
            total += subtotal
            row = ctk.CTkFrame(self.cart_frame, fg_color="transparent")
            row.pack(fill="x")
            ctk.CTkLabel(row, anchor="w", text=f"#{p['id']} {p['name']}  x{q}  @ ${p['price']:.2f}  =  ${subtotal:.2f}").pack(side="left")
            ctk.CTkButton(row, text="Quitar", width=60, height=24, fg_color="gray40",
                          command=lambda idx=i: self.remove_item(idx)).pack(side="right")
        self.total_label.configure(text=f"Total: ${total:.2f}")

    def confirm_sale(self):
        if self.customer is None:
            self.sale_status.warn("Primero buscá y fijá un cliente")
            return
        if not self.cart:
            self.sale_status.warn("El carrito está vacío")
            return
        items = [{"product_id": i["product"]["id"], "quantity": i["quantity"]} for i in self.cart]
        data, error = sale_service.create_sale(self.customer["id"], items)
        if error:
            self.sale_status.error(error)
            return
        self.sale_status.ok(f"Venta #{data['id']} registrada. Total: ${data['total']:.2f}")
        self.cart.clear()
        self.render_cart()
        self.customer = None
        self.customer_status.info("Sin cliente seleccionado")
        self.customer_search.clear()
        self.product_search.clear()
        self._clear_results()
        self._set_product(None)
        self.render_recent()

    def refresh(self):
        """Al volver a la solapa se actualiza el stock del producto fijado y las últimas ventas."""
        if self.product:
            fresh, error = product_service.get_product(self.product["id"])
            if error:
                self._set_product(None)
            else:
                self.product = fresh
                self._show_product()
        self.render_recent()