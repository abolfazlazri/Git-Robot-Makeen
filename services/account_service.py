from datetime import datetime
from models.transaction import Transaction
from models.user import User
from repositories.implementations.transaction_repository import TransactionRepository
from repositories.implementations.user_repository import UserRepository
from enums.transaction_type import TransactionType
from utils.date_utils import DateUtils


class AccountService:

    def __init__(self, session):
        self.transaction_repository = TransactionRepository(session)
        self.user_repository = UserRepository(session)

    async def deposit(
            self,
            user: User,
            amount: int,
            category: str,
            is_shared: bool = False,
            description: str = ""
    ) -> Transaction:

        if amount <= 0:
            raise ValueError("مبلغ باید بیشتر از صفر باشد.")

        user = await self.user_repository.get_for_update(user.id)

        user.balance += amount

        transaction = Transaction(
            user_id=user.id,
            amount=amount,
            category_name=category,
            transaction_type=TransactionType.DEPOSIT.value,
            created_at=DateUtils.now(),
            is_shared=is_shared,
            description=description or None
        )
        await self.transaction_repository.add(transaction)
        await self.user_repository.update(user)
        return transaction

    async def withdraw(
            self,
            user: User,
            amount: int,
            category: str,
            is_shared: bool = False,
            description: str = ""
    ) -> Transaction:

        if amount <= 0:
            raise ValueError("مبلغ باید بیشتر از صفر باشد.")

        if amount > user.balance:
            raise ValueError(f"موجودی کافی نیست. موجودی فعلی: {user.balance:,} تومان")

        user = await self.user_repository.get_for_update(user.id)

        user.balance -= amount

        transaction = Transaction(
            user_id=user.id,
            amount=amount,
            category_name=category,
            transaction_type=TransactionType.WITHDRAW.value,
            created_at=DateUtils.now(),
            is_shared=is_shared,
            description=description or None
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
