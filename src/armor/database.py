from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

from armor.config import settings


class BaseModel(DeclarativeBase):
    pass


engine = create_engine(settings.database_url)
SessionLocal = sessionmaker(bind=engine)


def get_db():
    db_session = SessionLocal()

    try:
        yield db_session
    finally:
        db_session.close()


BaseModel.metadata.create_all(engine)
db = get_db()

