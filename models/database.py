from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base

engine = create_engine(
    "postgresql+psycopg2://postgres:12345@localhost:5432/postgres"
)

base = declarative_base()