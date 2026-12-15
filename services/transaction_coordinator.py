from services.account_service import AccountService
from services.split_service import SplitService


class TransactionCoordinator:


    # TODO: Retrieve the session from the database
    def __init__(self, session):
        self.account_service = AccountService(session)
        self.split_service = SplitService(session)


    async def creat_transaction(
            self,
            user: "User",
            amount: float,
            category: str,
            is_shared: bool,
            participant: list["User"] = None,
            ):

        transaction = await self.account_service.withdraw(
            user.id,
            amount,
            category,
            is_shared
        )

        if is_shared:
            await self.split_service.create_split(transaction)

            await self.split_service.calculate_shared(user, transaction, participant)

        return transaction


    async def split_exist_transaction(
            self,
            user: "User",
            transaction: "Transaction",
            participant: list["User"]
            ):

        await self.split_service.create_split(transaction)
        await self.split_service.calculate_shared(user, transaction, participant)