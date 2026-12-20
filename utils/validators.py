import re
from datetime import datetime
<<<<<<< HEAD
=======
from decimal import Decimal, InvalidOperation
>>>>>>> 8f4ca255406076f96952988203f6bb1344f2451f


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

<<<<<<< HEAD
        # جداکننده‌ی فارسی هزارگان
        return value.replace("٬", ",").replace("،", ",")
=======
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
>>>>>>> 8f4ca255406076f96952988203f6bb1344f2451f

    @staticmethod
    def parse_amount(value, max_amount=1_000_000_000):
        """عدد صحیح مثبت (با جداکننده‌ی هزارگان) را برمی‌گرداند؛ اگر نامعتبر باشد None."""

        value = Validators.convert_persian_digits(value).strip()

        if not re.fullmatch(r"\d{1,3}(,\d{3})+|\d+", value):
            return None

        amount = int(value.replace(",", ""))

        if amount <= 0 or amount > max_amount:
            return None

        return amount

    @staticmethod
    def parse_date(value):
        """تاریخ میلادی مثل 2026-12-19 یا 2026/12/19؛ اگر نامعتبر باشد None."""

        value = Validators.convert_persian_digits(value).strip().replace("/", "-")

        try:
            return datetime.strptime(value, "%Y-%m-%d").date()
        except ValueError:
            return None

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
        """نام کاربری باید ۳ تا ۳۰ کاراکتر (حروف انگلیسی، عدد یا _) باشد."""

        return isinstance(value, str) and bool(re.fullmatch(r"[A-Za-z0-9_]{3,30}", value))

    @staticmethod
    def validate_password(value):
        """رمز عبور باید حداقل ۸ کاراکتر باشد."""

        return isinstance(value, str) and len(value) >= 8

    @staticmethod
    def validate_text(value, max_length=250):
        """بررسی معتبر بودن متن و توضیحات."""

        return isinstance(value, str) and 0 < len(value.strip()) <= max_length
