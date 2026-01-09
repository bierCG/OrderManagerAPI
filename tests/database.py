from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.engine import URL

from tests.settings import settings

TEST_DATABASE_URL = URL.create(
    drivername = settings.DRIVER_NAME,
    username = settings.USER_NAME,
    password = settings.PASSWORD,
    host = settings.HOST,
    port = settings.PORT,
    database = settings.DATABASE
)

engine_test = create_engine(
    TEST_DATABASE_URL,
    echo = False,
    future = True,
)

SessionTest = sessionmaker(
    bind = engine_test,
    autoflush = False,
    autocommit = False,
)