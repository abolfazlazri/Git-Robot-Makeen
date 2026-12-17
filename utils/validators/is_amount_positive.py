async def is_amount_positive(amount: int):
    if amount <= 0:
        raise ValueError('Amount must be positive')


async def check_amount_is_positive_decorator(func):
    async def wrapper(self, amount: float, *args, **kwargs):
        is_amount_positive(amount)
        return func(self, amount, *args, **kwargs)

    return wrapper