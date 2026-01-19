from pydantic import BaseModel
from typing import Optional


class ApiRequest(BaseModel):
    user_id: str
    exchange: str
    api_key: str
    api_secret: str
    passphrase: Optional[str] = None
    environment: str  # MAINNET o TESTNET
