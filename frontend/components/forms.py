import customtkinter as ctk


class SearchBar(ctk.CTkFrame):
    """Entry + botón Buscar. También busca al presionar Enter."""

    def __init__(self, master, placeholder: str, on_search):
        super().__init__(master, fg_color="transparent")
        self._on_search = on_search
        self.entry = ctk.CTkEntry(self, placeholder_text=placeholder, width=360)
        self.entry.pack(side="left", padx=(0, 8))
        self.button = ctk.CTkButton(self, text="Buscar", width=90, command=self._search)
        self.button.pack(side="left")
        self.entry.bind("<Return>", lambda event: self._search())

    def _search(self):
        self._on_search(self.entry.get().strip())

    def clear(self):
        self.entry.delete(0, "end")


class LabeledEntry(ctk.CTkFrame):
    def __init__(self, master, label: str, width=220):
        super().__init__(master, fg_color="transparent")
        ctk.CTkLabel(self, text=label, anchor="w").pack(anchor="w")
        self.entry = ctk.CTkEntry(self, width=width)
        self.entry.pack()

    def get(self) -> str:
        return self.entry.get().strip()

    def clear(self):
        self.entry.delete(0, "end")
