import customtkinter as ctk
from frontend.config import COLOR_OK, COLOR_ERROR, COLOR_WARN, COLOR_INFO


class StatusLabel(ctk.CTkLabel):
    """Mensaje de estado con color: neutro, ok, advertencia o error."""

    def __init__(self, master, text="", **kwargs):
        super().__init__(master, text=text, anchor="w", justify="left", wraplength=620,
                         text_color=COLOR_INFO, **kwargs)

    def info(self, text):
        self.configure(text=text, text_color=COLOR_INFO)

    def ok(self, text):
        self.configure(text=f"✓ {text}", text_color=COLOR_OK)

    def warn(self, text):
        self.configure(text=f"⚠ {text}", text_color=COLOR_WARN)

    def error(self, text):
        self.configure(text=f"✗ {text}", text_color=COLOR_ERROR)


class RowList(ctk.CTkScrollableFrame):
    """Lista de filas de texto (tabla simple)."""

    def set_rows(self, rows: list[str]):
        for child in self.winfo_children():
            child.destroy()
        if not rows:
            ctk.CTkLabel(self, text="Sin registros", text_color="gray").pack(anchor="w", padx=8, pady=4)
            return
        for row in rows:
            ctk.CTkLabel(self, text=row, anchor="w").pack(fill="x", padx=8, pady=2)
