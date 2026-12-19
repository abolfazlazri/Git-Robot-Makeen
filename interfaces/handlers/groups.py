from telegram import Update
from telegram.ext import (
    ContextTypes, ConversationHandler, MessageHandler, CommandHandler, filters,
)

from interfaces.keyboards.main_menu import MainMenu
from interfaces.keyboards.group_menu import GroupMenu
from interfaces.notifier import Notifier
from interfaces.session import require_login
from repositories.implementations.user_repository import UserRepository
from services.group_service import GroupService
from utils.database import SessionLocal


class GroupHandler:
    """مدیریت منو و درخواست‌های مربوط به گروه‌های مالی."""

    NEW_NAME = 0
    GROUP_NAME, MEMBER_USERNAME = range(2)

    async def group_start(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        if await require_login(update) is None:
            return
        await update.message.reply_text("دنگ و گروه‌ها:", reply_markup=GroupMenu.menu)

    # ---------- ساخت گروه ----------

    async def new_group_start(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        if await require_login(update) is None:
            return ConversationHandler.END
        await update.message.reply_text(
            "نام گروه را بنویس:", reply_markup=MainMenu.cancel_menu
        )
        return self.NEW_NAME

    async def get_new_name(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        try:
            async with SessionLocal() as session, session.begin():
                user = await UserRepository(session).get_by_tel_id(
                    str(update.effective_user.id))
                if user is None:
                    await update.message.reply_text(
                        "ابتدا وارد حساب شو.", reply_markup=MainMenu.auth_menu)
                    return ConversationHandler.END
                group = await GroupService(session).create_group(user, update.message.text)
        except ValueError as error:
            await update.message.reply_text(f"{error}\nدوباره بنویس یا لغو را بزن.")
            return self.NEW_NAME

        await update.message.reply_text(
            f"گروه «{group.name}» ساخته شد.\n"
            "با «افزودن عضو» می‌توانی بقیه را اضافه کنی.",
            reply_markup=GroupMenu.menu,
        )
        return ConversationHandler.END

    # ---------- افزودن عضو ----------

    async def add_member_start(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        if await require_login(update) is None:
            return ConversationHandler.END
        await update.message.reply_text(
            "نام گروهی که ساخته‌ای را بنویس:", reply_markup=MainMenu.cancel_menu
        )
        return self.GROUP_NAME

    async def get_group_name(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        context.user_data["group_name"] = update.message.text.strip()
        await update.message.reply_text("نام‌کاربری عضو جدید را بنویس:")
        return self.MEMBER_USERNAME

    async def get_member_username(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        group_name = context.user_data.get("group_name", "")

        try:
            async with SessionLocal() as session, session.begin():
                user = await UserRepository(session).get_by_tel_id(
                    str(update.effective_user.id))
                if user is None:
                    await update.message.reply_text(
                        "ابتدا وارد حساب شو.", reply_markup=MainMenu.auth_menu)
                    return ConversationHandler.END
                new_member = await GroupService(session).add_member(
                    user, group_name, update.message.text)
        except ValueError as error:
            await update.message.reply_text(f"{error}\nدوباره بنویس یا لغو را بزن.")
            return self.MEMBER_USERNAME

        context.user_data.pop("group_name", None)
        await update.message.reply_text(
            f"{new_member.username} به گروه «{group_name}» اضافه شد.",
            reply_markup=GroupMenu.menu,
        )
        await Notifier.send(
            context.bot, new_member.tel_id,
            f"{user.username} تو را به گروه «{group_name}» اضافه کرد.",
        )
        return ConversationHandler.END

    # ---------- گروه‌های من ----------

    async def my_groups(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        user = await require_login(update)
        if user is None:
            return

        async with SessionLocal() as session:
            groups = await GroupService(session).get_user_groups(user)

        if not groups:
            await update.message.reply_text("هنوز عضو هیچ گروهی نیستی.", reply_markup=GroupMenu.menu)
            return

        lines = [f"📋 {group.name}: {'، '.join(usernames)}" for group, usernames in groups]
        await update.message.reply_text("گروه‌های تو:\n" + "\n".join(lines), reply_markup=GroupMenu.menu)

    async def cancel(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        context.user_data.pop("group_name", None)
        await update.message.reply_text("لغو شد.", reply_markup=GroupMenu.menu)
        return ConversationHandler.END

    def get_handlers(self):
        normal_text = filters.TEXT & ~filters.COMMAND & ~filters.Text([MainMenu.BTN_CANCEL])
        fallbacks = [
            CommandHandler("cancel", self.cancel),
            MessageHandler(filters.Text([MainMenu.BTN_CANCEL]), self.cancel),
        ]
        new_group = ConversationHandler(
            entry_points=[MessageHandler(
                filters.Text([GroupMenu.BTN_NEW_GROUP]), self.new_group_start)],
            states={self.NEW_NAME: [MessageHandler(normal_text, self.get_new_name)]},
            fallbacks=fallbacks,
        )
        add_member = ConversationHandler(
            entry_points=[MessageHandler(
                filters.Text([GroupMenu.BTN_ADD_MEMBER]), self.add_member_start)],
            states={
                self.GROUP_NAME: [MessageHandler(normal_text, self.get_group_name)],
                self.MEMBER_USERNAME: [MessageHandler(normal_text, self.get_member_username)],
            },
            fallbacks=fallbacks,
        )
        return [
            new_group,
            add_member,
            MessageHandler(filters.Text([MainMenu.BTN_GROUPS]), self.group_start),
            MessageHandler(filters.Text([GroupMenu.BTN_MY_GROUPS]), self.my_groups),
        ]
