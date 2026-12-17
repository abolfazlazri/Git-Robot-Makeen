from interfaces.handlers.start import StartHandler
from interfaces.handlers.auth import AuthHandler
from interfaces.handlers.transactions import TransactionHandler
from interfaces.handlers.reports import ReportHandler
from interfaces.handlers.groups import GroupHandler
from interfaces.handlers.settlements import SettlementHandler
from interfaces.handlers.admin import AdminHandler
from interfaces.handlers.shared_expense import SharedExpenseHandler


class HandlerRegistry:
    """ساخت Handlerها و ثبت آن‌ها در Telegram Application."""

    def __init__(self):
        self.auth = AuthHandler()
        self.transactions = TransactionHandler()
        self.start = StartHandler()
        self.reports = ReportHandler()
        self.groups = GroupHandler()
        self.settlements = SettlementHandler()
        self.admin = AdminHandler()
        self.shared_expense = SharedExpenseHandler()

    def register(self, application):
        # ConversationHandlerها ابتدا ثبت می‌شوند تا مکالمه‌های فعال اولویت داشته باشند.
        application.add_handler(self.auth.get_handler())
        application.add_handler(self.transactions.get_handler())
        application.add_handler(self.shared_expense.get_handler())

        for handler in self.start.get_handlers():
            application.add_handler(handler)
        for handler in self.reports.get_handlers():
            application.add_handler(handler)
        for handler in self.groups.get_handlers():
            application.add_handler(handler)
        for handler in self.settlements.get_handlers():
            application.add_handler(handler)
        for handler in self.admin.get_handlers():
            application.add_handler(handler)
