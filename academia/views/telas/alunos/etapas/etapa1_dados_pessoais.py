import customtkinter as ctk
from datetime import datetime


class Etapa1DadosPessoais(ctk.CTkFrame):

    def __init__(self, master, dados):
        super().__init__(master)

        self.configure(fg_color="transparent")

        self.dados = dados

        self.grid_columnconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=1)

        titulo = ctk.CTkLabel(
            self,
            text="Dados Pessoais",
            font=ctk.CTkFont(size=26, weight="bold")
        )

        titulo.grid(
            row=0,
            column=0,
            columnspan=2,
            pady=(20, 30)
        )

        # ================= CPF =================

        ctk.CTkLabel(
            self,
            text="CPF"
        ).grid(
            row=1,
            column=0,
            padx=20,
            sticky="w"
        )

        self.entry_cpf = ctk.CTkEntry(self)

        self.entry_cpf.grid(
            row=2,
            column=0,
            padx=20,
            pady=(0, 20),
            sticky="ew"
        )

        # ================= NOME =================

        ctk.CTkLabel(
            self,
            text="Nome Completo"
        ).grid(
            row=1,
            column=1,
            padx=20,
            sticky="w"
        )

        self.entry_nome = ctk.CTkEntry(self)

        self.entry_nome.grid(
            row=2,
            column=1,
            padx=20,
            pady=(0, 20),
            sticky="ew"
        )

        # ================= NOME SOCIAL =================

        ctk.CTkLabel(
            self,
            text="Nome Social"
        ).grid(
            row=3,
            column=0,
            padx=20,
            sticky="w"
        )

        self.entry_nome_social = ctk.CTkEntry(self)

        self.entry_nome_social.grid(
            row=4,
            column=0,
            padx=20,
            pady=(0, 20),
            sticky="ew"
        )

        # ================= DATA DE NASCIMENTO =================

        ctk.CTkLabel(
            self,
            text="Data de Nascimento"
        ).grid(
            row=3,
            column=1,
            padx=20,
            sticky="w"
        )

        self.entry_data = ctk.CTkEntry(
            self,
            placeholder_text="DD/MM/AAAA"
        )

        self.entry_data.grid(
            row=4,
            column=1,
            padx=20,
            pady=(0, 20),
            sticky="ew"
        )

        # ================= GÊNERO =================

        ctk.CTkLabel(
            self,
            text="Gênero"
        ).grid(
            row=5,
            column=0,
            padx=20,
            sticky="w"
        )

        self.combo_genero = ctk.CTkComboBox(
            self,
            values=[
                "Masculino",
                "Feminino",
                "Outro"
            ]
        )

        self.combo_genero.set("Masculino")

        self.combo_genero.grid(
            row=6,
            column=0,
            padx=20,
            pady=(0, 20),
            sticky="ew"
        )

        # ================= EMAIL =================

        ctk.CTkLabel(
            self,
            text="E-mail"
        ).grid(
            row=5,
            column=1,
            padx=20,
            sticky="w"
        )

        self.entry_email = ctk.CTkEntry(self)

        self.entry_email.grid(
            row=6,
            column=1,
            padx=20,
            pady=(0, 20),
            sticky="ew"
        )

        # ================= LGPD =================

        self.check_lgpd = ctk.CTkCheckBox(
            self,
            text="Li e concordo com os termos da LGPD"
        )

        self.check_lgpd.select()

        self.check_lgpd.grid(
            row=7,
            column=0,
            columnspan=2,
            padx=20,
            pady=(30, 20),
            sticky="w"
        )

    def validar(self):

        cpf = "".join(filter(str.isdigit, self.entry_cpf.get()))

        if len(cpf) != 11:
            print("CPF inválido.")
            return False

        nome = self.entry_nome.get().strip()

        if len(nome) < 3:
            print("Informe o nome completo.")
            return False

        data = self.entry_data.get().strip()

        try:

            nascimento = datetime.strptime(
                data,
                "%d/%m/%Y"
            )

            hoje = datetime.today()

            idade = hoje.year - nascimento.year

            if (hoje.month, hoje.day) < (
                nascimento.month,
                nascimento.day
            ):
                idade -= 1

            if idade < 0 or idade > 120:
                print("Data de nascimento inválida.")
                return False

        except ValueError:
            print("Data inválida. Utilize DD/MM/AAAA.")
            return False

        email = self.entry_email.get().strip()

        if "@" not in email or "." not in email:
            print("Informe um e-mail válido.")
            return False

        if self.check_lgpd.get() == 0:
            print("Aceite os termos da LGPD.")
            return False

        self.dados["cpf"] = cpf
        self.dados["nome"] = nome
        self.dados["nome_social"] = self.entry_nome_social.get().strip()
        self.dados["data_nascimento"] = data
        self.dados["genero"] = self.combo_genero.get()
        self.dados["email"] = email
        self.dados["consentimento_lgpd"] = bool(self.check_lgpd.get())

        return True