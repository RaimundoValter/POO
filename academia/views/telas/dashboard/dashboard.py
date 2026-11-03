import customtkinter as ctk


class Dashboard(ctk.CTkFrame):

    def __init__(self, mestre):
        super().__init__(master=mestre)

        self.configure(
            fg_color="#242424",
            corner_radius=0
        )

        self.criar_interface()

    def criar_interface(self):

        titulo = ctk.CTkLabel(
            self,
            text="Dashboard",
            font=ctk.CTkFont(size=30, weight="bold")
        )
        titulo.pack(anchor="w", padx=30, pady=(30, 10))

        descricao = ctk.CTkLabel(
            self,
            text="Bem-vindo ao GymCore ERP.",
            text_color="#A0A0A0"
        )
        descricao.pack(anchor="w", padx=30)