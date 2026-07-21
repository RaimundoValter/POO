import customtkinter as ctk


class BarraLateral(ctk.CTkFrame):

    def __init__(self, mestre, on_navegar):
        super().__init__(master=mestre)

        self.on_navegar = on_navegar

        self.configure(
            width=250,
            corner_radius=0,
            fg_color="#181818"
        )

        self.criar_cabecalho()
        self.criar_menu()

    def criar_cabecalho(self):

        self.titulo_sistema = ctk.CTkLabel(
            self,
            text="GymCore ERP",
            font=ctk.CTkFont(size=20, weight="bold"),
            text_color="white"
        )
        self.titulo_sistema.pack(
            padx=20,
            pady=(30, 5),
            anchor="w"
        )

        self.subtitulo = ctk.CTkLabel(
            self,
            text="Gestão para Academias",
            font=ctk.CTkFont(size=12),
            text_color="#9E9E9E"
        )

        self.subtitulo.pack(
            padx=20,
            pady=(0, 20),
            anchor="w"
        )

        self.separador = ctk.CTkFrame(
            self,
            height=2,
            fg_color="#2F2F2F"
        )

        self.separador.pack(
            fill="x",
            padx=20,
            pady=(0, 20)
        )

    def criar_menu(self):

        self.criar_botao_menu(
            "Dashboard",
            lambda: self.on_navegar("dashboard")
        ).pack(
            fill="x",
            padx=20,
            pady=5
        )

        self.criar_botao_menu(
            "Matrícula de Alunos",
            lambda: self.on_navegar("alunos")
        ).pack(
            fill="x",
            padx=20,
            pady=5
        )

        self.criar_botao_menu(
            "Controle de Funcionários",
            self.clique_funcionarios
        ).pack(
            fill="x",
            padx=20,
            pady=5
        )

        self.criar_botao_menu(
            "Banco de Talentos / RH",
            self.clique_rh
        ).pack(
            fill="x",
            padx=20,
            pady=5
        )

    def criar_botao_menu(self, texto, comando):

        return ctk.CTkButton(
            self,
            text=texto,
            command=comando,
            fg_color="transparent",
            text_color="#AAAAAA",
            hover_color="#2B2B2B",
            corner_radius=8,
            anchor="w",
            height=40
        )

    def clique_funcionarios(self):
        print("Tela de funcionários ainda não implementada.")

    def clique_rh(self):
        print("Tela de RH ainda não implementada.")