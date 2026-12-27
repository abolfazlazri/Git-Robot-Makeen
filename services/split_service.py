from models.shared_transaction import SharedTransaction
from models.shared_transaction_item import SharedTransactionItem
from models.user import User
from repositories.implementations.shared_transaction_repository import SharedTransactionRepository
from repositories.implementations.shared_transaction_item_repository import SharedTransactionItemRepository
from repositories.implementations.transaction_repository import TransactionRepository
from repositories.implementations.user_repository import UserRepository
from enums.shared_transaction_status import SharedTransactionStatus
from enums.deposit_transaction_category import DepositCategory
from services.account_service import AccountService


class SplitService:
    """هزینه‌ی مشترک (دنگ): ثبت، بدهی‌ها، طلب‌ها و تسویه."""

    def __init__(self, session):
        self.shared_transaction_repository = SharedTransactionRepository(session)
        self.item_repository = SharedTransactionItemRepository(session)
        self.transaction_repository = TransactionRepository(session)
        self.user_repository = UserRepository(session)
        self.account_service = AccountService(session)

    async def create_shared_expense(self, user: User, total: int, category: str, shares: dict[str, int]):
        """shares سهم دیگران است ({نام‌کاربری: مبلغ})؛ باقی‌مانده سهم خود کاربر می‌شود.

        بدهکارها و سهم‌شان را برمی‌گرداند: ([(بدهکار، سهم)], سهم خود کاربر).
        """

        if not shares:
            raise ValueError("حداقل یک نفر غیر از خودت را وارد کن.")

        own_share = total - sum(shares.values())
        if own_share < 0:
            raise ValueError("جمع سهم‌ها از مبلغ کل بیشتر است.")

        debtors = []
        for username, amount in shares.items():
            debtor = await self.user_repository.get_by_username(username)
            if debtor is None:
                raise ValueError(f"کاربر {username} پیدا نشد.")
            if debtor.id == user.id:
                raise ValueError("نام خودت را وارد نکن؛ باقی‌مانده سهم خودت حساب می‌شود.")
            debtors.append((debtor, amount))

        transaction = await self.account_service.withdraw(user, total, category, is_shared=True)
        shared = await self.shared_transaction_repository.add(
            SharedTransaction(transaction_id=transaction.id))

        for debtor, amount in debtors:
            await self.item_repository.add(SharedTransactionItem(
                shared_transaction_id=shared.id,
                user_id=debtor.id,
                amount=amount,
                status=SharedTransactionStatus.PENDING.value))

        # سهم خود پرداخت‌کننده همان لحظه تسویه است.
        if own_share > 0:
            await self.item_repository.add(SharedTransactionItem(
                shared_transaction_id=shared.id,
                user_id=user.id,
                amount=own_share,
                status=SharedTransactionStatus.PAID.value))

        return debtors, own_share

    async def get_original(self, item: SharedTransactionItem):
        """تراکنش اصلی که این سهم از آن ساخته شده است."""

        shared = await self.shared_transaction_repository.get_by_id(item.shared_transaction_id)
        return await self.transaction_repository.get_by_id(shared.transaction_id)

    async def get_debts(self, user: User):
        """بدهی‌های پرداخت‌نشده‌ی کاربر: (سهم، طلبکار، تراکنش)."""

        items = await self.item_repository.get_by_user_and_status(
            user.id, SharedTransactionStatus.PENDING.value)

        result = []
        for item in items:
            original = await self.get_original(item)
            creditor = await self.user_repository.get_by_id(original.user_id)
            result.append((item, creditor, original))
        return result

    async def get_receivables(self, user: User):
        """طلب‌های پرداخت‌نشده‌ی کاربر: (سهم، بدهکار، تراکنش)."""

        items = await self.item_repository.get_by_creditor_and_status(
            user.id, SharedTransactionStatus.PENDING.value)

        result = []
        for item in items:
            debtor = await self.user_repository.get_by_id(item.user_id)
            result.append((item, debtor, await self.get_original(item)))
        return result

    async def get_user_item(self, user: User, item_id: int) -> SharedTransactionItem:
        item = await self.item_repository.get_for_update(item_id)

        if item is None or item.user_id != user.id:
            raise ValueError("این بدهی پیدا نشد.")

        if item.status != SharedTransactionStatus.PENDING.value:
            raise ValueError("این بدهی دیگر در انتظار پرداخت نیست.")

        return item

    async def settle_debt(self, user: User, item_id: int):
        """پرداخت سهم: از حساب بدهکار کم و به حساب طلبکار اضافه می‌شود."""

        item = await self.get_user_item(user, item_id)
        original = await self.get_original(item)

        for user_id in sorted((user.id, original.user_id)):
            await self.user_repository.get_for_update(user_id)
            
        creditor = await self.user_repository.get_by_id(original.user_id)

        await self.account_service.withdraw(user, item.amount, original.category_name, is_shared=True)
        await self.account_service.deposit(
            creditor, item.amount, DepositCategory.PORTION.value, is_shared=True)

        item.status = SharedTransactionStatus.PAID.value
        await self.item_repository.update(item)
        return item

    async def reject_debt(self, user: User, item_id: int):
        """بدهکار می‌تواند سهمی را که درست نمی‌داند رد کند؛ پولی جابه‌جا نمی‌شود."""

        item = await self.get_user_item(user, item_id)

        item.status = SharedTransactionStatus.REJECTED.value
        await self.item_repository.update(item)
        return item
