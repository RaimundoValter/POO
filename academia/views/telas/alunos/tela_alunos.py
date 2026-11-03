import customtkinter as ctk

from views.telas.alunos.janela_cadastro_aluno import JanelaCadastroAluno


class TelaAlunos(ctk.CTkFrame):

    def __init__(self, mestre):
        super().__init__(master=mestre)

        self.configure(
            fg_color="#242424",
            corner_radius=0
        )

        self.criar_interface()

    def criar_interface(self):

        # ===== Título =====
        self.titulo = ctk.CTkLabel(
            self,
            text="👥 Alunos",
            font=ctk.CTkFont(size=28, weight="bold")
        )
        self.titulo.pack(
            anchor="w",
            padx=30,
            pady=(30, 10)
        )

        # ===== Descrição =====
        self.descricao = ctk.CTkLabel(
            self,
            text="Gerencie os alunos cadastrados na academia.",
            text_color="#A0A0A0"
        )
        self.descricao.pack(
            anchor="w",
            padx=30,
            pady=(0, 20)
        )

        # ===== Barra de ações =====
        self.barra_acoes = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )
        self.barra_acoes.pack(
            fill="x",
            padx=30
        )

        # Novo Aluno
        self.botao_novo = ctk.CTkButton(
            self.barra_acoes,
            text="+ Novo Aluno",
            width=140,
            command=self.abrir_janela_cadastro
        )
        self.botao_novo.pack(side="left", padx=(0, 10))

        # Editar
        self.botao_editar = ctk.CTkButton(
            self.barra_acoes,
            text="✏ Editar",
            width=120,
            fg_color="#4B5563",
            hover_color="#374151",
            command=self.editar_aluno
        )
        self.botao_editar.pack(side="left", padx=(0, 10))

        # Excluir
        self.botao_excluir = ctk.CTkButton(
            self.barra_acoes,
            text="🗑 Excluir",
            width=120,
            fg_color="#B91C1C",
            hover_color="#991B1B",
            command=self.excluir_aluno
        )
        self.botao_excluir.pack(side="left")

        # Campo de pesquisa
        self.campo_pesquisa = ctk.CTkEntry(
            self,
            placeholder_text="Pesquisar aluno...",
            width=350
        )
        self.campo_pesquisa.pack(
            anchor="w",
            padx=30,
            pady=(25, 20)
        )

        # Área da tabela
        self.area_tabela = ctk.CTkFrame(
            self,
            fg_color="#2D2D2D",
            corner_radius=10
        )
        self.area_tabela.pack(
            fill="both",
            expand=True,
            padx=30,
            pady=(0, 30)
        )

        self.label = ctk.CTkLabel(
            self.area_tabela,
            text="Tabela de alunos (em construção)",
            font=ctk.CTkFont(size=16)
        )
        self.label.pack(expand=True)

    # ==========================
    # Eventos
    # ==========================

    def abrir_janela_cadastro(self):
        JanelaCadastroAluno(self)

    def editar_aluno(self):
        print("Editar aluno")

    def excluir_aluno(self):
        print("Excluir aluno")