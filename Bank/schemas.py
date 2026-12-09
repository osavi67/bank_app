from pydantic import BaseModel

class CreateWalletRequest(BaseModel):
    name: str
    initial_balance: int = 0