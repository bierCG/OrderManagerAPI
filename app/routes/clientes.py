from fastapi import APIRouter, Depends

from app.database.connection import get_db
from app.core.security import get_user, get_adm

from app.services.cliente_service import ClienteService

from app.schemas.cliente import Cliente 
from app.schemas.cliente import ClienteRequest
from app.schemas.cliente import ClienteResponse

router = APIRouter(
    prefix = '/clientes',
    tags = ['Clientes']
) 
 
def get_service(session = Depends(get_db)):
    return ClienteService(session)

@router.get(
    '/',
    response_model = list[Cliente],
    summary = 'Listar todos os clientes'
)
def list_clientes(
    usuario: str = Depends(get_user),
    service: ClienteService = Depends(get_service)
):
    return service.get_all()

@router.get(
    '/{cliente_id}',
    response_model = Cliente,
    summary = 'Retorna o cliente do id fornecido'
)
def get_cliente(
    cliente_id: int,
    usuario: str = Depends(get_user),
    service: ClienteService = Depends(get_service)
):
    return service.get_cliente(cliente_id)

@router.post(
    '/',
    status_code = 201,
    response_model = ClienteResponse,
    summary = 'Criar cliente'
)
def create_cliente(
    cliente: ClienteRequest, 
    usuario: str = Depends(get_adm),
    service: ClienteService = Depends(get_service)
):
    return service.create(cliente)

@router.put(
    '/{cliente_id}',
    response_model = ClienteResponse
)
def update_cliente(
    cliente_id: int,
    cliente: ClienteRequest, 
    usuario: str = Depends(get_adm),
    service: ClienteService = Depends(get_service)
):
    return service.update(cliente_id, cliente)

@router.delete(
    '/{cliente_id}',
    response_model = ClienteResponse
)
def delete(
    cliente_id: int,
    usuario: str = Depends(get_adm),
    service: ClienteService = Depends(get_service)
):
    return service.delete(cliente_id)