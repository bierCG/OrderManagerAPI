from fastapi.responses import JSONResponse
from fastapi import Request

from sqlalchemy.exc import IntegrityError, OperationalError, SQLAlchemyError
from fastapi.exceptions import RequestValidationError

async def validation_exception_handler(request: Request, exc: RequestValidationError):
    erros_formatados = []

    for erro in exc.errors():
        campo = " -> ".join(str(i) for i in erro["loc"] if i != "body")
        erros_formatados.append({
            "campo": campo,
            "mensagem": erro["msg"],
            "tipo": erro["type"]
        })

    return JSONResponse(
        status_code=422,
        content={
            "message": "Erro de validação nos dados enviados."
        }
    )

async def integrity_error_handler(request: Request, exc: IntegrityError):
    orig = exc.orig
    message = str(orig).lower()

    sqlstate = getattr(orig, "sqlstate", None)
    diag = getattr(orig, "diag", None)
    constraint = getattr(diag, "constraint_name", None) if diag else None

    if sqlstate == "23505" or "restrição de unicidade" in message:
        if constraint and "email" in constraint:
            msg = "E-mail já cadastrado"
        elif constraint and "documento" in constraint:
            msg = "Documento já cadastrado"
        else:
            msg = "Registro duplicado"

        return JSONResponse(
            status_code=409,
            content={"detail": msg}
        )

    if sqlstate == "23503" or "foreign key" in message or "violates foreign key" in message:
        return JSONResponse(
            status_code=400,
            content={"detail": "Registro relacionado não existe"}
        )

    if sqlstate == "23502" or "not null" in message or "valor nulo" in message:
        return JSONResponse(
            status_code=400,
            content={"detail": "Campo obrigatório não informado"}
        )

    return JSONResponse(
        status_code=400,
        content={"detail": "Erro de integridade no banco de dados"}
    )

async def operational_error_handler(request: Request, exc: OperationalError):
    return JSONResponse(
        status_code=503,
        content={"detail": "Banco de dados indisponível"}
    )

async def sqlalchemy_error_handler(request: Request, exc: SQLAlchemyError):
    return JSONResponse(
        status_code=500,
        content={"detail": f"Erro interno no banco de dados: {exc}"}
    )