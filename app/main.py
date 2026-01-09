from fastapi import FastAPI

from app.routes.clientes import router as cliente_router
from app.routes.produtos import router as produto_router
from app.routes.pedidos import router as pedido_router

from app.exceptions.business import BusinessException
from app.exceptions.repositories import RepositoryException

from app.handlers.exception_handlers import business_exception_handler
from app.handlers.exception_handlers import repository_exception_handler

app = FastAPI(title = 'Order Manager API')

app.include_router(cliente_router)
app.include_router(produto_router)
app.include_router(pedido_router)

app.add_exception_handler(BusinessException, business_exception_handler)
app.add_exception_handler(RepositoryException, repository_exception_handler)