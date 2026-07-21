import customtkinter as ctk


class Etapa5Saude(ctk.CTkScrollableFrame):

    def __init__(self, master, dados):
        super().__init__(master, fg_color="transparent")

        self.dados = dados

        self.grid_columnconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=1)

        titulo = ctk.CTkLabel(
            self,
            text="Saúde e Objetivos",
            font=ctk.CTkFont(size=26, weight="bold")
        )

        titulo.grid(
            row=0,
            column=0,
            columnspan=2,
            pady=(20, 30)
        )

        # ================= APTIDÃO =================

        ctk.CTkLabel(
            self,
            text="Declaração de Saúde"
        ).grid(
            row=1,
            column=0,
            sticky="w",
            padx=20
        )

        self.combo_saude = ctk.CTkComboBox(
            self,
            values=[
                "APTO",
                "INAPTO"
            ]
        )

        self.combo_saude.set("APTO")

        self.combo_saude.grid(
            row=2,
            column=0,
            padx=20,
            pady=(0, 20),
            sticky="ew"
        )

        # ================= OBJETIVO =================

        ctk.CTkLabel(
            self,
            text="Objetivo do Treino"
        ).grid(
            row=1,
            column=1,
            sticky="w",
            padx=20
        )

        self.combo_objetivo = ctk.CTkComboBox(
            self,
            values=[
                "Hipertrofia",
                "Emagrecimento",
                "Condicionamento Físico",
                "Reabilitação",
                "Saúde",
                "Outro"
            ]
        )

        self.combo_objetivo.set("Hipertrofia")

        self.combo_objetivo.grid(
            row=2,
            column=1,
            padx=20,
            pady=(0, 20),
            sticky="ew"
        )

        # ================= RESTRIÇÕES =================

        ctk.CTkLabel(
            self,
            text="Restrições Médicas"
        ).grid(
            row=3,
            column=0,
            columnspan=2,
            sticky="w",
            padx=20
        )

        self.texto_restricoes = ctk.CTkTextbox(
            self,
            height=120
        )

        self.texto_restricoes.grid(
            row=4,
            column=0,
            columnspan=2,
            padx=20,
            pady=(0, 20),
            sticky="ew"
        )

        # ================= OBSERVAÇÕES =================

        ctk.CTkLabel(
            self,
            text="Observações"
        ).grid(
            row=5,
            column=0,
            columnspan=2,
            sticky="w",
            padx=20
        )

        self.texto_obs = ctk.CTkTextbox(
            self,
            height=120
        )

        self.texto_obs.grid(
            row=6,
            column=0,
            columnspan=2,
            padx=20,
            pady=(0, 20),
            sticky="ew"
        )

    def validar(self):

        self.dados["saude"] = self.combo_saude.get()

        self.dados["objetivo"] = self.combo_objetivo.get()

        self.dados["restricoes"] = (
            self.texto_restricoes
            .get("1.0", "end")
            .strip()
        )

        self.dados["observacoes"] = (
            self.texto_obs
            .get("1.0", "end")
            .strip()
        )

        return True