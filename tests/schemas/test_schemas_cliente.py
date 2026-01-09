import pytest
from pydantic import ValidationError
from app.schemas.cliente import ClienteRequest


def test_cliente_schema_valido():
    data = {
        "nome": "João",
        "email": "joao@email.com",
        "documento": "12345678901",
        "telefone": "11999999999"
    }

    cliente = ClienteRequest(**data)

    assert cliente.nome == "João"
    assert cliente.email == "joao@email.com"


def test_cliente_schema_email_invalido():
    data = {
        "nome": "João",
        "email": "email_invalido",
        "documento": "12345678901",
        "telefone": "11999999999"
    }

    with pytest.raises(ValidationError):
        ClienteRequest(**data)