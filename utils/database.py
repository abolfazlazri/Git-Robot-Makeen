
# import os

# from dotenv import load_dotenv
# from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker

# load_dotenv()

# DATABASE_URL = os.getenv("DATABASE_URL")

# engine = create_async_engine(
#     DATABASE_URL,
#     echo=False
# )

# SessionLocal = async_sessionmaker(
#     bind=engine,
#     autoflush=False,
#     expire_on_commit=False
# )


"تغییرات برای رفع باگ ها"



from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker
from config.settings import DATABASE_URL

engine = create_async_engine(
    DATABASE_URL,
    echo=False
)

SessionLocal = async_sessionmaker(
    bind=engine,
    autoflush=False,
    expire_on_commit=False
)
