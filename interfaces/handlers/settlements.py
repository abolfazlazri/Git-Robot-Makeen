from telegram import InlineKeyboardButton, InlineKeyboardMarkup, ReplyKeyboardMarkup, Update
from telegram.ext import CallbackQueryHandler, ContextTypes, MessageHandler, filters

from interfaces.keyboards.main_menu import MainMenu
from interfaces.notifier import Notifier
from interfaces.session import require_login
from repositories.implementations.user_repository import UserRepository
from services.split_service import SplitService
from utils.database import SessionLocal
from utils.formatters import Formatters
from utils.message import Message


class SettlementHandler:
    """نمایش بدهی‌ها و طلب‌ها و پرداخت یا رد کردن سهم دنگ."""

    BTN_PAY = "💳 پرداخت بدهی"
    BTN_PENDING = "⏳ طلب‌های من"
    SETTLEMENT_MENU = ReplyKeyboardMarkup(
        [[BTN_PAY], [BTN_PENDING], [MainMenu.BTN_BACK]], resize_keyboard=True)

    async def settlement_start(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        if await require_login(update) is None:
            return
        await update.message.reply_text("بخش تسویه حساب:", reply_markup=self.SETTLEMENT_MENU)

    async def debts(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        user = await require_login(update)
        if user is None:
            return

        async with SessionLocal() as session:
            debts = await SplitService(session).get_debts(user)

        if not debts:
            await update.message.reply_text("بدهی پرداخت‌نشده‌ای نداری.")
            return

        for item, creditor, original in debts:
            await update.message.reply_text(
                f"بدهی به {creditor.username}: {Formatters.money(item.amount)}\n"
                f"{original.category_name} | {original.created_at:%Y-%m-%d}",
                reply_markup=InlineKeyboardMarkup([[
                    InlineKeyboardButton("پرداخت", callback_data=f"pay:{item.id}"),
                    InlineKeyboardButton("رد", callback_data=f"reject:{item.id}"),
                ]]),
            )

    async def receivables(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        user = await require_login(update)
        if user is None:
            return

        async with SessionLocal() as session:
            receivables = await SplitService(session).get_receivables(user)

        if not receivables:
            await update.message.reply_text("طلب بازی نداری.")
            return

        lines = [
            f"{debtor.username}: {Formatters.money(item.amount)} ({original.category_name})"
            for item, debtor, original in receivables
        ]
        await update.message.reply_text("طلب‌های تو:\n" + "\n".join(lines))

    async def pay(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        query = update.callback_query
        await query.answer()
        item_id = int(query.data.split(":")[1])

        try:
            async with SessionLocal() as session, session.begin():
                user = await UserRepository(session).get_by_tel_id(str(query.from_user.id))
                if user is None:
<<<<<<< HEAD
                    raise ValueError(Message.LOGIN_REQUIRED)
                item = await SplitService(session).settle_debt(user, item_id)

=======
                    raise ValueError("ابتدا وارد حساب شو.")
                split_service = SplitService(session)
                item = await split_service.settle_debt(user, item_id)
                original = await split_service.get_original(item)
                creditor = await UserRepository(session).get_by_id(original.user_id)
>>>>>>> 8f4ca255406076f96952988203f6bb1344f2451f
        except ValueError as error:
            await query.message.reply_text(str(error))
            return

        await query.edit_message_text(
<<<<<<< HEAD
            f"پرداخت شد: {Formatters.money(item.amount)}\nموجودی: {Formatters.money(user.balance)}")
=======
            f"پرداخت شد: {item.amount:,} تومان\nموجودی: {user.balance:,} تومان"
        )
        await Notifier.send(
            context.bot, creditor.tel_id,
            f"{user.username} سهم {item.amount:,} تومانی «{original.category_name}» را پرداخت کرد.",
        )
>>>>>>> 8f4ca255406076f96952988203f6bb1344f2451f

    async def reject(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        query = update.callback_query
        await query.answer()
        item_id = int(query.data.split(":")[1])

        try:
            async with SessionLocal() as session, session.begin():
                user = await UserRepository(session).get_by_tel_id(str(query.from_user.id))
                if user is None:
<<<<<<< HEAD
                    raise ValueError(Message.LOGIN_REQUIRED)
                item = await SplitService(session).reject_debt(user, item_id)

=======
                    raise ValueError("ابتدا وارد حساب شو.")
                split_service = SplitService(session)
                item = await split_service.reject_debt(user, item_id)
                original = await split_service.get_original(item)
                creditor = await UserRepository(session).get_by_id(original.user_id)
>>>>>>> 8f4ca255406076f96952988203f6bb1344f2451f
        except ValueError as error:
            await query.message.reply_text(str(error))
            return

<<<<<<< HEAD
        await query.edit_message_text(f"این بدهی را رد کردی: {Formatters.money(item.amount)}")
=======
        await query.edit_message_text(f"این بدهی را رد کردی: {item.amount:,} تومان")
        await Notifier.send(
            context.bot, creditor.tel_id,
            f"{user.username} سهم {item.amount:,} تومانی «{original.category_name}» را رد کرد.",
        )
>>>>>>> 8f4ca255406076f96952988203f6bb1344f2451f

    def get_handlers(self):
        return [
            MessageHandler(filters.Text([MainMenu.BTN_SETTLEMENT]), self.settlement_start),
            MessageHandler(filters.Text([self.BTN_PAY]), self.debts),
            MessageHandler(filters.Text([self.BTN_PENDING]), self.receivables),
            CallbackQueryHandler(self.pay, pattern=r"^pay:\d+$"),
            CallbackQueryHandler(self.reject, pattern=r"^reject:\d+$"),
        ]
