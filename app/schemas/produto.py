from pydantic import BaseModel, ConfigDict

class ProdutoCreate(BaseModel):
    nome: str
    descricao: str
    preco: float
    estoque: int

class ProdutoResponse(BaseModel):
    id: int
    nome: str
    descricao: str
    preco: float
    estoque: int
    # ativo: bool

    model_config = ConfigDict(from_attributes=True)

class DeleteResponse(BaseModel):
    id: int
    nome: str

    model_config = ConfigDict(from_attributes=True)