from fastapi import APIRouter, Depends

from app.database.connection import get_db
from app.core.security import get_user, get_adm

from app.services.produto_service import ProdutoService

from app.schemas.produto import ProdutoCreate
from app.schemas.produto import ProdutoResponse, DeleteResponse

router = APIRouter(
    prefix = '/produtos',
    tags = ['Produtos']
)

def get_service(session = Depends(get_db)):
    return ProdutoService(session)

@router.get(
    '/',
    response_model = list[ProdutoResponse],
    summary = 'Listar todos os produtos'
)
def get_produtos(
    usuario: str = Depends(get_user),
    service: ProdutoService = Depends(get_service)
):
    return service.get_all()

@router.get(
    '/{produto_id}',
    response_model = ProdutoResponse,
    summary = 'Retorna o produto do id fornecido'
)
def get_produto(
    produto_id: int,
    usuario: str = Depends(get_user),
    service: ProdutoService = Depends(get_service)
):
    return service.get_produto(produto_id)

@router.post(
    '/',
    status_code = 201,
    response_model = ProdutoResponse,
    summary = 'Registra e retorna os dados do produto'
)
def create_produto(
    produto: ProdutoCreate,
    usuario: str = Depends(get_adm),
    service: ProdutoService = Depends(get_service)
):
    return service.create(produto)

@router.put(
    '/{produto_id}',
    response_model = ProdutoResponse,
    summary = 'Atualiza e retorna os dados do produto'
)
def update_produto(
    produto_id: int,
    produto: ProdutoCreate,
    usuario: str = Depends(get_adm),
    service: ProdutoService = Depends(get_service)
):
    return service.update(produto_id, produto)

@router.delete(
    '/{produto_id}',
    response_model = DeleteResponse,
    summary = 'Deleta produto e retorna nome e id'
)
def delete(
    produto_id: int,
    usuario: str = Depends(get_adm),
    service: ProdutoService = Depends(get_service)
):
    return service.delete(produto_id)
