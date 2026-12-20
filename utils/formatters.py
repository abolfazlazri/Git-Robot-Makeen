class Formatters:
    """ساخت متن پیام‌ها (مبلغ، تراکنش، گزارش)."""

    @staticmethod
    def money(amount: int) -> str:
        return f"{amount:,} تومان"

    @staticmethod
    def transaction_line(item) -> str:
        line = (
            f"{item.transaction_type} | {Formatters.money(item.amount)} | "
            f"{item.category_name} | {item.created_at:%Y-%m-%d}"
        )
        if item.description:
            line += f" | {item.description}"
        return line

    @staticmethod
    def category_lines(rows, total: int) -> str:
        """هر دسته در یک خط: مبلغ، درصد از کل و تعداد تراکنش."""

        return "\n".join(
            f"• {name}: {Formatters.money(amount)} ({round(amount * 100 / total)}٪ | {count} تراکنش)"
            for name, amount, count in rows
        )

    @staticmethod
    def report(title: str, report: dict, balance: int) -> str:
        if report["count"] == 0:
            return f"گزارش {title}:\nدر این بازه تراکنشی ثبت نشده است."

        text = (
            f"📊 گزارش {title}\n"
            f"تعداد تراکنش‌ها: {report['count']}\n"
            f"مجموع درآمد: {Formatters.money(report['income'])}\n"
            f"مجموع هزینه: {Formatters.money(report['expense'])}\n"
            f"خالص: {Formatters.money(report['income'] - report['expense'])}\n"
            f"موجودی فعلی: {Formatters.money(balance)}"
        )

        if report["income_categories"]:
            text += "\n\n💰 درآمد به تفکیک دسته:\n" + Formatters.category_lines(
                report["income_categories"], report["income"])

        if report["expense_categories"]:
            text += "\n\n💸 هزینه به تفکیک دسته:\n" + Formatters.category_lines(
                report["expense_categories"], report["expense"])

        return text
