import pytest
from datetime import datetime

from pydantic import ValidationError
from app.schemas.pedido import PedidoCreate, PedidoResponse, PedidoCliente, Item

# --- Request ---

def test_pedido_create():
    pedido = PedidoCreate(
        cliente = 1,
        data = datetime.now(),
        itens = [Item(produto = 1, quantidade = 3), Item(produto = 2, quantidade = 5)]
    )

    assert pedido.cliente == 1
    assert pedido.itens[1].produto == 2

def test_wrong_client():
    with pytest.raises(ValidationError):
        PedidoCreate(
            cliente = None,
            data = datetime.now(),
            itens = [Item(produto = 1, quantidade = 3)]
        )

def test_wrong_date_create():
    with pytest.raises(ValidationError):
        PedidoCreate(
            cliente = 1,
            data = datetime,
            itens = [Item(produto = 1, quantidade = 3)]
        )

def test_order_without_itens():
    with pytest.raises(ValidationError):
        PedidoCreate(
            cliente = 1,
            data = datetime.now(),
            itens = None
        )

# --- Response ---

def test_pedido_response():
    response = PedidoResponse(
        id = 2,
        cliente = PedidoCliente(id=1, nome='Produto Para Teste'),
        data = datetime.now(),
        total = 99.99,
        status = 'PENDENTE'
    )
    assert response.status == 'PENDENTE'

def test_wrong_date_response():
    with pytest.raises(ValidationError):
        PedidoResponse(
            id = 2,
            cliente = PedidoCliente(id=1, nome='Produto Para Teste'),
            data = datetime,
            total = 99.99,
            status = 'PENDENTE'
        )

def test_without_total():
    with pytest.raises(ValidationError):
        PedidoResponse(
            id = 1,
            cliente = PedidoCliente(id=1, nome='Produto Para Teste'),
            data = datetime.now(),
            total = None,
            status = 'PENDENTE'
        )