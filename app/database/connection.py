from app.core.config import settings

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.engine import URL

def Session():
    DATABASE_URL = URL.create(
        settings.DRIVER_NAME,
        settings.USER_NAME,
        settings.PASSWORD,
        settings.HOST,
        settings.PORT,
        settings.DATABASE
    )
    engine = create_engine(DATABASE_URL, future = True)
    session = sessionmaker(bind = engine)
    return session()

def get_db():
    db = Session()
    try:
        yield db
    finally:
        db.close()