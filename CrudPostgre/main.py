from fastapi import FastAPI
from core.database import create_tables
from contextlib import asynccontextmanager
from fastapi.middleware.cors import CORSMiddleware
from api.v1.api import router as api_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    print("Starting Up application")
    # create_tables()
    print("Database table created successfully")
    yield
    print("Shutting Down Application")


app = FastAPI(
    title="simple api for crud",
    version="1.0",
    docs_url="/docs",
    redoc_url="/redoc",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(api_router, prefix=("/api/v1"))


@app.get("/")
async def home():
    return {"message": "Hello My First FastAPI Using Python!"}


@app.get("/create_table")
async def create_table():
    create_tables()
    return {"message": "table created"}
