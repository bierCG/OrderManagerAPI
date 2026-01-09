from fastapi import Request
from fastapi.responses import JSONResponse
from app.exceptions.business import BusinessException
from app.exceptions.repositories import RepositoryException

async def business_exception_handler(
    request: Request,
    exc: BusinessException
):
    return JSONResponse(
        status_code=exc.status_code,
        content={'detail': exc.detail}
    )

async def repository_exception_handler(
    request: Request,
    exc: RepositoryException
):
    return JSONResponse(
        status_code=exc.status_code,
        content={'detail': exc.detail}
    )