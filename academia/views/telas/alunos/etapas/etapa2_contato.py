import customtkinter as ctk


class Etapa2Contato(ctk.CTkScrollableFrame):

    def __init__(self, master, dados):
        super().__init__(master, fg_color="transparent")

        self.dados = dados

        self.grid_columnconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=1)

        titulo = ctk.CTkLabel(
            self,
            text="Contato",
            font=ctk.CTkFont(size=26, weight="bold")
        )

        titulo.grid(
            row=0,
            column=0,
            columnspan=2,
            pady=(20, 30)
        )

        # ================= PAÍS =================

        ctk.CTkLabel(
            self,
            text="País"
        ).grid(
            row=1,
            column=0,
            sticky="w",
            padx=20
        )

        self.combo_pais = ctk.CTkComboBox(
            self,
            values=[
                "Brasil",
                "Portugal",
                "Estados Unidos",
                "Angola",
                "Moçambique",
                "São Tomé e Príncipe",
                "Timor-Leste",
                "Outros"
            ]
        )

        self.combo_pais.set("Brasil")

        self.combo_pais.grid(
            row=2,
            column=0,
            padx=20,
            pady=(0, 20),
            sticky="ew"
        )

        # ================= ESTADO =================

        ctk.CTkLabel(
            self,
            text="Estado / Região"
        ).grid(
            row=1,
            column=1,
            sticky="w",
            padx=20
        )

        self.combo_estado = ctk.CTkComboBox(
            self,
            values=[
                "Ceará",
                "São Paulo",
                "Rio de Janeiro",
                "Minas Gerais",
                "Bahia",
                "Outros"
            ]
        )

        self.combo_estado.set("Ceará")

        self.combo_estado.grid(
            row=2,
            column=1,
            padx=20,
            pady=(0, 20),
            sticky="ew"
        )

        # ================= DDD =================

        ctk.CTkLabel(
            self,
            text="DDD"
        ).grid(
            row=3,
            column=0,
            sticky="w",
            padx=20
        )

        self.entry_ddd = ctk.CTkEntry(
            self,
            placeholder_text="88"
        )

        self.entry_ddd.grid(
            row=4,
            column=0,
            padx=20,
            pady=(0, 20),
            sticky="ew"
        )

        # ================= TELEFONE =================

        ctk.CTkLabel(
            self,
            text="Telefone"
        ).grid(
            row=3,
            column=1,
            sticky="w",
            padx=20
        )

        self.entry_telefone = ctk.CTkEntry(
            self,
            placeholder_text="99999-9999"
        )

        self.entry_telefone.grid(
            row=4,
            column=1,
            padx=20,
            pady=(0, 20),
            sticky="ew"
        )

        # ================= VISUALIZAÇÃO =================

        ctk.CTkLabel(
            self,
            text="Telefone Completo"
        ).grid(
            row=5,
            column=0,
            columnspan=2,
            sticky="w",
            padx=20
        )

        self.entry_formatado = ctk.CTkEntry(
            self,
            state="disabled"
        )

        self.entry_formatado.grid(
            row=6,
            column=0,
            columnspan=2,
            padx=20,
            pady=(0, 20),
            sticky="ew"
        )

    def validar(self):

        ddd = self.entry_ddd.get().strip()
        telefone = self.entry_telefone.get().strip()

        if not ddd:
            print("Informe o DDD.")
            return False

        if not telefone:
            print("Informe o telefone.")
            return False

        telefone_formatado = f"({ddd}) {telefone}"

        self.entry_formatado.configure(state="normal")
        self.entry_formatado.delete(0, "end")
        self.entry_formatado.insert(0, telefone_formatado)
        self.entry_formatado.configure(state="disabled")

        self.dados["pais"] = self.combo_pais.get()
        self.dados["estado"] = self.combo_estado.get()
        self.dados["ddd"] = ddd
        self.dados["telefone"] = telefone

        return True