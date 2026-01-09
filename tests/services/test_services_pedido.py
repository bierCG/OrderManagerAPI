from app.main import app
from tests.settings import settings
from fastapi.testclient import TestClient
from tests.utils.payloads import pl_services_pedido as payload

client = TestClient(app)

messages = {
    'pedido_vazio': 'Pedido deve possuir ao menos um item',
    'cliente_inexistente': 'Cliente não encontrado',
    'cliente_inativo': 'Cliente inativo',
    'estoque_insuficiente': 'Estoque insuficiente',
    'produto_inexistente': 'Produto não encontrado',
    'pedido_ja_cancelado': 'Pedido já foi cancelado'
}

def auth_header(token: str):
    return {'Authorization': f'Bearer {token}'}

def test_pedido_vazio():
    response = client.post(
        '/pedidos/',
        headers = auth_header(settings.ADMIN_TOKEN),
        json = payload['pedido_vazio']
    )

    assert response.status_code == 422
    assert response.json()['detail'] == messages['pedido_vazio'] 

def test_cliente_inexistente():
    response = client.post(
        '/pedidos/',
        headers = auth_header(settings.ADMIN_TOKEN),
        json = payload['cliente_inexistente']
    )

    # assert response.status_code == 404
    assert response.json()['detail'] == messages['cliente_inexistente'] 

def test_cliente_inativo():
    response = client.post(
        '/pedidos/',
        headers = auth_header(settings.ADMIN_TOKEN),
        json = payload['cliente_inativo']
    )

    assert response.status_code == 409
    assert response.json()['detail'] == messages['cliente_inativo'] 

def test_produto_nao_encontrado():
    response = client.post(
        '/pedidos/',
        headers = auth_header(settings.ADMIN_TOKEN),
        json = payload['produto_inexistente']
    )

    assert response.status_code == 404
    assert response.json()['detail'] == messages['produto_inexistente']

def test_estoque_insuficiente():
    response = client.post(
        '/pedidos/',
        headers = auth_header(settings.ADMIN_TOKEN),
        json = payload['estoque_insuficiente']
    )

    assert response.status_code == 409
    assert response.json()['detail'] == messages['estoque_insuficiente']

def test_pedido_ja_cancelado():
    response = client.patch(
        '/pedidos/36/cancelar',
        headers = auth_header(settings.ADMIN_TOKEN)
    )

    assert response.status_code == 409
    assert response.json()['detail'] == messages['pedido_ja_cancelado']