from fastapi import APIRouter, Depends

from app.database.connection import get_db
from app.core.security import get_user, get_adm

from app.services.pedido_service import PedidoService

from app.schemas.pedido import PedidoCreate
from app.schemas.pedido import PedidoResponse

router = APIRouter(
    prefix = '/pedidos',
    tags = ['Pedidos']    
)

def get_service(session = Depends(get_db)):
    return PedidoService(session)

@router.get(
    '/',
    response_model = list[PedidoResponse],
    summary = 'Listar todos os pedidos'
)
def list_pedidos(
    usuario: str = Depends(get_user),
    service: PedidoService = Depends(get_service)
):
    return service.get_all()

@router.get(
    '/{pedido_id}',
    response_model = PedidoResponse,
    summary = 'Retorna o pedido do id fornecido'
)
def get_pedido(
    pedido_id: int,
    usuario: str = Depends(get_user),
    service: PedidoService = Depends(get_service)
):
    return service.get_pedido(pedido_id)

@router.post(
    '/',
    status_code = 201,
    response_model = PedidoResponse,
    summary = 'Registra e retorna os dados do pedido'
)
def create_pedido(
    pedido: PedidoCreate,
    usuario: str = Depends(get_adm),
    service: PedidoService = Depends(get_service)
):
    return service.registrar_pedido(pedido)
    
@router.patch(
    '/{pedido_id}/cancelar',
    response_model = PedidoResponse,
    summary = 'Cancela o pedido e retorna suas informações atualizadas'
)
def cancel_pedido(
    pedido_id: int,
    usuario: str = Depends(get_adm),
    service: PedidoService = Depends(get_service)
):
    return service.cancelar_pedido(pedido_id)