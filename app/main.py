from fastapi import FastAPI

from app.database import Base, engine

from app.models import user,record
from app.routes import user_routes, record_routes, dashboard_routes


# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(user_routes.router)
app.include_router(record_routes.router)
app.include_router(dashboard_routes.router)

@app.get("/")
def root():
    return {"message": "Backend is running"}