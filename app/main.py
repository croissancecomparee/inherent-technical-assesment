from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.core.database import create_db_and_tables

from app.routers import eligibility_session, site_router

app = FastAPI(title="Inherent's Technical Assesment App")

# Configuration CORS
origins = [
    "http://localhost:4200",
    "http://127.0.0.1:4200",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.on_event("startup")
def on_startup():
    create_db_and_tables()

# Routes
app.include_router(eligibility_session.router)
app.include_router(site_router.router)

@app.get("/")
def root():
    return {"message": "Hello World"}