import re


class Validators:
    """کلاس اعتبارسنجی ورودی‌ها و تبدیل اعداد."""

    _USERNAME_PATTERN = re.compile(r"^[A-Za-z0-9_]{3,30}$")
    _PERSIAN_DIGITS = str.maketrans("۰۱۲۳۴۵۶۷۸۹٠١٢٣٤٥٦٧٨٩", "01234567890123456789")

    @classmethod
    def validate_username(cls, username: str) -> bool:
        if not isinstance(username, str):
            return False
        return bool(cls._USERNAME_PATTERN.fullmatch(username.strip()))

    @staticmethod
    def validate_password(password: str) -> bool:
        if not isinstance(password, str):
            return False
        return len(password) >= 8

    @classmethod
    def convert_persian_digits(cls, text: str) -> str:
        if text is None:
            return ""
        return str(text).translate(cls._PERSIAN_DIGITS)

    @classmethod
    def validate_amount(cls, value) -> bool:
        if isinstance(value, bool) or value is None:
            return False
        cleaned = cls.convert_persian_digits(str(value).strip()).replace(",", "")
        if not cleaned.isdigit():
            return False
        return int(cleaned) > 0
