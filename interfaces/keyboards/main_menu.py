from telegram import ReplyKeyboardMarkup


class MainMenu:
    """تعریف متن دکمه‌ها و صفحه‌کلیدهای اصلی ربات."""

    BTN_INCOME = "💰 ثبت درآمد"
    BTN_EXPENSE = "💸 ثبت هزینه"
    BTN_REPORT = "📊 گزارش مالی"
    BTN_HISTORY = "📜 تاریخچه کل تراکنش‌ها"
    BTN_GROUPS = "👥 گروه‌های مالی"
    BTN_SETTLEMENT = "🤝 تسویه حساب"
    BTN_ACCOUNT = "👤  حساب کاربری و موجودی"
    BTN_SETTINGS = "⚙️ تنظیمات"
    BTN_REGISTER = "📝 ثبت‌نام"
    BTN_LOGIN = "🔐 ورود"
    BTN_BACK = "🔙 منوی اصلی"
    BTN_CANCEL = "لغو"
    BTN_LOGOUT = "🚪 خروج از حساب"
    BTN_ADMIN = "🛠 پنل مدیریت"

    main_menu = ReplyKeyboardMarkup(
        [
            [BTN_INCOME, BTN_EXPENSE],
            [BTN_REPORT, BTN_HISTORY],
            [BTN_GROUPS, BTN_SETTLEMENT],
            [BTN_ACCOUNT, BTN_SETTINGS],
            [BTN_LOGOUT],
        ], resize_keyboard=True,
    )
    admin_main_menu = ReplyKeyboardMarkup(
        [
            [BTN_INCOME, BTN_EXPENSE],
            [BTN_REPORT, BTN_HISTORY],
            [BTN_GROUPS, BTN_SETTLEMENT],
            [BTN_ACCOUNT, BTN_SETTINGS],
            [BTN_LOGOUT],
            [BTN_ADMIN],
        ], resize_keyboard=True,
    )
    auth_menu = ReplyKeyboardMarkup([[BTN_REGISTER, BTN_LOGIN]], resize_keyboard=True)
    cancel_menu = ReplyKeyboardMarkup([[BTN_CANCEL]], resize_keyboard=True)
