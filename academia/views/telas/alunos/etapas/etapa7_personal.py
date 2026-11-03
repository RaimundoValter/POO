import customtkinter as ctk


class Etapa7Personal(ctk.CTkScrollableFrame):

    PERSONAIS = [
        "Moniq Peixoto - Musculação",
        "Sthefany Silva - Pilates / Funcional",
        "David Wytalo - Cardio / HIIT",
        "Zaion Luz - Crosstraining"
    ]

    def __init__(self, master, dados):
        super().__init__(master, fg_color="transparent")

        self.dados = dados

        self.grid_columnconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=1)

        titulo = ctk.CTkLabel(
            self,
            text="Personal Trainer",
            font=ctk.CTkFont(size=26, weight="bold")
        )

        titulo.grid(
            row=0,
            column=0,
            columnspan=2,
            pady=(20, 30)
        )

        self.opcao = ctk.StringVar(value="Nenhum")

        self.radio1 = ctk.CTkRadioButton(
            self,
            text="Treinar sem Personal",
            variable=self.opcao,
            value="Nenhum",
            command=self.atualizar
        )

        self.radio1.grid(
            row=1,
            column=0,
            columnspan=2,
            sticky="w",
            padx=20,
            pady=8
        )

        self.radio2 = ctk.CTkRadioButton(
            self,
            text="Escolher um Personal da Academia",
            variable=self.opcao,
            value="Academia",
            command=self.atualizar
        )

        self.radio2.grid(
            row=2,
            column=0,
            columnspan=2,
            sticky="w",
            padx=20,
            pady=8
        )

        self.radio3 = ctk.CTkRadioButton(
            self,
            text="Cadastrar Personal Particular",
            variable=self.opcao,
            value="Particular",
            command=self.atualizar
        )

        self.radio3.grid(
            row=3,
            column=0,
            columnspan=2,
            sticky="w",
            padx=20,
            pady=8
        )

        # ================= PERSONAL DA ACADEMIA =================

        ctk.CTkLabel(
            self,
            text="Personal da Academia"
        ).grid(
            row=4,
            column=0,
            sticky="w",
            padx=20,
            pady=(30, 5)
        )

        self.combo_personais = ctk.CTkComboBox(
            self,
            values=self.PERSONAIS,
            state="disabled"
        )

        self.combo_personais.set(self.PERSONAIS[0])

        self.combo_personais.grid(
            row=5,
            column=0,
            columnspan=2,
            padx=20,
            pady=(0, 20),
            sticky="ew"
        )

        # ================= PERSONAL PARTICULAR =================

        ctk.CTkLabel(
            self,
            text="Nome do Personal Particular"
        ).grid(
            row=6,
            column=0,
            sticky="w",
            padx=20,
            pady=(10, 5)
        )

        self.entry_nome = ctk.CTkEntry(
            self,
            placeholder_text="Nome completo",
            state="disabled"
        )

        self.entry_nome.grid(
            row=7,
            column=0,
            padx=20,
            pady=(0, 20),
            sticky="ew"
        )

        ctk.CTkLabel(
            self,
            text="Especialidade"
        ).grid(
            row=6,
            column=1,
            sticky="w",
            padx=20,
            pady=(10, 5)
        )

        self.entry_especialidade = ctk.CTkEntry(
            self,
            placeholder_text="Ex.: Musculação",
            state="disabled"
        )

        self.entry_especialidade.grid(
            row=7,
            column=1,
            padx=20,
            pady=(0, 20),
            sticky="ew"
        )

        ctk.CTkLabel(
            self,
            text="Telefone"
        ).grid(
            row=8,
            column=0,
            sticky="w",
            padx=20,
            pady=(10, 5)
        )

        self.entry_telefone = ctk.CTkEntry(
            self,
            placeholder_text="(88) 99999-9999",
            state="disabled"
        )

        self.entry_telefone.grid(
            row=9,
            column=0,
            columnspan=2,
            padx=20,
            pady=(0, 20),
            sticky="ew"
        )

        self.atualizar()

    def atualizar(self):

        modo = self.opcao.get()

        if modo == "Academia":

            self.combo_personais.configure(state="readonly")

            self.entry_nome.configure(state="disabled")
            self.entry_especialidade.configure(state="disabled")
            self.entry_telefone.configure(state="disabled")

        elif modo == "Particular":

            self.combo_personais.configure(state="disabled")

            self.entry_nome.configure(state="normal")
            self.entry_especialidade.configure(state="normal")
            self.entry_telefone.configure(state="normal")

        else:

            self.combo_personais.configure(state="disabled")

            self.entry_nome.configure(state="disabled")
            self.entry_especialidade.configure(state="disabled")
            self.entry_telefone.configure(state="disabled")

    def validar(self):

        self.dados["tipo_personal"] = self.opcao.get()

        if self.opcao.get() == "Academia":

            self.dados["personal_academia"] = self.combo_personais.get()
            self.dados["personal_nome"] = ""
            self.dados["personal_especialidade"] = ""
            self.dados["personal_telefone"] = ""

        elif self.opcao.get() == "Particular":

            nome = self.entry_nome.get().strip()

            if nome == "":
                print("Informe o nome do personal.")
                return False

            self.dados["personal_academia"] = ""
            self.dados["personal_nome"] = nome
            self.dados["personal_especialidade"] = self.entry_especialidade.get().strip()
            self.dados["personal_telefone"] = self.entry_telefone.get().strip()

        else:

            self.dados["personal_academia"] = ""
            self.dados["personal_nome"] = ""
            self.dados["personal_especialidade"] = ""
            self.dados["personal_telefone"] = ""

        return True