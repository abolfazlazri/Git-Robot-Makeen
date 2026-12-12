from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

token = '9073382203:AAGZ7a9DX5x_mBrbaSlG6cqI-vL6jDGxvgM'
bot_username = '@Transaction_Makeenbot'


async def start_command(updata: Update, context: ContextTypes.DEFAULT_TYPE):
    user = updata.effective_user
    await updata.message.reply_text(f'سلام {user.first_name or ''} به ربات مدریت تراکنشات خوش اومدی!')


async def help_command(updata: Update, context: ContextTypes.DEFAULT_TYPE):
    await updata.message.reply_text('من یک ربات ساده هستم و دستورات من : start / help / custom هست همین طور به بعضی از نوشته های شما پاسخ می دهم')


async def custom_command(updata: Update, context: ContextTypes.DEFAULT_TYPE):
    await updata.message.reply_text('این یک دستور سفارشی هست')


def handle_response(text: str):
    if not text:
        return 'چیزی دریافت نکردم'
    user_text = text.lower()
    if 'hello' in user_text or 'سلام' in user_text:
        return 'علیک سلام'
    elif 'how are you' in user_text or 'چطوری' in user_text:
        return 'ممنون توخوبی؟'
    elif 'I love code' in user_text:
        return "عالیه پس خوب جایی اومدی"
    return 'متوجه نشدم'


async def handle_message(updata: Update, context: ContextTypes.DEFAULT_TYPE):
    if not updata.message or not updata.message.text:
        return
    message = updata.message
    text = message.text
    chat_type = message.chat.type

    print(f'user : {message.chat.id} , chat type : {chat_type} , text  {text}')

    if chat_type in ('group', 'supergroup'):
        if (bot_username in text.lower()):
            t = text.replace(bot_username, '').strip()
            response = handle_response(t)
        else:
            return
    else:
        response = handle_response(text)

    await message.reply_text(response)


async def error(updata: Update, context: ContextTypes.DEFAULT_TYPE):
    print(f'update : {updata} ,cause error : {context.error}')


if __name__ == '__main__':

    print('bot starting...')
    app = Application.builder().token(token).build()

    app.add_handler(CommandHandler('start', start_command))
    app.add_handler(CommandHandler('help', help_command))
    app.add_handler(CommandHandler('custom', custom_command))

    app.add_handler(MessageHandler(
        filters.TEXT & ~filters.COMMAND, handle_message))

    app.add_error_handler(error)

    print('polling')

    app.run_polling(poll_interval=3)
