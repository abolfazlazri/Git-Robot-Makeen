from telegram import Update
from telegram.ext import ContextTypes, MessageHandler, filters
from interfaces.keyboards.main_menu import MainMenu
from interfaces.keyboards.group_menu import GroupMenu


class GroupHandler:
    """مدیریت منو و درخواست‌های مربوط به گروه‌های مالی."""

    async def group_start(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        await update.message.reply_text("مدیریت گروه‌ها:", reply_markup=GroupMenu.menu)

    async def group_action(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        action = update.message.text
        # TODO: ساخت گروه، افزودن عضو، هزینه مشترک و فهرست گروه‌ها را به services وصل کن.
        # منطق تقسیم سهم اعضا باید در لایه services قرار بگیرد.
        await update.message.reply_text(
            f"گزینه «{action}» هنوز به سرویس گروه‌ها متصل نشده.",
            reply_markup=GroupMenu.menu,
        )

    def get_handlers(self):
        return [
            MessageHandler(filters.Text([MainMenu.BTN_GROUPS]), self.group_start),
            MessageHandler(filters.Text([
                GroupMenu.BTN_NEW_GROUP, GroupMenu.BTN_ADD_MEMBER,
                GroupMenu.BTN_SHARED_EXPENSE, GroupMenu.BTN_MY_GROUPS,
            ]), self.group_action),
        ]
