from sqlalchemy import Column, String, Integer, Float, DateTime, ForeignKey
from sqlalchemy.orm import relationship

from app.database.base import Base

class Pedido(Base):
    __tablename__ = 'pedidos'
    id = Column(Integer, primary_key=True)
    cliente_id = Column(Integer, ForeignKey('clientes.id'))
    total = Column(Float)
    data = Column(DateTime)
    status = Column(String, default='PENDENTE')

    cliente = relationship('Cliente')