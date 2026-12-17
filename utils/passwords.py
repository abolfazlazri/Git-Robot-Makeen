import base64
import hashlib
import hmac
import os

PREFIX = "scrypt$"


def _derive(password: str, salt: bytes) -> bytes:
    return hashlib.scrypt(password.encode(), salt=salt, n=2**14, r=8, p=1, dklen=32)


def hash_password(password: str) -> str:
    salt = os.urandom(16)
    encode = lambda data: base64.b64encode(data).decode()
    return f"{PREFIX}{encode(salt)}${encode(_derive(password, salt))}"


def verify_password(password: str, stored: str) -> bool:
    if not stored.startswith(PREFIX):
        # رمزهای قدیمی که به صورت متن ساده ذخیره شده‌اند
        return hmac.compare_digest(password.encode(), stored.encode())
    _, salt, key = stored.split("$")
    return hmac.compare_digest(
        _derive(password, base64.b64decode(salt)), base64.b64decode(key))
