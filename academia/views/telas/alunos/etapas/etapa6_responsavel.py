import customtkinter as ctk


class Etapa6Responsavel(ctk.CTkScrollableFrame):

    def __init__(self, master, dados):
        super().__init__(master, fg_color="transparent")

        self.dados = dados

        self.grid_columnconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=1)

        titulo = ctk.CTkLabel(
            self,
            text="Responsável Legal",
            font=ctk.CTkFont(size=26, weight="bold")
        )

        titulo.grid(
            row=0,
            column=0,
            columnspan=2,
            pady=(20, 30)
        )

        self.info = ctk.CTkLabel(
            self,
            text="Preencha somente se o aluno for menor de 18 anos.",
            text_color="#A0A0A0"
        )

        self.info.grid(
            row=1,
            column=0,
            columnspan=2,
            pady=(0, 20)
        )

        # Nome

        ctk.CTkLabel(
            self,
            text="Nome do Responsável"
        ).grid(
            row=2,
            column=0,
            sticky="w",
            padx=20
        )

        self.entry_nome = ctk.CTkEntry(self)

        self.entry_nome.grid(
            row=3,
            column=0,
            padx=20,
            pady=(0, 20),
            sticky="ew"
        )

        # Telefone

        ctk.CTkLabel(
            self,
            text="Telefone"
        ).grid(
            row=2,
            column=1,
            sticky="w",
            padx=20
        )

        self.entry_telefone = ctk.CTkEntry(self)

        self.entry_telefone.grid(
            row=3,
            column=1,
            padx=20,
            pady=(0, 20),
            sticky="ew"
        )

        # CPF

        ctk.CTkLabel(
            self,
            text="CPF do Responsável"
        ).grid(
            row=4,
            column=0,
            sticky="w",
            padx=20
        )

        self.entry_cpf = ctk.CTkEntry(self)

        self.entry_cpf.grid(
            row=5,
            column=0,
            padx=20,
            pady=(0, 20),
            sticky="ew"
        )

        # Email

        ctk.CTkLabel(
            self,
            text="E-mail"
        ).grid(
            row=4,
            column=1,
            sticky="w",
            padx=20
        )

        self.entry_email = ctk.CTkEntry(self)

        self.entry_email.grid(
            row=5,
            column=1,
            padx=20,
            pady=(0, 20),
            sticky="ew"
        )

        # Autorização

        self.autorizacao = ctk.CTkCheckBox(
            self,
            text="Responsável autoriza a matrícula do menor."
        )

        self.autorizacao.grid(
            row=6,
            column=0,
            columnspan=2,
            padx=20,
            pady=20,
            sticky="w"
        )

        aviso = ctk.CTkLabel(
            self,
            text="Na integração com o sistema, esta etapa será ignorada automaticamente para alunos maiores de idade.",
            text_color="#808080",
            justify="left",
            wraplength=700
        )

        aviso.grid(
            row=7,
            column=0,
            columnspan=2,
            padx=20,
            pady=(0, 20),
            sticky="w"
        )

    def validar(self):

        self.dados["responsavel_nome"] = self.entry_nome.get()
        self.dados["responsavel_telefone"] = self.entry_telefone.get()
        self.dados["responsavel_cpf"] = self.entry_cpf.get()
        self.dados["responsavel_email"] = self.entry_email.get()
        self.dados["responsavel_autorizacao"] = self.autorizacao.get()

        return True