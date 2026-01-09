from pydantic import BaseModel, EmailStr, ConfigDict, field_validator
from typing import Optional
import re

from app.exceptions.business import BusinessException

# SAIDA PADRAO
class Cliente(BaseModel):
    id: int
    nome: str
    email: EmailStr
    documento: str
    telefone: Optional[str] = None

# ENTRADA(CREATE/UPDATE)
class ClienteRequest(BaseModel):
    nome: str
    email: EmailStr
    documento: str
    telefone: Optional[str] = None

    @field_validator('documento')
    @classmethod
    def validar_documento(cls, v: str) -> str:
        doc = re.sub(r"\D", "", v)

        if len(doc) not in (11, 14):
            raise BusinessException('Documento inválido')

        return doc

    model_config = ConfigDict(from_attributes=True)

class LoginCliente(BaseModel):
    email: EmailStr

# RESPONSES
class ClienteResponse(BaseModel):
    id: int
    nome: str
    email: EmailStr

    model_config = ConfigDict(from_attributes=True)

class LoginResponse(BaseModel):
    token: str

    model_config = ConfigDict(from_attributes=True)