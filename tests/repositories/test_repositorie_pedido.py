import pytest

from tests.configtest import db_session, pedido_repository as repo

from app.exceptions.repositories import RepositoryException

def test_get_unico_pedido(repo):
    result = repo.get_pedido(2)

    assert result.id == 2
    assert result.status == "PENDENTE"

def test_cancelar_pedido(repo):
    result = repo.cancelar_pedido(2)
    assert result.status == 'CANCELADO'

def test_registrar_pedido(repo):
    class ItemPedido():
        produto = 1
        quantidade = 10

    item = ItemPedido()

    class Pedido():
        cliente = 1
        data = '2025-12-10 10:00:00'
        itens = [item]

    pedido = Pedido()

    novo_pedido = repo.registrar_pedido(pedido)

    assert novo_pedido.cliente_id == 1
    assert novo_pedido.data == '2025-12-10 10:00:00'

def test_pedido_inexistente(repo):
    class ItemPedido():
        produto = 1
        quantidade = 10
        preco_unitario = 10

    with pytest.raises(RepositoryException) as exc:
        repo.registrar_item_pedido(40, ItemPedido())

    assert exc.value.detail == 'Violação de integridade'
    assert 'Chave (pedido_id)=(40) não está presente na tabela "pedidos' in str(exc.value.error_msg)

def test_produto_inexistente(repo):
    class ItemPedido():
        produto = 100
        quantidade = 10
        preco_unitario = 100

    with pytest.raises(RepositoryException) as exc:
        repo.registrar_item_pedido(2, ItemPedido())

    assert exc.value.detail == 'Violação de integridade'
    assert 'Chave (produto_id)=(100) não está presente na tabela "produtos"' in str(exc.value.error_msg)