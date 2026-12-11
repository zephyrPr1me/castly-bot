from aiogram.types import KeyboardButton, ReplyKeyboardMarkup

from bot.services.charts.builder import CHART_LABELS, ChartType
from bot.utils.i18n import translate


def get_chart_type_keyboard(language: str = "en") -> ReplyKeyboardMarkup:
    """Return a reply keyboard listing all available chart types."""
    buttons = [
        [KeyboardButton(text=translate(language, f"chart_{chart_type}"))]
        for chart_type in CHART_LABELS
    ]
    buttons.append([KeyboardButton(text=translate(language, "cancel"))])
    return ReplyKeyboardMarkup(keyboard=buttons, resize_keyboard=True)


def chart_type_for_label(label: str, language: str) -> ChartType | None:
    return next(
        (
            chart_type
            for chart_type in CHART_LABELS
            if translate(language, f"chart_{chart_type}") == label
        ),
        None,
    )
