from services.account_service import AccountService
from services.split_service import SplitService


class TransactionCoordinator:

<<<<<<< HEAD

    # TODO: Retrieve the session from the database
=======
>>>>>>> services
    def __init__(self, session):
        self.account_service = AccountService(session)
        self.split_service = SplitService(session)


<<<<<<< HEAD
    def creat_transaction(
=======
    async def creat_transaction(
>>>>>>> services
            self,
            user: "User",
            amount: float,
            category: str,
            is_shared: bool,
<<<<<<< HEAD
            participant: list["User"] = None,
            ):

        transaction = self.account_service.withdraw(
            user.id,
=======
            participant_shares: dict[str, float] = None,
            ):

        transaction = await self.account_service.withdraw(
            user,
>>>>>>> services
            amount,
            category,
            is_shared
        )

        if is_shared:
<<<<<<< HEAD
            self.split_service.creat_split(transaction)

            self.split_service.calculate_shared(user, transaction, participant)
=======
            await self.split_service.create_split(transaction)

            await self.split_service.calculate_shared(user, transaction, participant_shares)
>>>>>>> services

        return transaction


<<<<<<< HEAD
    def split_exist_transaction(
            self,
            user: "User",
            transaction: "Transaction",
            participant: list["User"]
            ):

        self.split_service.creat_split(transaction)
        self.split_service.calculate_shared(user, transaction, participant)
=======
    async def split_exist_transaction(
            self,
            user: "User",
            transaction: "Transaction",
            participant_shares: dict[str, float]
            ):

        await self.split_service.create_split(transaction)
        await self.split_service.calculate_shared(user, transaction, participant_shares)
>>>>>>> services
