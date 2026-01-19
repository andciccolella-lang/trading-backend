import time
import hmac
import hashlib
import requests

BINANCE_MAINNET = "https://api.binance.com"
BINANCE_TESTNET = "https://testnet.binance.vision"


def validate_binance_api(data):
    base_url = BINANCE_MAINNET if data.environment == "MAINNET" else BINANCE_TESTNET

    timestamp = int(time.time() * 1000)
    query = f"timestamp={timestamp}"

    signature = hmac.new(
        data.api_secret.encode(),
        query.encode(),
        hashlib.sha256
    ).hexdigest()

    headers = {
        "X-MBX-APIKEY": data.api_key
    }

    url = f"{base_url}/api/v3/account?{query}&signature={signature}"

    r = requests.get(url, headers=headers, timeout=10)

    if r.status_code != 200:
        return {"status": "INVALID", "error": r.text}

    return {
        "status": "VALID",
        "exchange": "BINANCE",
        "environment": data.environment,
        "balance": r.json()["balances"]
    }

