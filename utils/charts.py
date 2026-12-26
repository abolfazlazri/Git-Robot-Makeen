import logging
import re
from io import BytesIO

from matplotlib.figure import Figure
from matplotlib.font_manager import FontProperties

from config.settings import CHART_FONT_PATH
from utils.formatters import Formatters

logger = logging.getLogger(__name__)


class Charts:
    """ساخت تصویر نمودار؛ فونت از CHART_FONT_PATH (فایل config/settings.py) خوانده می‌شود.

    ماتپلات‌لیب ۳.۱۱ به بعد خودش حروف فارسی را به هم می‌چسباند و راست‌به‌چپ می‌چیند؛
    پس متن فارسی همان‌طور که هست داده می‌شود (reshaper و bidi لازم نیست).
    """

    COLORS = [
        "#4C78A8", "#F58518", "#54A24B", "#E45756", "#B279A2",
        "#72B7B2", "#EECA3B", "#9D755D", "#BAB0AC", "#FF9DA6",
    ]

    # فونت‌ها گلیف ایموجی ندارند و به‌جایش مربع خالی نشان می‌دهند؛ پس از برچسب‌ها حذف می‌شوند.
    EMOJI = re.compile("[\U0001F000-\U0001FAFF\u2600-\u27BF\uFE0F\u200D]")

    font_warned = False

    @classmethod
    def clean_label(cls, name: str) -> str:
        """نام دسته بدون ایموجی (مثلاً «🍔 خوراک» ← «خوراک»)."""

        return cls.EMOJI.sub("", name).strip()

    @classmethod
    def get_font(cls, size: int) -> FontProperties:
        """فونت کاربر؛ اگر فایلش پیدا نشد، فونت پیش‌فرض (و فقط یک بار هشدار)."""

        if CHART_FONT_PATH.is_file():
            return FontProperties(fname=str(CHART_FONT_PATH), size=size)

        if not cls.font_warned:
            logger.warning("فونت نمودار پیدا نشد (%s)؛ فونت پیش‌فرض استفاده می‌شود.", CHART_FONT_PATH)
            cls.font_warned = True
        return FontProperties(size=size)

    @classmethod
    def draw_pie(cls, axes, title: str, rows: list) -> None:
        """یک نمودار دایره‌ای: درصد روی هر تکه و نام و مبلغ دسته در راهنما.

        rows: [(نام دسته، مجموع، تعداد)]
        """

        values = [row[1] for row in rows]
        total = sum(values)

        wedges, _, percent_texts = axes.pie(
            values,
            colors=cls.COLORS[:len(values)],
            startangle=90,
            counterclock=False,
            autopct=lambda percent: f"{percent:.0f}%" if percent >= 4 else "",
            pctdistance=0.72,
            wedgeprops={"edgecolor": "white", "linewidth": 2},
        )

        for text in percent_texts:
            text.set_fontproperties(cls.get_font(14))
            text.set_color("white")

        legend_labels = [
            f"{cls.clean_label(name)}: {Formatters.money(amount)}" for name, amount, _ in rows
        ]
        axes.legend(
            wedges, legend_labels,
            loc="upper center", bbox_to_anchor=(0.5, 0.02),
            prop=cls.get_font(12), frameon=False,
        )
        axes.set_title(f"{title} ({Formatters.money(total)})",
                       fontproperties=cls.get_font(16), pad=14)

    @classmethod
    def category_pie(cls, report: dict) -> BytesIO | None:
        """نمودار درصد هر دسته (درآمد و هزینه کنار هم) به صورت تصویر PNG.

        report همان خروجی AccountService.get_report است. اگر داده‌ای نباشد None برمی‌گرداند.
        """

        sections = [
            ("درآمد", report["income_categories"]),
            ("هزینه", report["expense_categories"]),
        ]
        sections = [(title, rows) for title, rows in sections if rows]

        if not sections:
            return None

        # از Figure مستقیم استفاده می‌شود (نه pyplot) تا در سرور و thread امن باشد.
        figure = Figure(figsize=(6.5 * len(sections), 7), dpi=130)
        for index, (title, rows) in enumerate(sections, start=1):
            cls.draw_pie(figure.add_subplot(1, len(sections), index), title, rows)

        image = BytesIO()
        # bbox_inches="tight" تصویر را دور عنوان و راهنما برش می‌دهد تا چیزی بریده نشود.
        figure.savefig(image, format="png", facecolor="white", bbox_inches="tight", pad_inches=0.3)
        image.seek(0)
        return image
