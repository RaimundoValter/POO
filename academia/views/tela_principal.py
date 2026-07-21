import sys
import os

# Determina o diretório raiz (academia) e adiciona ao caminho de busca do Python
raiz_do_projeto = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if raiz_do_projeto not in sys.path:
    sys.path.insert(0, raiz_do_projeto)

import customtkinter as ctk

# Agora as importações abaixo funcionarão sem falhar no 'database' ou 'services'
from views.components.barra_lateral import BarraLateral
from views.components.conteudo_principal import ConteudoPrincipal


ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


class TelaPrincipal(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.title("GymCore ERP")
        self.geometry("1400x800")
        self.minsize(1200, 700)

        self.configure(fg_color="#1E1E1E")

        # 1. Área principal (direita)
        self.conteudo_principal = ConteudoPrincipal(self)
        self.conteudo_principal.pack(
            side="left",
            fill="both",
            expand=True
        )

        # 2. Barra lateral (esquerda)
        # Passamos a função genérica 'mudar_tela' do conteúdo principal
        self.barra_lateral = BarraLateral(
            self,
            on_navegar=self.conteudo_principal.mudar_tela
        )

        self.barra_lateral.pack(
            side="left",
            fill="y",
            before=self.conteudo_principal
        )


if __name__ == "__main__":
    app = TelaPrincipal()
    app.mainloop()