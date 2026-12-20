from datetime import datetime, timedelta
from zoneinfo import ZoneInfo


class DateUtils:
    """زمان به وقت ایران؛ ثبت تراکنش‌ها و گزارش‌ها از همین‌جا می‌خوانند."""

    TIMEZONE = ZoneInfo("Asia/Tehran")

    @classmethod
    def now(cls) -> datetime:
        # ستون‌های دیتابیس بدون timezone هستند، پس tzinfo حذف می‌شود.
        return datetime.now(cls.TIMEZONE).replace(tzinfo=None)

    @classmethod
    def start_of_today(cls) -> datetime:
        return cls.now().replace(hour=0, minute=0, second=0, microsecond=0)

    @classmethod
    def start_of_week(cls) -> datetime:
        return cls.start_of_today() - timedelta(days=cls.now().weekday())

    @classmethod
    def start_of_month(cls) -> datetime:
        return cls.start_of_today().replace(day=1)
