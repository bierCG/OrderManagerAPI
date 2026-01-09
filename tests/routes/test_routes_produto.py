from tests.configtest import test_client, db_session
from tests.settings import settings

def test_create_produto(test_client):
    payload = {
        'nome': 'teste',
        'descricao': 'descricao',
        'preco': 111,
        'estoque': 20
    }

    response = test_client.post(
        '/produtos/',
        headers = {'Authorization': f'Bearer {settings.ADMIN_TOKEN}'},
        json = payload
    )

    data = response.json()

    assert response.status_code == 201
    assert data['nome'] == 'teste'

def test_update_produto(test_client):
    payload = {
        'nome': 'TestUpdate',
        'descricao': 'descricaoupdate',
        'preco': 222,
        'estoque': 30
    }

    response = test_client.put(
        '/produtos/1',
        headers = {'Authorization': f'Bearer {settings.ADMIN_TOKEN}'},
        json = payload
    )

    assert response.status_code == 200
    assert response.json()['nome'] == 'TestUpdate'

def test_delete_produto(test_client):
    response = test_client.delete(
        '/produtos/12   ',
        headers = {'Authorization': f'Bearer {settings.ADMIN_TOKEN}'}
    )

    assert response.status_code == 200
    assert response.json()['nome'] == 'Produto_teste_3'