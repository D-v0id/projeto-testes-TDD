# app/main.py
from fastapi import FastAPI
from app.api.endpoints import users
from app.database.mongodb import connect_to_mongo, close_mongo_connection

app = FastAPI(title="FastAPI MongoDB TDD", version="1.0.0")

app.include_router(users.router, prefix="/api/v1")

@app.on_event("startup")
async def startup_event():
    await connect_to_mongo()

@app.on_event("shutdown")
async def shutdown_event():
    await close_mongo_connection()

@app.get("/")
async def root():
    return {"message": "Welcome to FastAPI MongoDB TDD API"}