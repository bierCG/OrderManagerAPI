import pytest

from tests.configtest import db_session

from app.repositories.cliente_repository import ClienteRepository
from app.exceptions.repositories import RepositoryException

def test_create_cliente(db_session):
    class cliente():
        nome = 'tst_nome_cliente'
        email = 'email_teste_2@email.com'
        documento = '10110101010'
        telefone = ''

    repo = ClienteRepository(db_session)

    novo_cliente = repo.create(cliente)


def test_documento_duplicado(db_session):
    class cliente():
        nome = 'tst_nome_cliente'
        email = 'email_teste@email.com'
        documento = '00000000000'
        telefone = ''

    repo = ClienteRepository(db_session)

    with pytest.raises(RepositoryException) as exc:
        repo.create(cliente)

    assert 'Violação de integridade' in str(exc.value.detail)
    assert 'documento' in str(exc.value.error_msg)


def test_email_duplicado(db_session):
    class cliente():
        nome = 'tst_nome_cliente',
        email = 'cliente_test@email.com'
        documento = '11111111111'
        telefone = ''

    repo = ClienteRepository(db_session)

    with pytest.raises(RepositoryException) as exc:
        repo.create(cliente)

    assert 'Violação de integridade' in str(exc.value.detail)
    assert 'email' in str(exc.value.error_msg)