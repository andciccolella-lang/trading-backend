import time
import hmac
import hashlib
import requests

COINBASE_URL = "https://api.coinbase.com"


def validate_coinbase_api(data):
    timestamp = str(int(time.time()))
    message = timestamp + "GET" + "/v2/accounts"

    signature = hmac.new(
        data.api_secret.encode(),
        message.encode(),
        hashlib.sha256
    ).hexdigest()

    headers = {
        "CB-ACCESS-KEY": data.api_key,
        "CB-ACCESS-SIGN": signature,
        "CB-ACCESS-TIMESTAMP": timestamp
    }

    r = requests.get(COINBASE_URL + "/v2/accounts", headers=headers)

    if r.status_code != 200:
        return {"status": "INVALID", "error": r.text}

    return {
        "status": "VALID",
        "exchange": "COINBASE",
        "environment": "MAINNET",
        "balance": r.json()["data"]
    }

