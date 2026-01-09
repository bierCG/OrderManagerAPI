from sqlalchemy import Column, String, Integer, Float, Boolean

from app.database.base import Base

class Produto(Base):
    __tablename__ = 'produtos'
    id = Column(Integer, primary_key=True)
    nome = Column(String)
    descricao = Column(String)
    preco = Column(Float)
    estoque = Column(Integer)
    ativo = Column(Boolean)