
import re
from datetime import datetime
from decimal import Decimal, InvalidOperation


class Validators:

    @staticmethod
    def convert_persian_digits(value):
        """تبدیل اعداد فارسی و عربی به اعداد انگلیسی."""

        persian_digits = "۰۱۲۳۴۵۶۷۸۹"
        arabic_digits = "٠١٢٣٤٥٦٧٨٩"

        value = str(value)

        for index in range(10):
            value = value.replace(persian_digits[index], str(index))
            value = value.replace(arabic_digits[index], str(index))

        # جداکننده‌های فارسی هزارگان و اعشار
        value = value.replace("٬", ",").replace("،", ",").replace("٫", ".")

        return value

    @staticmethod
    def validate_amount(value):
        """بررسی معتبر بودن مبلغ تراکنش."""

        if not isinstance(value, (str, int, float, Decimal)):
            return False

        value = Validators.convert_persian_digits(value).strip()

        # پشتیبانی از جداکننده هزارگان
        if not re.fullmatch(r"\d{1,3}(?:,\d{3})*(?:\.\d+)?|\d+(?:\.\d+)?", value):
            return False

        value = value.replace(",", "")

        try:
            amount = Decimal(value)
            return amount.is_finite() and amount > 0
        except InvalidOperation:
            return False

    @staticmethod
    def parse_amount(value, max_amount=1_000_000_000):
        """عدد صحیح مثبت را برمی‌گرداند؛ اگر نامعتبر باشد None."""

        value = Validators.convert_persian_digits(value).strip()
        if not Validators.validate_amount(value):
            return None
        value = value.replace(",", "")
        if not value.isdecimal() or int(value) > max_amount:
            return None
        return int(value)

    @staticmethod
    def parse_date(value):
        """تاریخ میلادی مثل 2026-12-19 یا 2026/12/19؛ اگر نامعتبر باشد None."""

        value = Validators.convert_persian_digits(value).strip().replace("/", "-")

        try:
            return datetime.strptime(value, "%Y-%m-%d").date()
        except ValueError:
            return None

    @staticmethod
    def validate_username(value):
        """نام کاربری باید ۳ تا ۳۰ کاراکتر باشد."""

        if not isinstance(value, str):
            return False

        return bool(re.fullmatch(r"[A-Za-z0-9_]{3,30}", value))

    @staticmethod
    def validate_password(value):
        """رمز عبور باید حداقل ۸ کاراکتر باشد."""

        return isinstance(value, str) and len(value) >= 8

    @staticmethod
    def validate_text(value, max_length=250):
        """بررسی معتبر بودن متن و توضیحات."""

        if not isinstance(value, str):
            return False

        value = value.strip()

        return 0 < len(value) <= max_length
