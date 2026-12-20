import hashlib
import hmac
import os


class Passwords:
    """هش کردن رمز عبور؛ رمز به صورت متن ساده ذخیره نمی‌شود."""

    @staticmethod
    def _derive(password: str, salt: bytes) -> str:
        return hashlib.pbkdf2_hmac("sha256", password.encode(), salt, 100_000).hex()

    @staticmethod
    def hash(password: str) -> str:
        salt = os.urandom(16)
        return f"{salt.hex()}${Passwords._derive(password, salt)}"

    @staticmethod
    def verify(password: str, stored: str) -> bool:
        salt, key = stored.split("$")
        return hmac.compare_digest(Passwords._derive(password, bytes.fromhex(salt)), key)
