from sqlalchemy import create_engine
from sqlalchemy.engine import make_url
from sqlalchemy.orm import sessionmaker

from app.core.config import settings

database_url = make_url(settings.DATABASE_URL)
if database_url.get_backend_name() == "postgresql" and settings.DATABASE_HOST:
    database_url = database_url.set(host=settings.DATABASE_HOST)

engine = create_engine(database_url)
SessionLocal = sessionmaker(bind=engine)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
