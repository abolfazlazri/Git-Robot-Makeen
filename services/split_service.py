from datetime import datetime
from models.sharedـtransaction import SharedTransaction
from models.sharedـtransaction_item import SharedTransactionItem
from repositories.shared_transaction_repository import SharedTransactionRepository
from repositories.shared_transaction_item_repository import ExpenseShareRepository


class SplitService:

    def __init__(self, session):
        self.shared_transaction_repository = SharedTransactionRepository(session)
        self.shared_transaction_item_repository = ExpenseShareRepository(session)

    async def create_split(
            self,
            transaction: "Transaction",
            ):

        shared_transaction = SharedTransaction(
            transaction_id = transaction.id,
            created_at = datetime.now(),
        )

        await self.shared_transaction_repository.add(shared_transaction)
        return shared_transaction


    async def calculate_shared(
            self,
            user: "User",
            transaction: "Transaction",
            participant: list["User"],
            ):

        shared_amount = transaction.amount / (len(participant) + 1)

        all_participants = [user, *participant]

        # TODO: enum
        for participant_user in all_participants:

            if participant_user.id == user.id:
                status = "paid"
            else:
                status = "pending"

            shared_item = SharedTransactionItem(
                transaction_id = transaction.id,
                user_id = user.id,
                amount = shared_amount,
                status = status
            )
            await self.shared_transaction_item_repository.add(shared_item)

    async def settle_debt(
            self,
            user: "User",
            target: "User",
            transaction: "SharedTransactionItem"
            ):

        # TODO: repository
        await self.account_sevice.withdraw(
            user,
            transaction.amount,
            transaction.category,
            is_shared = True
        )
        # TODO: enum
        await self.account_sevice.deposit(
            target,
            transaction.amount,
            category = "cart to cart",
            is_shared = True
        )

        # TODO: enum
        transaction.status = "paid"