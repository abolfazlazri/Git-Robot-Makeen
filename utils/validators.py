import re
from datetime import datetime


class Validators:

    @staticmethod
    def convert_persian_digits(value):

        persian_digits = "۰۱۲۳۴۵۶۷۸۹"
        arabic_digits = "٠١٢٣٤٥٦٧٨٩"

        value = str(value)

        for index in range(10):
            value = value.replace(persian_digits[index], str(index))
            value = value.replace(arabic_digits[index], str(index))

        
        return value.replace("٬", ",").replace("،", ",")

    @staticmethod
    def parse_amount(value, max_amount=1_000_000_000):

        value = Validators.convert_persian_digits(value).strip()

        if not re.fullmatch(r"\d{1,3}(,\d{3})+|\d+", value):
            return None

        amount = int(value.replace(",", ""))

        if amount <= 0 or amount > max_amount:
            return None

        return amount

    @staticmethod
    def parse_date(value):

        value = Validators.convert_persian_digits(value).strip().replace("/", "-")

        try:
            return datetime.strptime(value, "%Y-%m-%d").date()
        except ValueError:
            return None

    @staticmethod
    def validate_username(value):

        return isinstance(value, str) and bool(re.fullmatch(r"[A-Za-z0-9_]{3,30}", value))

    @staticmethod
    def validate_password(value):

        return isinstance(value, str) and len(value) >= 8

    @staticmethod
    def validate_email(value):

        return (isinstance(value, str) and len(value) <= 254
                and bool(re.fullmatch(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}", value)))

    @staticmethod
    def validate_text(value, max_length=250):
        """بررسی معتبر بودن متن و توضیحات."""

        return isinstance(value, str) and 0 < len(value.strip()) <= max_length
