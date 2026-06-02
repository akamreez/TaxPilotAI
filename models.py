from pydantic import BaseModel

class Order(BaseModel):
    state: str
    amount: int