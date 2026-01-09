import jwt
from fastapi import HTTPException, Depends
from fastapi.security import OAuth2PasswordBearer
from datetime import datetime, timedelta, timezone
from jwt.exceptions import ExpiredSignatureError, InvalidTokenError

from app.core.config import settings

oauth_scheme = OAuth2PasswordBearer(tokenUrl = 'login')

def create_token(payload: dict, exp_minutos: int = 30) -> str:
    try:
        payload = payload.copy()
        payload['exp'] = datetime.now(timezone.utc) + timedelta(minutes=exp_minutos)

        return jwt.encode(
            payload,
            key = settings.JWT_KEY,
            algorithm = settings.ALGORITHM,

        )

    except Exception as e:
        raise HTTPException(status_code=500, detail='Erro ao gerar token')

def decode_token(token: str) -> dict:
    try:
        return jwt.decode(
            token,
            key = settings.JWT_KEY,
            algorithms = settings.ALGORITHM
        )
    
    except InvalidTokenError:
        raise HTTPException(status_code=401, detail='Token inválido.')
    
    except ExpiredSignatureError:
        raise HTTPException(status_code=401, detail='Token expirado.')

def get_user(token: str | None = Depends(oauth_scheme)) -> str:
    if not token:
        raise HTTPException(
            status_code=401,
            detail = 'Token não informado.'
        )

    payload = decode_token(token)

    if payload.get('role') not in {'user', 'admin'}:
        raise HTTPException(
            status_code=400,
            detail='Usuário sem autorização'
        )

    return payload.get('user')

def get_adm(token: str | None = Depends(oauth_scheme)) -> str:
    if not token:
        raise HTTPException(
            status_code=401,
            detail = 'Token não informado.'
        )

    payload = decode_token(token)

    if payload.get('role') != 'admin':
        raise HTTPException(
            status_code=403,
            detail='Acesso restrito à administradores'
        )
    
    return payload.get('user')