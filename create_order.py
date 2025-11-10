import hmac
import hashlib
import time
import os
import requests
from dotenv import load_dotenv

load_dotenv()
method = "private/create-order"

# print(os.getenv("API_KEY"))
# print(os.getenv("SECRET_KEY"))
API_KEY = os.getenv("API_KEY")
SECRET_KEY = os.getenv("SECRET_KEY")

req = {
    "id": 14,
    "method": method,
    "api_key": API_KEY,
    "params": {
        "instrument_name": "CRO_USD",
        "side": "BUY",
        "type": "LIMIT",
        "price": "0.1351",
        "quantity": "10",
        "client_oid": "c5f682ed-7108-4f1c-b755-972fcdca0f02",
        "time_in_force": "FILL_OR_KILL"
    },
    "nonce": int(time.time() * 1000)
}

param_str = ""

MAX_LEVEL = 3


def params_to_str(obj, level):
    if level >= MAX_LEVEL:
        return str(obj)

    return_str = ""
    print(sorted(obj))
    for key in sorted(obj):
        print(return_str)
        print(key)
        return_str += key
        print(obj[key])
        if obj[key] is None:
            return_str += 'null'
        elif isinstance(obj[key], list):
            for subObj in obj[key]:
                return_str += params_to_str(subObj, level + 1)
        else:
            return_str += str(obj[key])
    return return_str


if "params" in req:
    param_str = params_to_str(req['params'], 0)

payload_str = req['method'] + str(req['id']) + req['api_key'] + param_str + str(req['nonce'])
print(payload_str)
req['sig'] = hmac.new(
    bytes(str(SECRET_KEY), 'utf-8'),
    msg=bytes(payload_str, 'utf-8'),
    digestmod=hashlib.sha256
).hexdigest()


api_url_base = "https://api.crypto.com/exchange/v1/"
endpoint = f"{api_url_base}{method}"

headers = {"Content-Type": "application/json"}

res = requests.post(endpoint, json=req, headers=headers)

print(res.json())
