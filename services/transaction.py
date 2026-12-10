from datetime import datetime

class Transaction:

    def show_balance(self: "User") -> float:
        return self.balance

    def show_transactions(self: "User"):
        # TODO: repository
        return get_transactions(self)

    def deposit(self: "User", amount: float, category: str) -> float:
        # TODO: decoratore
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