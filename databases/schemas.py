from pydantic import BaseModel, Field
from datetime import datetime

class MessageSchema(BaseModel):
    wa_id: str 
    meta_msg_id: str
    text: str
    status: str #sent, delivered, read
    timestamp : datetime = datetime.now()
