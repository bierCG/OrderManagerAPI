from pydantic import BaseModel, ConfigDict, field_validator

from datetime import datetime

class Item(BaseModel):
    produto: int
    quantidade: int

    model_config = ConfigDict(from_attributes=True)

class PedidoCreate(BaseModel):
    cliente: int
    data: datetime
    itens: list[Item]

    model_config = ConfigDict(from_attributes=True)

class PedidoCliente(BaseModel):
    id: int
    nome: str

    model_config = ConfigDict(from_attributes=True)

class PedidoResponse(BaseModel):
    id: int
    cliente: str
    total: float
    data: datetime
    status: str

    model_config = ConfigDict(from_attributes=True)

    @field_validator("cliente", mode="before")
    def extract_cliente_nome(cls, value):
        return value.nome if value else None
    
class ItemPedidoInsert(BaseModel):
    produto: int
    quantidade: int
    preco_unitario: float    

class PedidoInsert(BaseModel):
    cliente: int
    data: datetime
    itens: list[ItemPedidoInsert]