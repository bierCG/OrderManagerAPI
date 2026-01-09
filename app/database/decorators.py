from sqlalchemy.exc import SQLAlchemyError, IntegrityError, OperationalError

from app.exceptions.repositories import RepositoryException

def db_safe(func):
    def wrapper(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        
        except IntegrityError as e:
            # Erros de duplicidade (Unique) ou chaves estrangeiras
            raise RepositoryException(e.orig, 'Violação de integridade')
            
        except SQLAlchemyError as e:
            raise RepositoryException(e.orig, 'Erro de banco de dados') from e

        except OperationalError:
            # Erros de conexão, timeout, banco fora do ar
            raise RepositoryException(e.orig, 'Banco de dados temporariamente indisponível')
        
        except Exception as e:
            raise RepositoryException(e, f'Erro inesperado no banco {e}') from e
        
    return wrapper 