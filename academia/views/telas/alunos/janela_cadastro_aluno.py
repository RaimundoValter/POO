import customtkinter as ctk

from config.database import SessionLocal
from repositories.aluno_repository import AlunoRepository
from services.aluno_service import AlunoService

from views.telas.alunos.etapas.etapa1_dados_pessoais import Etapa1DadosPessoais
from views.telas.alunos.etapas.etapa2_contato import Etapa2Contato
from views.telas.alunos.etapas.etapa3_endereco import Etapa3Endereco
from views.telas.alunos.etapas.etapa4_plano_pagamento import Etapa4PlanoPagamento
from views.telas.alunos.etapas.etapa5_saude import Etapa5Saude
from views.telas.alunos.etapas.etapa6_responsavel import Etapa6Responsavel
from views.telas.alunos.etapas.etapa7_personal import Etapa7Personal
from views.telas.alunos.etapas.etapa8_confirmacao import Etapa8Confirmacao


class JanelaCadastroAluno(ctk.CTkToplevel):

    TOTAL_ETAPAS = 8

    def __init__(self, mestre):
        super().__init__(master=mestre)

        self.title("Assistente de Matrícula")
        self.geometry("1000x650")
        self.resizable(False, False)

        self.grab_set()
        self.focus_force()

        self.dados = {}

        self.etapa_atual = 1
        self.tela_atual = None

        self.protocol("WM_DELETE_WINDOW", self.fechar)

        self.criar_interface()

    def criar_interface(self):

        self.label_titulo = ctk.CTkLabel(
            self,
            text="Matrícula de Novo Aluno",
            font=ctk.CTkFont(size=28, weight="bold")
        )
        self.label_titulo.pack(pady=(20, 5))

        self.label_etapa = ctk.CTkLabel(self, text="")
        self.label_etapa.pack()

        self.barra = ctk.CTkProgressBar(
            self,
            width=850
        )
        self.barra.pack(pady=15)
        self.barra.set(0)

        self.frame = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )
        self.frame.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=(0, 20)
        )

        frame_botoes = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )
        frame_botoes.pack(
            fill="x",
            padx=20,
            pady=(0, 20)
        )

        self.botao_voltar = ctk.CTkButton(
            frame_botoes,
            text="← Voltar",
            width=130,
            command=self.voltar
        )
        self.botao_voltar.pack(side="left")

        self.botao_proximo = ctk.CTkButton(
            frame_botoes,
            text="Próximo →",
            width=130,
            command=self.proximo
        )
        self.botao_proximo.pack(side="right")

        self.atualizar_tela()

    def atualizar_tela(self):

        if self.tela_atual:
            self.tela_atual.destroy()

        self.label_etapa.configure(
            text=f"Etapa {self.etapa_atual} de {self.TOTAL_ETAPAS}"
        )

        self.barra.set(
            self.etapa_atual / self.TOTAL_ETAPAS
        )

        telas = {
            1: Etapa1DadosPessoais,
            2: Etapa2Contato,
            3: Etapa3Endereco,
            4: Etapa4PlanoPagamento,
            5: Etapa5Saude,
            6: Etapa6Responsavel,
            7: Etapa7Personal,
            8: Etapa8Confirmacao
        }

        classe_tela = telas[self.etapa_atual]

        self.tela_atual = classe_tela(
            self.frame,
            self.dados
        )

        self.tela_atual.pack(
            fill="both",
            expand=True
        )

        self.botao_voltar.configure(
            state="normal" if self.etapa_atual > 1 else "disabled"
        )

        if self.etapa_atual == self.TOTAL_ETAPAS:

            self.botao_proximo.configure(
                text="Finalizar Cadastro",
                fg_color="#2ecc71"
            )

        else:

            self.botao_proximo.configure(
                text="Próximo →",
                fg_color="#1F6AA5"
            )

    def proximo(self):

        if hasattr(self.tela_atual, "validar"):

            if not self.tela_atual.validar():
                return

        if self.etapa_atual < self.TOTAL_ETAPAS:

            self.etapa_atual += 1
            self.atualizar_tela()

        else:

            self.finalizar()

    def voltar(self):

        if self.etapa_atual > 1:

            self.etapa_atual -= 1
            self.atualizar_tela()

    def finalizar(self):

        db = SessionLocal()

        try:

            repository = AlunoRepository(db)
            service = AlunoService(repository)

            aluno = service.cadastrar_aluno(self.dados)

            print("========================")
            print("CADASTRO FINALIZADO")
            print("========================")
            print(f"Aluno {aluno.nome} cadastrado com sucesso!")

            self.destroy()

        except Exception as erro:

            print("========================")
            print("ERRO AO CADASTRAR")
            print("========================")
            print(erro)

        finally:

            db.close()

    def fechar(self):

        self.grab_release()
        self.destroy()