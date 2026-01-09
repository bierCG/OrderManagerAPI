from tests.settings import settings
from tests.configtest import test_client, db_session
from tests.utils.payloads import pl_routes_pedido as payload

messages = {
    'get_order': 'PENDENTE',
    'register_order': 'PENDENTE',
    'cancel_order': 'CANCELADO'
}

def auth_header(token: str):
    return {'Authorization': f'Bearer {token}'}

def test_get_order(test_client):
    order_id = 2
    response = test_client.get(
        f'/pedidos/{order_id}',
        headers = auth_header(settings.USER_TOKEN)
    )

    assert response.status_code == 200
    assert response.json()['status'] == messages['get_order']

def test_registrar_pedido(test_client):
    response = test_client.post(
        '/pedidos/',
        json = payload['register_order'],
        headers = auth_header(settings.ADMIN_TOKEN)
    )

    assert response.status_code == 201
    assert response.json()['status'] == messages['register_order']

def test_cancel_order(test_client):
    order_id = 2
    response = test_client.patch(
        f'/pedidos/{order_id}/cancelar',
        headers = auth_header(settings.ADMIN_TOKEN)
    )

    assert response.status_code == 200
    assert response.json()['status'] == messages['cancel_order']

def test_produto_nao_existe(test_client):
    response = test_client.post(
        '/pedidos/',
        json = payload['produto_nao_existe'],
        headers = auth_header(settings.ADMIN_TOKEN)
    )

    assert response.status_code == 404
    assert response.json()['detail'] == 'Produto não encontrado'