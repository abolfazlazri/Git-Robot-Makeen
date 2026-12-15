from services.account_service import AccountService
from services.split_service import SplitService


class TransactionCoordinator:


    # TODO: Retrieve the session from the database
    def __init__(self, session):
        self.account_service = AccountService(session)
        self.split_service = SplitService(session)


    def creat_transaction(
            self,
            user: "User",
            amount: float,
            category: str,
            is_shared: bool,
            participant: list["User"] = None,
            ):

        transaction = self.account_service.withdraw(
            user.id,
            amount,
            category,
            is_shared
        )

        if is_shared:
            self.split_service.create_split(transaction)

            self.split_service.calculate_shared(user, transaction, participant)

        return transaction


    def split_exist_transaction(
            self,
            user: "User",
            transaction: "Transaction",
            participant: list["User"]
            ):

        self.split_service.create_split(transaction)
        self.split_service.calculate_shared(user, transaction, participant)