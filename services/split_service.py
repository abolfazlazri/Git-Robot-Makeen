from datetime import datetime
from models.sharedـtransaction import SharedTransaction
from models.sharedـtransaction_item import SharedTransactionItem
from repositories.shared_transaction_repository import SharedTransactionRepository
from repositories.shared_transaction_item_repository import ExpenseShareRepository
<<<<<<< HEAD
=======
from repositories.user_repository import UserRepository
from enums.shared_transaction_status import SharedTransactionStatus
from enums.deposit_transaction_category import DepositCategory
from services.account_service import AccountService
>>>>>>> services


class SplitService:

<<<<<<< HEAD

    # TODO: Retrieve the session from the database
    def __init__(self, session):
        self.shared_transaction_repository = SharedTransactionRepository(session)
        self.shared_transaction_item_repository = ExpenseShareRepository(session)

    def creat_split(
=======
    def __init__(self, session):
        self.shared_transaction_repository = SharedTransactionRepository(session)
        self.shared_transaction_item_repository = ExpenseShareRepository(session)
        self.user_repository = UserRepository(session)
        self.account_service = AccountService(session)

    async def create_split(
>>>>>>> services
            self,
            transaction: "Transaction",
            ):

        shared_transaction = SharedTransaction(
            transaction_id = transaction.id,
            created_at = datetime.now(),
        )

<<<<<<< HEAD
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
=======
        await self.shared_transaction_repository.add(shared_transaction)
        return shared_transaction


    async def calculate_shared(
            self,
            user: "User",
            transaction: "SharedTransaction",
            participant_shares: dict[str, float],
            ):

        for username, amount in participant_shares.items():

            get_user = await self.user_repository.get_by_username(username)

            if get_user is None:
                raise ValueError(f"user {username} not found")


            if get_user.id == user.id:
                status = SharedTransactionStatus.PAID.value
            else:
                status = SharedTransactionStatus.PENDING.value

            shared_item = SharedTransactionItem(
                transaction_id = transaction.transaction_id,
                user_id = get_user.id,
                amount = amount,
                status = status
            )
            await self.shared_transaction_item_repository.add(shared_item)

    # TODO: target invalid
    async def settle_debt(
            self,
            user: "User",
            target: "User",
            shared_transaction_item: "SharedTransactionItem"
            ):

        if shared_transaction_item.status == SharedTransactionStatus.PAID.value:
            raise ValueError("This debt has already been paid")


        await self.account_service.withdraw(
            user,
            shared_transaction_item.amount,
            shared_transaction_item.transaction.category_name,
            is_shared = True
        )

        await self.account_service.deposit(
            target,
            shared_transaction_item.amount,
            category = DepositCategory.PORTION.value,
            is_shared = True
        )

        shared_transaction_item.status = SharedTransactionStatus.PAID.value

        await self.shared_transaction_item_repository.update(
            shared_transaction_item
        )
>>>>>>> services
