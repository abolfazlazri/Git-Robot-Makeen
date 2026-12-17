from models.user import User
def is_balance_sufficient(user: User, amount: float) -> None:
    if user.balance < amount:
        raise ValueError('Insufficient balance')


def is_balance_sufficient_decorator(func):
    async def wrapper(self, amount: float, *args, **kwargs):
        is_balance_sufficient(self.user, amount)
        return await func(self, amount, *args, **kwargs)

    return wrapper
