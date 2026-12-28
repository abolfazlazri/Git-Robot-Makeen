from sqlalchemy import func, select
from models.transaction import Transaction
from repositories.interfaces.transaction_repository_interface import ITransactionRepository
from repositories.implementations.base_repository import BaseRepository


class TransactionRepository(BaseRepository, ITransactionRepository):

    def __init__(self, session):
        super().__init__(session, Transaction)

    async def get_by_user_id(self, user_id: int) -> list[Transaction]:
        stmt = select(Transaction).where(Transaction.user_id == user_id
        ).order_by(Transaction.created_at, Transaction.id)
        return list((await self.session.scalars(stmt)).all())

    async def get_by_category(self, user_id: int, category_name: str) -> list[Transaction]:
        stmt = select(Transaction).where(
            Transaction.user_id == user_id, 
            Transaction.category_name == category_name)
        
        result = await self.session.scalars(stmt)

        return list(result.all())

    async def get_by_date_range(self, user_id: int, start_date, end_date) -> list[Transaction]:
        stmt = select(Transaction).where(
            Transaction.user_id == user_id, 
            Transaction.created_at >= start_date, 
            Transaction.created_at <= end_date)
        
        result = await self.session.scalars(stmt)

        return list(result.all())

    async def get_category_totals(self, user_id: int, start_date, end_date) -> list[tuple]:
        stmt = (select(Transaction.category_name,
                       Transaction.transaction_type,
                       func.sum(Transaction.amount),
                       func.count(Transaction.id))
                .where(Transaction.user_id == user_id,
                       Transaction.created_at >= start_date,
                       Transaction.created_at <= end_date)
                .group_by(Transaction.category_name, Transaction.transaction_type))

        result = await self.session.execute(stmt)

        return list(result.all())

    async def get_by_type(self, user_id: int, transaction_type: str) -> list[Transaction]:
        stmt = select(Transaction).where(
            Transaction.user_id == user_id, 
            Transaction.transaction_type == transaction_type)
        
        result = await self.session.scalars(stmt)
        
        return list(result.all())
    
    #برای استفاده در آینده
    async def delete(self, transaction_id: int) -> bool:
        transaction = await self.get_by_id(transaction_id)

        if transaction is None:
            return False

        await self.session.delete(transaction)
        await self.session.flush()
        return True

    async def count_all(self) -> int:
        return await self.session.scalar(select(func.count(Transaction.id))) or 0
