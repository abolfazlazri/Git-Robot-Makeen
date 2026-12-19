from enums.shared_transaction_status import SharedTransactionStatus
from enums.transaction_type import TransactionType
from repositories.implementations.user_repository import UserRepository
from repositories.implementations.transaction_repository import TransactionRepository
from repositories.implementations.shared_transaction_item_repository import SharedTransactionItemRepository


class AdminService:
    """گزارش‌های فقط‌خواندنی برای مدیر ربات."""

    def __init__(self, session):
        self.user_repository = UserRepository(session)
        self.transaction_repository = TransactionRepository(session)
        self.item_repository = SharedTransactionItemRepository(session)

    async def list_users(self):
        return await self.user_repository.get_all()

    async def get_summary(self) -> dict:
        users = await self.user_repository.get_all()
        transactions = await self.transaction_repository.get_all()
        pending = await self.item_repository.get_by_status(SharedTransactionStatus.PENDING.value)

        return {
            "users": len(users),
            "linked_users": len([u for u in users if u.tel_id]),
            "total_balance": sum(u.balance for u in users),
            "transactions": len(transactions),
            "deposits": sum(t.amount for t in transactions
                            if t.transaction_type == TransactionType.DEPOSIT.value),
            "withdraws": sum(t.amount for t in transactions
                             if t.transaction_type == TransactionType.WITHDRAW.value),
            "pending_debts": len(pending),
            "pending_amount": sum(i.amount for i in pending),
        }
