from services.account_service import AccountService
from services.split_service import SplitService


class TransactionCoordinator:

    def creat_transaction(
            self: "User",
            amount: float,
            category: str,
            is_shared: bool,
            participant: list["User"] = None
            ):

        transaction = AccountService.withdraw(
            self,
            amount,
            category,
            is_shared
        )

        if is_shared:
            SplitService.creat_split(transaction)

            SplitService.calculate_shared(self, transaction, participant)

        return transaction


    def split_exist_transaction(
            self: "User",
            transaction: Transaction,
            participant: list["User"]
            ):

        SplitService.creat_split(transaction)
        SplitService.calculate_shared(self, transaction, participant)