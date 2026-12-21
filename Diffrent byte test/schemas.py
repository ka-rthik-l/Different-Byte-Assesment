from pydantic import BaseModel

class ItemsCreate(BaseModel):
    title: str
    price: str
    quantity: str