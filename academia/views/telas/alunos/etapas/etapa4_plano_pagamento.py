import customtkinter as ctk


class Etapa4PlanoPagamento(ctk.CTkScrollableFrame):

    PLANOS = {
        "Basic": 90.00,
        "Plus": 140.00,
        "Premium": 200.00,
        "Fidelidade": 220.00,
        "Diarista": 35.00
    }

    def __init__(self, master, dados):
        super().__init__(master, fg_color="transparent")

        self.dados = dados

        self.grid_columnconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=1)

        titulo = ctk.CTkLabel(
            self,
            text="Plano e Pagamento",
            font=ctk.CTkFont(size=26, weight="bold")
        )
        titulo.grid(row=0, column=0, columnspan=2, pady=(20, 30))

        # ================= PLANO =================

        ctk.CTkLabel(
            self,
            text="Plano"
        ).grid(row=1, column=0, padx=20, sticky="w")

        self.combo_plano = ctk.CTkComboBox(
            self,
            values=list(self.PLANOS.keys()),
            command=self.alterar_plano
        )
        self.combo_plano.grid(
            row=2,
            column=0,
            padx=20,
            pady=(0, 20),
            sticky="ew"
        )

        # ================= TIPO =================

        ctk.CTkLabel(
            self,
            text="Tipo do Aluno"
        ).grid(row=1, column=1, padx=20, sticky="w")

        self.tipo = ctk.CTkLabel(
            self,
            text="Mensalista",
            font=ctk.CTkFont(weight="bold")
        )

        self.tipo.grid(
            row=2,
            column=1,
            padx=20,
            sticky="w"
        )

        # ================= VALOR =================

        ctk.CTkLabel(
            self,
            text="Valor Mensal"
        ).grid(row=3, column=0, padx=20, sticky="w")

        self.valor = ctk.CTkLabel(
            self,
            text="R$ 90,00",
            font=ctk.CTkFont(size=18, weight="bold")
        )

        self.valor.grid(
            row=4,
            column=0,
            padx=20,
            pady=(0, 20),
            sticky="w"
        )

        # ================= PAGAMENTO =================

        ctk.CTkLabel(
            self,
            text="Forma de Pagamento"
        ).grid(row=3, column=1, padx=20, sticky="w")

        self.pagamento = ctk.CTkComboBox(
            self,
            values=[
                "Pix",
                "Boleto",
                "Cartão"
            ]
        )

        self.pagamento.grid(
            row=4,
            column=1,
            padx=20,
            pady=(0, 20),
            sticky="ew"
        )

        # ================= DIA VENCIMENTO =================

        ctk.CTkLabel(
            self,
            text="Dia do Vencimento"
        ).grid(row=5, column=0, padx=20, sticky="w")

        self.vencimento = ctk.CTkComboBox(
            self,
            values=[str(i) for i in range(1, 29)]
        )

        self.vencimento.grid(
            row=6,
            column=0,
            padx=20,
            pady=(0, 20),
            sticky="ew"
        )

        # ================= CARTÃO =================

        ctk.CTkLabel(
            self,
            text="Número do Cartão"
        ).grid(row=7, column=0, padx=20, sticky="w")

        self.numero = ctk.CTkEntry(self)

        self.numero.grid(
            row=8,
            column=0,
            padx=20,
            pady=(0, 20),
            sticky="ew"
        )

        ctk.CTkLabel(
            self,
            text="Titular"
        ).grid(row=7, column=1, padx=20, sticky="w")

        self.titular = ctk.CTkEntry(self)

        self.titular.grid(
            row=8,
            column=1,
            padx=20,
            pady=(0, 20),
            sticky="ew"
        )

        ctk.CTkLabel(
            self,
            text="Validade"
        ).grid(row=9, column=0, padx=20, sticky="w")

        self.validade = ctk.CTkEntry(
            self,
            placeholder_text="MM/AA"
        )

        self.validade.grid(
            row=10,
            column=0,
            padx=20,
            pady=(0, 20),
            sticky="ew"
        )

        ctk.CTkLabel(
            self,
            text="CVV"
        ).grid(row=9, column=1, padx=20, sticky="w")

        self.cvv = ctk.CTkEntry(
            self,
            show="*"
        )

        self.cvv.grid(
            row=10,
            column=1,
            padx=20,
            pady=(0, 20),
            sticky="ew"
        )

        # ================= PADRÕES =================

        self.combo_plano.set("Basic")
        self.pagamento.set("Pix")
        self.vencimento.set("10")

        self.alterar_plano("Basic")

    def alterar_plano(self, plano):

        valor = self.PLANOS[plano]

        self.valor.configure(
            text=f"R$ {valor:.2f}".replace(".", ",")
        )

        if plano == "Diarista":
            self.tipo.configure(text="Diarista")
        else:
            self.tipo.configure(text="Mensalista")

    def validar(self):

        plano = self.combo_plano.get()

        forma = self.pagamento.get()

        self.dados["plano"] = plano
        self.dados["tipo_aluno"] = self.tipo.cget("text")
        self.dados["valor_plano"] = self.PLANOS[plano]
        self.dados["forma_pagamento"] = forma
        self.dados["dia_vencimento"] = int(self.vencimento.get())

        if forma == "Cartão":

            if self.numero.get().strip() == "":
                print("Informe o número do cartão.")
                return False

            if self.titular.get().strip() == "":
                print("Informe o titular do cartão.")
                return False

            if self.validade.get().strip() == "":
                print("Informe a validade do cartão.")
                return False

            if self.cvv.get().strip() == "":
                print("Informe o CVV.")
                return False

            self.dados["numero_cartao"] = self.numero.get().strip()
            self.dados["titular_cartao"] = self.titular.get().strip()
            self.dados["validade_cartao"] = self.validade.get().strip()
            self.dados["cvv"] = self.cvv.get().strip()

        return True