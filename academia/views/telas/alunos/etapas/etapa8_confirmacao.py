import customtkinter as ctk


class Etapa8Confirmacao(ctk.CTkScrollableFrame):

    def __init__(self, master, dados):
        super().__init__(master, fg_color="transparent")

        self.dados = dados

        titulo = ctk.CTkLabel(
            self,
            text="Confirmação da Matrícula",
            font=ctk.CTkFont(size=28, weight="bold")
        )

        titulo.pack(pady=(20, 10))

        descricao = ctk.CTkLabel(
            self,
            text="Confira todas as informações antes de finalizar o cadastro.",
            text_color="#A0A0A0"
        )

        descricao.pack(pady=(0, 20))

        self.resumo = ctk.CTkTextbox(
            self,
            width=850,
            height=450
        )

        self.resumo.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=(0, 20)
        )

        texto = f"""
==================== RESUMO DA MATRÍCULA ====================

DADOS PESSOAIS
------------------------------------------------------------

Nome: {dados.get("nome","")}
Nome Social: {dados.get("nome_social","")}
CPF: {dados.get("cpf","")}
Data de Nascimento: {dados.get("data_nascimento","")}
Idade: {dados.get("idade","")}
Gênero: {dados.get("genero","")}
E-mail: {dados.get("email","")}

CONTATO
------------------------------------------------------------

País: {dados.get("pais","")}
Estado: {dados.get("estado","")}
Telefone: ({dados.get("ddd","")}) {dados.get("telefone","")}

ENDEREÇO
------------------------------------------------------------

Rua: {dados.get("rua","")}
Número: {dados.get("numero","")}
Bairro: {dados.get("bairro","")}
CEP: {dados.get("cep","")}

PLANO
------------------------------------------------------------

Plano: {dados.get("plano","")}
Tipo do Aluno: {dados.get("tipo_aluno","")}
Forma de Pagamento: {dados.get("pagamento","")}
Dia do Vencimento: {dados.get("dia_vencimento","")}

SAÚDE
------------------------------------------------------------

Situação: {dados.get("saude","")}
Objetivo: {dados.get("objetivo","")}

Restrições Médicas:

{dados.get("restricoes","")}

Observações:

{dados.get("observacoes","")}

RESPONSÁVEL LEGAL
------------------------------------------------------------

Nome: {dados.get("responsavel_nome","")}
CPF: {dados.get("responsavel_cpf","")}
Telefone: {dados.get("responsavel_telefone","")}
Parentesco: {dados.get("responsavel_parentesco","")}

PERSONAL TRAINER
------------------------------------------------------------

Tipo: {dados.get("tipo_personal","")}

Personal da Academia:
{dados.get("personal_academia","")}

Personal Particular:
Nome: {dados.get("personal_nome","")}
Especialidade: {dados.get("personal_especialidade","")}
Telefone: {dados.get("personal_telefone","")}

FOTO
------------------------------------------------------------

{dados.get("foto_path","Nenhuma foto selecionada")}

============================================================

Ao finalizar o cadastro o sistema irá:

✓ Validar CPF
✓ Validar E-mail
✓ Validar dados obrigatórios
✓ Criar objeto Aluno
✓ Salvar no Banco de Dados SQLite
✓ Concluir a matrícula

============================================================
"""

        self.resumo.insert("1.0", texto)
        self.resumo.configure(state="disabled")

        aviso = ctk.CTkLabel(
            self,
            text="Clique em 'Finalizar Cadastro' para concluir a matrícula.",
            text_color="#38B000",
            font=ctk.CTkFont(
                size=16,
                weight="bold"
            )
        )

        aviso.pack(pady=(0, 20))

    def validar(self):
        return True