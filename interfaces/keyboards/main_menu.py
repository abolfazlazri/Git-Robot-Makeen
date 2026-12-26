from telegram import ReplyKeyboardMarkup


class MainMenu:
    """متن دکمه‌ها و صفحه‌کلیدهای اصلی ربات."""

    BTN_INCOME = "💰 ثبت درآمد"
    BTN_EXPENSE = "💸 ثبت هزینه"
    BTN_REPORT = "📊 گزارش مالی"
    BTN_HISTORY = "📜 تاریخچه تراکنش‌ها"
    BTN_GROUPS = "👥 گروه‌های مالی"
    BTN_SETTLEMENT = "🤝 تسویه حساب"
    BTN_ACCOUNT = "👤 موجودی و اطلاعات کاربری"
    BTN_REGISTER = "📝 ثبت‌نام"
    BTN_LOGIN = "🔐 ورود"
    BTN_FORGOT_PASSWORD = "🔑 فراموشی رمز عبور"
    BTN_LOGOUT = "🚪 خروج از حساب"
    BTN_BACK = "🔙 منوی اصلی"
    BTN_CANCEL = "لغو"

    main_menu = ReplyKeyboardMarkup(
        [
            [BTN_INCOME, BTN_EXPENSE],
            [BTN_REPORT, BTN_HISTORY],
            [BTN_GROUPS, BTN_SETTLEMENT],
            [BTN_ACCOUNT],
            [BTN_LOGOUT],
        ], resize_keyboard=True,
    )
    auth_menu = ReplyKeyboardMarkup(
        [[BTN_REGISTER, BTN_LOGIN], [BTN_FORGOT_PASSWORD]], resize_keyboard=True)
    cancel_menu = ReplyKeyboardMarkup([[BTN_CANCEL]], resize_keyboard=True)
