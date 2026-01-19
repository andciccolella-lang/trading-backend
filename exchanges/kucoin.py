import time
import hmac
import hashlib
import base64
import requests

KUCOIN_URL = "https://api.kucoin.com"


def validate_kucoin_api(data):
    now = str(int(time.time() * 1000))
    method = "GET"
    endpoint = "/api/v1/accounts"
    prehash = now + method + endpoint

    signature = base64.b64encode(
        hmac.new(data.api_secret.encode(), prehash.encode(), hashlib.sha256).digest()
    ).decode()

    passphrase = base64.b64encode(
        hmac.new(data.api_secret.encode(), data.passphrase.encode(), hashlib.sha256).digest()
    ).decode()

    headers = {
        "KC-API-KEY": data.api_key,
        "KC-API-SIGN": signature,
        "KC-API-TIMESTAMP": now,
        "KC-API-PASSPHRASE": passphrase,
        "KC-API-KEY-VERSION": "2"
    }

    r = requests.get(KUCOIN_URL + endpoint, headers=headers)

    if r.status_code != 200:
        return {"status": "INVALID", "error": r.text}

    return {
        "status": "VALID",
        "exchange": "KUCOIN",
        "environment": "MAINNET",
        "balance": r.json()["data"]
    }
