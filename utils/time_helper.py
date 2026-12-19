from datetime import datetime
from zoneinfo import ZoneInfo


class TimeHelper:
    """زمان فعلی به وقت ایران؛ همه‌ی ثبت‌ها و گزارش‌ها از همین‌جا می‌خوانند."""

    TIMEZONE = ZoneInfo("Asia/Tehran")

    @classmethod
    def now(cls) -> datetime:
        # ستون‌های دیتابیس بدون timezone هستند، پس tzinfo حذف می‌شود.
        return datetime.now(cls.TIMEZONE).replace(tzinfo=None)
