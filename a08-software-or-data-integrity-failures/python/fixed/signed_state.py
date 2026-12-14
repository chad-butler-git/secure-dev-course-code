# OWASP Top 10:2025 A08 Software or Data Integrity Failures
# fixed version, companion language.
# Python. Sign data you send to the client, and verify before you trust it

import hmac, hashlib, json, base64

def sign(data: dict, key: bytes) -> str:
    body = base64.urlsafe_b64encode(json.dumps(data).encode())
    mac = hmac.new(key, body, hashlib.sha256).hexdigest()
    return f"{body.decode()}.{mac}"

def verify(token: str, key: bytes) -> dict:
    body, mac = token.rsplit(".", 1)
    good = hmac.new(key, body.encode(), hashlib.sha256).hexdigest()
    if not hmac.compare_digest(mac, good):
        raise ValueError("tampered")
    return json.loads(base64.urlsafe_b64decode(body))
