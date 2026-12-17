from services.account_service import AccountService
from services.split_service import SplitService


class TransactionCoordinator:

    def __init__(self, session):
        self.account_service = AccountService(session)
        self.split_service = SplitService(session)


    async def creat_transaction(
            self,
            user: "User",
            amount: float,
            category: str,
            is_shared: bool,
            participant_shares: dict[str, float] = None,
            ):

        transaction = await self.account_service.withdraw(
            user,
            amount,
            category,
            is_shared
        )

        if is_shared:
            await self.split_service.create_split(transaction)

            await self.split_service.calculate_shared(user, transaction, participant_shares)

        return transaction


    async def split_exist_transaction(
            self,
            user: "User",
            transaction: "Transaction",
            participant_shares: dict[str, float]
            ):

        await self.split_service.create_split(transaction)
        await self.split_service.calculate_shared(user, transaction, participant_shares)
<<<<<<< HEAD
=======

        transaction.is_shared = True
        await self.transaction_repository.update(transaction)
>>>>>>> origin/services
