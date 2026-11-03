from sqlalchemy import Column, String, Integer, Boolean, Date
from models.base import FitTrackBaseModel, AuditoriaMixin


class AlunoModel(FitTrackBaseModel, AuditoriaMixin):
    """Tabela que gerencia todos os matriculados na academia"""

    __tablename__ = "alunos"

    # ================= DADOS PESSOAIS =================

    nome = Column(String(100), nullable=False)
    nome_social = Column(String(100), nullable=True)
    data_nascimento = Column(Date, nullable=False)
    genero = Column(String(20), nullable=True)

    # ================= CONTATO =================

    cpf = Column(String(11), unique=True, nullable=False, index=True)
    email = Column(String(100), unique=True, nullable=False)
    contato = Column(String(20), nullable=False)
    endereco = Column(String(200), nullable=True)

    # ================= MATRÍCULA =================

    tipo_aluno = Column(String(50), default="Regular")
    plano = Column(String(50), nullable=False)
    dia_vencimento = Column(Integer, default=10, nullable=False)
    status = Column(String(20), default="Ativo", nullable=False)

    # ================= PAGAMENTO =================

    token_gateway_pagamento = Column(String(255), nullable=True)

    # ================= LGPD =================

    consentimento_lgpd = Column(Boolean, default=True, nullable=False)

    # ================= FOTO =================

    foto_path = Column(String(255), nullable=True)

    # ================= SAÚDE =================

    situacao_saude = Column(String(20), nullable=True)
    objetivo_treino = Column(String(100), nullable=True)
    restricoes_medicas = Column(String(1000), nullable=True)
    observacoes = Column(String(1000), nullable=True)

    # ================= RESPONSÁVEL =================

    responsavel_nome = Column(String(100), nullable=True)
    responsavel_telefone = Column(String(20), nullable=True)