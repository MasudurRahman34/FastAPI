from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from models.base import Base
from models import user

# DATABASE_URL = "postgresql://postgres:root@localhost:5432/fastapicrud"
DATABASE_URL = "postgresql://postgres:root@db:5432/fastapicrud"

engine = create_engine(DATABASE_URL, pool_pre_ping=True)
SessionLocal = sessionmaker(autocommit=False, autoflush=True, bind=engine)


def get_db():
    db = SessionLocal()
    try:
        yield db
    except Exception:
        db.rollback()  # Rollback on ANY unhandled error in the route
        raise
    finally:
        db.close()


def create_tables():
    print(Base.metadata.tables.keys())
    Base.metadata.create_all(bind=engine)


try:
    with engine.connect() as connection:
        print("✅ Database connected successfully!")
except Exception as e:
    print("❌ Database connection failed:", e)
