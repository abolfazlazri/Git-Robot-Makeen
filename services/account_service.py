<<<<<<< HEAD
from datetime import datetime
=======
from datetime import date
>>>>>>> 8f4ca255406076f96952988203f6bb1344f2451f
from models.transaction import Transaction
from models.user import User
from repositories.implementations.transaction_repository import TransactionRepository
from repositories.implementations.user_repository import UserRepository
from enums.transaction_type import TransactionType
<<<<<<< HEAD
from utils.date_utils import DateUtils
=======
from utils.time_helper import TimeHelper

>>>>>>> 8f4ca255406076f96952988203f6bb1344f2451f


class AccountService:

    def __init__(self, session):
        self.session = session
        self.transaction_repository = TransactionRepository(session)
        self.user_repository = UserRepository(session)

<<<<<<< HEAD
    async def deposit(
            self,
            user: User,
            amount: int,
            category: str,
            is_shared: bool = False,
=======
    async def lock_users(self, *users: "User") -> None:
        """قفل ردیف کاربران (FOR UPDATE) به ترتیب id؛ ترتیب ثابت از بن‌بست جلوگیری می‌کند.

        refresh موجودی را هم از دیتابیس تازه می‌کند، پس مقدار کهنهٔ user.balance
        که قبل از قفل خوانده شده بود، دیگر استفاده نمی‌شود.
        """
        for user in sorted({u.id: u for u in users}.values(), key=lambda u: u.id):
            await self.session.refresh(user, with_for_update=True)

    @staticmethod
    async def show_balance(user: "User") -> float:
        return user.balance

    async def deposit(
            self,
            user: "User",
            amount: int,
            category: str,
            is_shared: bool,
>>>>>>> 8f4ca255406076f96952988203f6bb1344f2451f
            description: str = ""
    ) -> Transaction:

        if amount <= 0:
            raise ValueError("مبلغ باید بیشتر از صفر باشد.")

        await self.lock_users(user)
        user.balance += amount

        transaction = Transaction(
<<<<<<< HEAD
            user_id=user.id,
            amount=amount,
            category_name=category,
            transaction_type=TransactionType.DEPOSIT.value,
            created_at=DateUtils.now(),
            is_shared=is_shared,
            description=description or None
=======
            user_id = user.id,
            amount = amount,
            category_name = category,
            transaction_type =  TransactionType.DEPOSIT.value,
            created_at = TimeHelper.now(),
            is_shared = is_shared,
            description = description or None
>>>>>>> 8f4ca255406076f96952988203f6bb1344f2451f
        )
        await self.transaction_repository.add(transaction)
        await self.user_repository.update(user)
        return transaction

    async def withdraw(
            self,
<<<<<<< HEAD
            user: User,
            amount: int,
            category: str,
            is_shared: bool = False,
=======
            user: "User",
            amount: int,
            category: str,
            is_shared: bool,
>>>>>>> 8f4ca255406076f96952988203f6bb1344f2451f
            description: str = ""
    ) -> Transaction:

        if amount <= 0:
            raise ValueError("مبلغ باید بیشتر از صفر باشد.")

<<<<<<< HEAD
=======
        await self.lock_users(user)
>>>>>>> 8f4ca255406076f96952988203f6bb1344f2451f
        if amount > user.balance:
            raise ValueError(f"موجودی کافی نیست. موجودی فعلی: {user.balance:,} تومان")

        user.balance -= amount

        transaction = Transaction(
<<<<<<< HEAD
            user_id=user.id,
            amount=amount,
            category_name=category,
            transaction_type=TransactionType.WITHDRAW.value,
            created_at=DateUtils.now(),
            is_shared=is_shared,
            description=description or None
=======
            user_id = user.id,
            amount = amount,
            category_name = category,
            transaction_type =  TransactionType.WITHDRAW.value,
            created_at = TimeHelper.now(),
            is_shared = is_shared,
            description = description or None
>>>>>>> 8f4ca255406076f96952988203f6bb1344f2451f
        )
        await self.transaction_repository.add(transaction)
        await self.user_repository.update(user)
        return transaction

    async def show_all_transactions(self, user: User) -> list[Transaction]:
        return await self.transaction_repository.get_by_user_id(user.id)

    async def get_report(self, user: User, start_date: datetime, end_date: datetime) -> dict:
        """گزارش یک بازه‌ی زمانی: جمع کل درآمد و هزینه + جمع هر دسته‌بندی."""

        rows = await self.transaction_repository.get_category_totals(
            user.id, start_date, end_date)

        report = {
            "count": 0,
            "income": 0,
            "expense": 0,
            "income_categories": [],   # (نام دسته، مجموع، تعداد)
            "expense_categories": [],
        }

        for category, transaction_type, total, count in rows:
            total = int(total)
            report["count"] += count

            if transaction_type == TransactionType.DEPOSIT.value:
                report["income"] += total
                report["income_categories"].append((category, total, count))
            else:
                report["expense"] += total
                report["expense_categories"].append((category, total, count))

        # دسته‌ی پرخرج‌تر بالاتر نمایش داده می‌شود.
        report["income_categories"].sort(key=lambda row: row[1], reverse=True)
        report["expense_categories"].sort(key=lambda row: row[1], reverse=True)
        return report
