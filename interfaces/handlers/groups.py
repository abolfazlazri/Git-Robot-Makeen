from telegram import Update
from telegram.ext import ContextTypes, MessageHandler, filters
from interfaces.keyboards.main_menu import MainMenu
from interfaces.keyboards.group_menu import GroupMenu
from interfaces.session import require_login


class GroupHandler:
    """مدیریت منو و درخواست‌های مربوط به گروه‌های مالی."""

    async def group_start(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        if await require_login(update) is None:
            return
        await update.message.reply_text("دنگ و گروه‌ها:", reply_markup=GroupMenu.menu)

    async def group_action(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        action = update.message.text
        # TODO: ساخت گروه (نیاز به مدل‌های Group و GroupMember، repository و service).
        # TODO: افزودن عضو به گروه.
        # TODO: نمایش فهرست گروه‌های کاربر.
        await update.message.reply_text(
            f"گزینه «{action}» هنوز آماده نیست.", reply_markup=GroupMenu.menu
        )

    def get_handlers(self):
        return [
            MessageHandler(filters.Text([MainMenu.BTN_GROUPS]), self.group_start),
            MessageHandler(filters.Text([
                GroupMenu.BTN_NEW_GROUP, GroupMenu.BTN_ADD_MEMBER,
                GroupMenu.BTN_MY_GROUPS,
            ]), self.group_action),
        ]
