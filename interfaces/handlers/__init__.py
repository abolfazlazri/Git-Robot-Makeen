from interfaces.handlers.start import StartHandler
from interfaces.handlers.auth import AuthHandler
from interfaces.handlers.transactions import TransactionHandler
from interfaces.handlers.reports import ReportHandler
from interfaces.handlers.groups import GroupHandler
from interfaces.handlers.shared_expense import SharedExpenseHandler
from interfaces.handlers.settlements import SettlementHandler
from interfaces.handlers.profile import ProfileHandler
from interfaces.handlers.admin import AdminHandler


class HandlerRegistry:
    """ساخت Handlerها و ثبت آن‌ها در Application تلگرام."""

    def __init__(self):
        self.auth = AuthHandler()
        self.transactions = TransactionHandler()
        self.shared_expense = SharedExpenseHandler()
        self.start = StartHandler()
        self.reports = ReportHandler()
        self.groups = GroupHandler()
        self.settlements = SettlementHandler()
        self.profile = ProfileHandler()
        self.admin = AdminHandler()

    def register(self, application):
        # ConversationHandlerها اول ثبت می‌شوند تا مکالمه‌ی فعال اولویت داشته باشد.
        application.add_handler(self.auth.get_handler())
        application.add_handler(self.transactions.get_handler())
        application.add_handler(self.shared_expense.get_handler())
        for handler in self.profile.get_handlers():
            application.add_handler(handler)

        for handler in (self.start.get_handlers() + self.reports.get_handlers()
                        + self.groups.get_handlers() + self.settlements.get_handlers()
                        + self.admin.get_handlers()):
            application.add_handler(handler)
