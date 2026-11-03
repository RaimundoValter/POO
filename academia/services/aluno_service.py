from datetime import datetime

from models.aluno import AlunoModel
from repositories.aluno_repository import AlunoRepository


class AlunoService:

    def __init__(self, repository: AlunoRepository):
        self.repository = repository

    def cadastrar_aluno(self, dados: dict) -> AlunoModel:
        """
        Aplica as regras de negócio e cadastra um aluno.
        """

        # ================= CPF =================

        cpf_limpo = "".join(filter(str.isdigit, dados.get("cpf", "")))

        if self.repository.buscar_por_cpf(cpf_limpo):
            raise ValueError(
                "Cadastro recusado: este CPF já está cadastrado."
            )

        # ================= DATA DE NASCIMENTO =================

        try:
            data_nascimento = datetime.strptime(
                dados.get("data_nascimento"),
                "%d/%m/%Y"
            ).date()
        except Exception:
            raise ValueError(
                "Data de nascimento inválida. Utilize o formato DD/MM/AAAA."
            )

        hoje = datetime.today().date()

        idade = (
            hoje.year
            - data_nascimento.year
            - (
                (hoje.month, hoje.day)
                < (data_nascimento.month, data_nascimento.day)
            )
        )

        # ================= RESPONSÁVEL =================

        responsavel = dados.get(
            "responsavel_legal",
            ""
        ).strip()

        if idade < 18 and len(responsavel) < 3:
            raise ValueError(
                "Dados do responsável são obrigatórios para menores de idade."
            )

        # ================= CONTATO =================

        contato = (
            f"({dados.get('ddd', '')}) "
            f"{dados.get('telefone', '')}"
        )

        # ================= ENDEREÇO =================

        endereco = (
            f"{dados.get('rua', '')}, "
            f"{dados.get('numero', '')} - "
            f"{dados.get('bairro', '')} - "
            f"CEP {dados.get('cep', '')}"
        )

        # ================= ALUNO =================

        novo_aluno = AlunoModel(
            nome=dados.get("nome"),
            nome_social=dados.get("nome_social"),
            data_nascimento=data_nascimento,
            genero=dados.get("genero"),

            cpf=cpf_limpo,
            email=dados.get("email"),
            contato=contato,
            endereco=endereco,

            tipo_aluno=dados.get("tipo_aluno", "Regular"),
            plano=dados.get("plano"),
            dia_vencimento=int(dados.get("dia_vencimento", 10)),
            status="Ativo",

            token_gateway_pagamento=None,

            consentimento_lgpd=bool(
                dados.get("consentimento_lgpd", False)
            ),

            foto_path=dados.get("foto_path"),

            situacao_saude=dados.get("saude"),
            objetivo_treino=dados.get("objetivo"),
            restricoes_medicas=dados.get("restricoes"),
            observacoes=dados.get("observacoes")
        )

        return self.repository.salvar(novo_aluno)