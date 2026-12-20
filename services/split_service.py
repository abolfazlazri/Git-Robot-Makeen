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
from utils.time_helper import TimeHelper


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

<<<<<<< HEAD
        بدهکارها و سهم‌شان را برمی‌گرداند: ([(بدهکار، سهم)], سهم خود کاربر).
        """
=======
        shared_transaction = SharedTransaction(
            transaction_id = transaction.id,
            created_at = TimeHelper.now(),
        )
>>>>>>> 8f4ca255406076f96952988203f6bb1344f2451f

        if not shares:
            raise ValueError("حداقل یک نفر غیر از خودت را وارد کن.")

        own_share = total - sum(shares.values())
        if own_share < 0:
            raise ValueError("جمع سهم‌ها از مبلغ کل بیشتر است.")

<<<<<<< HEAD
        debtors = []
        for username, amount in shares.items():
            debtor = await self.user_repository.get_by_username(username)
            if debtor is None:
=======
    @staticmethod
    def validate_shares(total: int, participant_shares: dict[str, int]) -> None:
        """جمع سهم‌ها باید دقیقاً برابر مبلغ کل باشد (مرجع نهایی؛ handler فقط پیش‌بررسی است)."""

        if not participant_shares:
            raise ValueError("حداقل یک نفر را وارد کن.")
        for username, amount in participant_shares.items():
            if not isinstance(amount, int) or isinstance(amount, bool) or amount <= 0:
                raise ValueError(f"سهم {username} باید عدد صحیح مثبت باشد.")
        if sum(participant_shares.values()) != total:
            raise ValueError("جمع سهم‌ها با مبلغ کل برابر نیست.")

    async def calculate_shared(
            self,
            user: "User",
            transaction: "SharedTransaction",
            participant_shares: dict[str, int],
            ):

        if not participant_shares:
            raise ValueError("حداقل یک نفر را وارد کن.")

        for username, amount in participant_shares.items():

            get_user = await self.user_repository.get_by_username(username)

            if get_user is None:
>>>>>>> 8f4ca255406076f96952988203f6bb1344f2451f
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

<<<<<<< HEAD
    async def get_user_item(self, user: User, item_id: int) -> SharedTransactionItem:
        item = await self.item_repository.get_by_id(item_id)
=======
    async def settle_debt(
            self,
            user: "User",
            item_id: int,
            ):

        # قفل خود سهم: دو کلیک هم‌زمان روی «پرداخت» نباید دوبار برداشت کند.
        item = await self.shared_transaction_item_repository.get_by_id_for_update(item_id)
>>>>>>> 8f4ca255406076f96952988203f6bb1344f2451f

        if item is None or item.user_id != user.id:
            raise ValueError("این بدهی پیدا نشد.")

        if item.status != SharedTransactionStatus.PENDING.value:
            raise ValueError("این بدهی دیگر در انتظار پرداخت نیست.")

<<<<<<< HEAD
        return item

    async def settle_debt(self, user: User, item_id: int):
        """پرداخت سهم: از حساب بدهکار کم و به حساب طلبکار اضافه می‌شود."""

        item = await self.get_user_item(user, item_id)
        original = await self.get_original(item)
        creditor = await self.user_repository.get_by_id(original.user_id)

        await self.account_service.withdraw(user, item.amount, original.category_name, is_shared=True)
=======
        if item.status == SharedTransactionStatus.REJECTED.value:
            raise ValueError("این بدهی رد شده است و قابل پرداخت نیست.")

        original = await self.get_original(item)
        creditor = await self.user_repository.get_by_id(original.user_id)

        # هر دو حساب با ترتیب ثابت قفل می‌شوند (جلوگیری از deadlock بین دو تسویهٔ متقابل).
        await self.account_service.lock_users(user, creditor)
        await self.account_service.withdraw(
            user, item.amount, original.category_name, is_shared=True)
>>>>>>> 8f4ca255406076f96952988203f6bb1344f2451f
        await self.account_service.deposit(
            creditor, item.amount, DepositCategory.PORTION.value, is_shared=True)

        item.status = SharedTransactionStatus.PAID.value
<<<<<<< HEAD
        await self.item_repository.update(item)
        return item

    async def reject_debt(self, user: User, item_id: int):
        """بدهکار می‌تواند سهمی را که درست نمی‌داند رد کند؛ پولی جابه‌جا نمی‌شود."""

        item = await self.get_user_item(user, item_id)

        item.status = SharedTransactionStatus.REJECTED.value
        await self.item_repository.update(item)
=======
        await self.shared_transaction_item_repository.update(item)
        return item

    async def reject_debt(self, user: "User", item_id: int):
        """بدهکار می‌تواند سهمی را که درست نمی‌داند رد کند؛ پولی جابه‌جا نمی‌شود."""

        item = await self.shared_transaction_item_repository.get_by_id_for_update(item_id)

        if item is None or item.user_id != user.id:
            raise ValueError("این بدهی پیدا نشد.")

        if item.status != SharedTransactionStatus.PENDING.value:
            raise ValueError("این بدهی دیگر در انتظار پرداخت نیست.")

        item.status = SharedTransactionStatus.REJECTED.value
        await self.shared_transaction_item_repository.update(item)
>>>>>>> 8f4ca255406076f96952988203f6bb1344f2451f
        return item
