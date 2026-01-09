import pytest

from tests.configtest import db_session
from app.repositories.produto_repository import ProdutoRepository

def test_create(db_session):
    class produto():
        nome = 'Teste'
        descricao = 'teste'
        preco = 10
        estoque = 10

    rep = ProdutoRepository(db_session)

    novo_produto = rep.create(produto)