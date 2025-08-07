from fastapi import FastAPI
from fastapi import APIRouter, Request
from databases.schemas import MessageSchema
from databases.databases import collection

router = APIRouter()

def convert_id(message):
    message["_id"] = str(message["_id"])  # Convert ObjectId to string
    return message

@router.get("/messages")
async def get_messages():
    messages = list(collection.find())
    messages = [convert_id(message) for message in messages]
    return messages