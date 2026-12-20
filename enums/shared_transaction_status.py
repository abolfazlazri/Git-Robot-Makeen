from enum import Enum


class SharedTransactionStatus(Enum):
    PENDING = "در انتظار پرداخت"
    PAID = "پرداخت شده"
    REJECTED = "رد شده"
