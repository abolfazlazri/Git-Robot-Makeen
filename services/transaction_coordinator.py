from services.account_service import AccountService
from services.split_service import SplitService


class TransactionCoordinator:

    def __init__(self, session):
        self.account_service = AccountService(session)
        self.split_service = SplitService(session)


    async def create_transaction(
            self,
            user: "User",
            amount: int,
            category: str,
            is_shared: bool,
            participant_shares: dict[str, int] = None,
            ):

        if is_shared:
            self.split_service.validate_shares(amount, participant_shares)

        transaction = await self.account_service.withdraw(
            user,
            amount,
            category,
            is_shared
        )

        if is_shared:
            shared = await self.split_service.create_split(transaction)

            await self.split_service.calculate_shared(user, shared, participant_shares)

        return transaction


    async def split_exist_transaction(
            self,
            user: "User",
            transaction: "Transaction",
            participant_shares: dict[str, int]
            ):

        self.split_service.validate_shares(transaction.amount, participant_shares)
        shared = await self.split_service.create_split(transaction)
        await self.split_service.calculate_shared(user, shared, participant_shares)
        transaction.is_shared = True
