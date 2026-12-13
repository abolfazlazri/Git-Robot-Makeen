import os
from dotenv import load_dotenv
from telegram.ext import Application
from interfaces.handlers import register_handlers

def main():

    load_dotenv()

    token = os.getenv('bot token')

    application = Application.builder().token(token).build()
    register_handlers(application)

    print('Run Robot...')
    application.run_polling(poll_interval=2)


if __name__ == '__main__':
    main()
