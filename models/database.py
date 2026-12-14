from sqlalchemy import create_engine

engine = create_engine(
    "postgresql+psycopg2://postgres:12345@localhost:5432/postgres"
)
