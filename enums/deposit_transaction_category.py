from enum import Enum


class DepositCategory(Enum):
    SALARY = "حقوق"
    GIFT = "هدیه"
    SALES = "فروش"
    REFUND = "بازگشت وجه"
    PORTION = "دنگ"
    OTHER = "سایر"
