from fastapi import FastAPI
from fastapi import APIRouter, Request
from databases.schemas import MessageSchema
from databases.databases import collection
from .messages import router as message_router

app = FastAPI()

app.include_router(message_router, prefix="/api")