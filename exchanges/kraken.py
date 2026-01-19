import time
import base64
import hmac
import hashlib
import requests
from urllib.parse import urlencode

KRAKEN_URL = "https://api.kraken.com"


def validate_kraken_api(data):
    nonce = str(int(time.time() * 1000))
    path = "/0/private/Balance"
    postdata = urlencode({"nonce": nonce})

    message = path.encode() + hashlib.sha256((nonce + postdata).encode()).digest()
    signature = hmac.new(
        base64.b64decode(data.api_secret),
        message,
        hashlib.sha512
    )
    sig_digest = base64.b64encode(signature.digest())

    headers = {
        "API-Key": data.api_key,
        "API-Sign": sig_digest.decode()
    }

    r = requests.post(KRAKEN_URL + path, headers=headers, data={"nonce": nonce})

    if r.status_code != 200 or r.json().get("error"):
        return {"status": "INVALID", "error": r.text}

    return {
        "status": "VALID",
        "exchange": "KRAKEN",
        "environment": "MAINNET",
        "balance": r.json()["result"]
    }
