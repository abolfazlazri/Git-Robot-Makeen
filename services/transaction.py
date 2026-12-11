from datetime import datetime

class AccountService:

    def show_balance(self: "User") -> float:
        return self.balance

    def show_transactions(self: "User"):
        # TODO: repository
        return get_transactions(self)

    def deposit(self: "User", amount: float, category: str) -> float:
        # TODO: decorator
        self.balance += amount
        transaction = Transaction(
            user = self,
            amount = amount,
            category = category,
            transaction_type = "deposit",
            created_at = datetime.now()
        )
        # TODO: repository
        saved_transaction(transaction)
        return self.balance

    def withdraw(self: "User", amount: float, category: str, is_shared: bool) -> float:
        # TODO: decorator
        self.balance -= amount

        if is_shared:
            creatـsplit(self, amount, category)


        transaction = Transaction(
            user = self,
            amount = amount,
            category = category,
            transaction_type =  "withdraw",
            created_at = datetime.now(),
            is_shared = is_shared
        )
        # TODO: repository
        saved_transaction(transaction)
        return self.balance