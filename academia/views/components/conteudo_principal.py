import customtkinter as ctk

from views.telas.dashboard.dashboard import Dashboard
from views.telas.alunos.tela_alunos import TelaAlunos


class ConteudoPrincipal(ctk.CTkFrame):

    def __init__(self, mestre):
        super().__init__(master=mestre)

        self.configure(
            fg_color="#242424",
            corner_radius=0
        )

        self.criar_conteudo_inicial()

    def criar_conteudo_inicial(self):
        """Exibe o Dashboard na inicialização."""

        Dashboard(self).pack(
            fill="both",
            expand=True
        )

    def mostrar_tela_alunos(self):
        """Exibe a tela de alunos."""

        self.limpar_conteudo()

        TelaAlunos(self).pack(
            fill="both",
            expand=True
        )

    def mostrar_dashboard(self):
        """Exibe o Dashboard."""

        self.limpar_conteudo()

        Dashboard(self).pack(
            fill="both",
            expand=True
        )

    def limpar_conteudo(self):
        """Remove todos os widgets da área principal."""

        for widget in self.winfo_children():
            widget.destroy()

    def mudar_tela(self, tela):
        """
        Método utilizado pela barra lateral.
        """

        self.limpar_conteudo()

        if tela == "dashboard":
            Dashboard(self).pack(
                fill="both",
                expand=True
            )

        elif tela == "alunos":
            TelaAlunos(self).pack(
                fill="both",
                expand=True
            )

        else:
            Dashboard(self).pack(
                fill="both",
                expand=True
            )