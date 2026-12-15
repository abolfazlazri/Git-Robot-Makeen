from datetime import datetime
from models.sharedـtransaction import SharedTransaction
from models.sharedـtransaction_item import SharedTransactionItem
from repositories.shared_transaction_repository import SharedTransactionRepository
from repositories.shared_transaction_item_repository import ExpenseShareRepository


class SplitService:


    # TODO: Retrieve the session from the database
    def __init__(self, session):
        self.shared_transaction_repository = SharedTransactionRepository(session)
        self.shared_transaction_item_repository = ExpenseShareRepository(session)

    def create_split(
            self,
            transaction: "Transaction",
            ):

        shared_transaction = SharedTransaction(
            transaction_id = transaction.id,
            created_at = datetime.now(),
        )

        self.shared_transaction_repository.add(shared_transaction)
        return shared_transaction


    def calculate_shared(
            self,
            user: "User",
            transaction: "Transaction",
            participant: list["User"],
            ):

        shared_amount = transaction.amount / (len(participant) + 1)

        # TODO: enum
        shared_item = SharedTransactionItem(
            transaction_id = transaction.id,
            user_id = user.id,
            amount = shared_amount,
            status = "paid"
        )
        self.shared_transaction_item_repository.add(shared_item)

        # TODO: enum
        for user in participant:
            shared_item = SharedTransactionItem(
                transaction_id = transaction.id,
                user_id = user.id,
                amount = shared_amount,
                status = "pending"
            )
            self.shared_transaction_item_repository.add(shared_item)

    def settle_debt(
            self,
            user: "User",
            target: "User",
            transaction: "SharedTransactionItem"
            ):

        # TODO: repository
        self.account_sevice.withdraw(user, transaction.amount, is_shared = True)
        # TODO: enum
        self.account_sevice.deposit(target, transaction.amount, category = "cart to cart")

        # TODO: enum
        transaction.status = "paid"