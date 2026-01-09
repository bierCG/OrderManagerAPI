from tests.settings import settings
from tests.configtest import test_client, db_session

def test_create_cliente_route(test_client):
    payload = {
        "nome": "Cliente de Teste",
        "email": "cliente_teste@email.com",
        "documento": "12345678903",
        "telefone": "11977776666"
    }

    response = test_client.post(
        "/clientes/",
        json = payload,
        headers = {'Authorization': f'Bearer {settings.ADMIN_TOKEN}'}
    )

    assert response.status_code == 201
    data = response.json()

    assert data["nome"] == "Cliente de Teste"
    assert data["email"] == "cliente_teste@email.com"

def test_update_cliente(test_client):
    payload = {
        "nome": "Cliente de Teste Update",
        "email": "cliente_teste_update@email.com",
        "documento": "12345678903",
        "telefone": "11977776666"
    }

    response = test_client.put(
        "/clientes/1",
        json = payload,
        headers = {'Authorization': f'Bearer {settings.ADMIN_TOKEN}'}
    )

    assert response.status_code == 200
    data = response.json()

    assert data["nome"] == "Cliente de Teste Update"
    assert data["email"] == "cliente_teste_update@email.com"

def test_delte_cliente(test_client):
    response = test_client.delete(
        '/clientes/13',
        headers = {'Authorization': f'Bearer {settings.ADMIN_TOKEN}'}
    )

    data = response.json()

    assert response.status_code == 200
    assert data['nome'] == 'Cliente_Test_Delete'
    assert data['email'] == 'cliente_test_delete@gmail.com'

def test_documento_invalido(test_client):
    payload = {
        "nome": "Cliente de Teste",
        "email": "cliente_teste@email.com",
        "documento": "123",
        "telefone": "11977776666"
    }

    response = test_client.post(
        "/clientes/",
        json = payload,
        headers = {'Authorization': f'Bearer {settings.ADMIN_TOKEN}'}
    )

    assert response.status_code == 400
    assert response.json()["detail"] == "Documento inválido"