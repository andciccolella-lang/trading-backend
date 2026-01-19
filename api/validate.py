from fastapi import APIRouter, HTTPException
from models.schemas import ApiRequest

from exchanges.bybit import validate_bybit_api
from exchanges.binance import validate_binance_api
from exchanges.kraken import validate_kraken_api
from exchanges.kucoin import validate_kucoin_api
from exchanges.coinbase import validate_coinbase_api

router = APIRouter()


@router.post("/validate")
def validate_api(data: ApiRequest):
    ex = data.exchange.lower()

    if ex == "bybit":
        return validate_bybit_api(data)
    if ex == "binance":
        return validate_binance_api(data)
    if ex == "kraken":
        return validate_kraken_api(data)
    if ex == "kucoin":
        return validate_kucoin_api(data)
    if ex == "coinbase":
        return validate_coinbase_api(data)

    raise HTTPException(status_code=400, detail="Exchange non supportato")
