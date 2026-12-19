from models.shared_transaction import SharedTransaction
from models.shared_transaction_item import SharedTransactionItem
from repositories.implementations.shared_transaction_repository import SharedTransactionRepository
from repositories.implementations.shared_transaction_item_repository import SharedTransactionItemRepository
from repositories.implementations.user_repository import UserRepository
from enums.shared_transaction_status import SharedTransactionStatus
from enums.deposit_transaction_category import DepositCategory
from services.account_service import AccountService
from utils.time_helper import TimeHelper


class SplitService:

    def __init__(self, session):
        self.shared_transaction_repository = SharedTransactionRepository(session)
        self.shared_transaction_item_repository = SharedTransactionItemRepository(session)
        self.user_repository = UserRepository(session)
        self.account_service = AccountService(session)

    async def create_split(
            self,
            transaction: "Transaction",
            ):

        shared_transaction = SharedTransaction(
            transaction_id = transaction.id,
            created_at = TimeHelper.now(),
        )

        await self.shared_transaction_repository.add(shared_transaction)
        return shared_transaction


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
                raise ValueError(f"کاربر {username} پیدا نشد.")


            if get_user.id == user.id:
                status = SharedTransactionStatus.PAID.value
            else:
                status = SharedTransactionStatus.PENDING.value

            shared_item = SharedTransactionItem(
                shared_transaction_id = transaction.id,
                user_id = get_user.id,
                amount = amount,
                status = status
            )
            await self.shared_transaction_item_repository.add(shared_item)

    async def get_original(self, item: "SharedTransactionItem"):
        """تراکنش اصلی که این سهم از آن ساخته شده است."""

        shared = await self.shared_transaction_repository.get_by_id(item.shared_transaction_id)
        return await self.account_service.transaction_repository.get_by_id(shared.transaction_id)

    async def get_debts(self, user: "User"):
        """بدهی‌های پرداخت‌نشده کاربر: (سهم، طلبکار، تراکنش)."""

        items = await self.shared_transaction_item_repository.get_by_user_and_status(
            user.id, SharedTransactionStatus.PENDING.value)
        result = []
        for item in items:
            original = await self.get_original(item)
            creditor = await self.user_repository.get_by_id(original.user_id)
            result.append((item, creditor, original))
        return result

    async def get_receivables(self, user: "User"):
        """طلب‌های پرداخت‌نشده کاربر: (سهم، بدهکار، تراکنش)."""

        items = await self.shared_transaction_item_repository.get_by_creditor_and_status(
            user.id, SharedTransactionStatus.PENDING.value)
        result = []
        for item in items:
            debtor = await self.user_repository.get_by_id(item.user_id)
            result.append((item, debtor, await self.get_original(item)))
        return result

    async def settle_debt(
            self,
            user: "User",
            item_id: int,
            ):

        # قفل خود سهم: دو کلیک هم‌زمان روی «پرداخت» نباید دوبار برداشت کند.
        item = await self.shared_transaction_item_repository.get_by_id_for_update(item_id)

        if item is None or item.user_id != user.id:
            raise ValueError("این بدهی پیدا نشد.")

        if item.status == SharedTransactionStatus.PAID.value:
            raise ValueError("این بدهی قبلاً پرداخت شده است.")

        if item.status == SharedTransactionStatus.REJECTED.value:
            raise ValueError("این بدهی رد شده است و قابل پرداخت نیست.")

        original = await self.get_original(item)
        creditor = await self.user_repository.get_by_id(original.user_id)

        # هر دو حساب با ترتیب ثابت قفل می‌شوند (جلوگیری از deadlock بین دو تسویهٔ متقابل).
        await self.account_service.lock_users(user, creditor)
        await self.account_service.withdraw(
            user, item.amount, original.category_name, is_shared=True)
        await self.account_service.deposit(
            creditor, item.amount, category=DepositCategory.PORTION.value, is_shared=True)

        item.status = SharedTransactionStatus.PAID.value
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
        return item
