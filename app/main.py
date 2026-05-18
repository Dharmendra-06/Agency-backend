from fastapi import FastAPI
from .routes import auth
from .database import Base, engine

Base.metadata.create_all(bind=engine)

app = FastAPI(title="CRM AutoPilot")
app.include_router(auth.router)

@app.get("/")
async def root():
    return {"message": "Hello World"}