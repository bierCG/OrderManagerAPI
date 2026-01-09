from sqlalchemy import Column, String, Integer, Boolean

from app.database.base import Base

class Cliente(Base):
    __tablename__ = 'clientes'
    id = Column(Integer, primary_key=True)
    nome = Column(String, nullable=False)
    email = Column(String, nullable=False)
    documento = Column(String, nullable=False)
    telefone = Column(String)
    ativo = Column(Boolean, default = True)