import hmac
import hashlib
import time
import os
import requests
from dotenv import load_dotenv

load_dotenv()

# print(os.getenv("API_KEY"))
# print(os.getenv("SECRET_KEY"))
API_KEY = os.getenv("API_KEY")
SECRET_KEY = os.getenv("SECRET_KEY")

req = {
    "id": 14,
    "method": "private/user-balance",
    "api_key": API_KEY,
    "params": {},
    "nonce": int(time.time() * 1000)
}

# First ensure the params are alphabetically sorted by key
param_str = ""

MAX_LEVEL = 3


def params_to_str(obj, level):
    if level >= MAX_LEVEL:
        return str(obj)

    return_str = ""
    for key in sorted(obj):
        return_str += key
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


api_url = "https://api.crypto.com/exchange/v1/private/user-balance"

headers = {"Content-Type": "application/json"}

res = requests.post(api_url, json=req, headers=headers)

print(res.json())
