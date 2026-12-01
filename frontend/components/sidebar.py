import customtkinter as ctk
from frontend.config import APP_TITLE


class Sidebar(ctk.CTkFrame):
    def __init__(self, master, sections: list[tuple[str, str]], on_select):
        """sections: lista de (clave, texto del botón)."""
        super().__init__(master, width=180, corner_radius=0)
        self.pack_propagate(False)
        ctk.CTkLabel(self, text=APP_TITLE, font=ctk.CTkFont(size=16, weight="bold"),
                     wraplength=150).pack(pady=(20, 25), padx=10)
        self._buttons = {}
        for key, text in sections:
            btn = ctk.CTkButton(self, text=text, anchor="w", fg_color="transparent",
                                text_color=("gray10", "gray90"),
                                command=lambda k=key: on_select(k))
            btn.pack(fill="x", padx=10, pady=3)
            self._buttons[key] = btn

    def highlight(self, active_key: str):
        for key, btn in self._buttons.items():
            btn.configure(fg_color=("gray75", "gray25") if key == active_key else "transparent")
