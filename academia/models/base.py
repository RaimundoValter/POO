# models/base.py
from datetime import datetime
from sqlalchemy import Column, Integer, DateTime
from config.database import Base

class FitTrackBaseModel(Base):
    """Classe base abstrata para todos os modelos de tabelas do sistema"""
    __abstract__ = True
    
    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

class AuditoriaMixin:
    """Mixin injetável para rastreamento de ações de usuários (Auditoria)"""
    criado_por_usuario_id = Column(Integer, nullable=True)
    modificado_por_usuario_id = Column(Integer, nullable=True)