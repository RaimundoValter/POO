# models/colaborador.py
from sqlalchemy import Column, String, Integer, Float
from models.base import FitTrackBaseModel, AuditoriaMixin

class ColaboradorModel(FitTrackBaseModel, AuditoriaMixin):
    """Tabela unificada para todos que trabalham ou prestam serviços na academia"""
    __tablename__ = "colaboradores"

    nome = Column(String(100), nullable=False)
    idade = Column(Integer, nullable=False)
    genero = Column(String(20), nullable=True)
    cpf_cnpj = Column(String(14), unique=True, nullable=False, index=True)
    email = Column(String(100), unique=True, nullable=False)
    contato = Column(String(20), nullable=False)
    
    # Atribuições Corporativas e Níveis de Acesso
    cargo = Column(String(50), nullable=False) # Gerente, Professor, Recepcionista, RH
    tipo_colaborador = Column(String(30), nullable=False) # CLT, Estagiario, PJ, Prestador
    
    # Informações Financeiras e Contratuais
    salario_base = Column(Float, nullable=False, default=0.0)
    valor_hora = Column(Float, nullable=True, default=0.0) # Para professores/prestadores por hora
    banco = Column(String(50), nullable=True)
    agencia = Column(String(20), nullable=True)
    conta = Column(String(30), nullable=True)