import time
import hmac
import hashlib
import requests

BYBIT_MAINNET = "https://api.bybit.com"
BYBIT_TESTNET = "https://api-testnet.bybit.com"


def validate_bybit_api(data):
    base_url = BYBIT_MAINNET if data.environment == "MAINNET" else BYBIT_TESTNET

    timestamp = str(int(time.time() * 1000))
    recv_window = "5000"

    query_string = f"timestamp={timestamp}&recvWindow={recv_window}"

    signature = hmac.new(
        data.api_secret.encode("utf-8"),
        query_string.encode("utf-8"),
        hashlib.sha256
    ).hexdigest()

    headers = {
        "X-BAPI-API-KEY": data.api_key,
        "X-BAPI-SIGN": signature,
        "X-BAPI-TIMESTAMP": timestamp,
        "X-BAPI-RECV-WINDOW": recv_window,
        "Content-Type": "application/json"
    }

    url = f"{base_url}/v5/account/wallet-balance"

    response = requests.get(url, headers=headers, timeout=10)

    if response.status_code != 200:
        return {
            "status": "INVALID",
            "error": response.text
        }

    data_json = response.json()

    if data_json.get("retCode") != 0:
        return {
            "status": "INVALID",
            "error": data_json
        }

    return {
        "status": "VALID",
        "exchange": "BYBIT",
        "environment": data.environment,
        "balance": data_json["result"]
    }
