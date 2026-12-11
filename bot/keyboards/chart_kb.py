from aiogram.types import KeyboardButton, ReplyKeyboardMarkup

from bot.services.charts.builder import CHART_LABELS

# Map keyboard button text → ChartType key
CHART_BUTTON_MAP: dict[str, str] = {v: k for k, v in CHART_LABELS.items()}


def get_chart_type_keyboard() -> ReplyKeyboardMarkup:
    """Return a reply keyboard listing all available chart types."""
    buttons = [[KeyboardButton(text=label)] for label in CHART_LABELS.values()]
    buttons.append([KeyboardButton(text="Cancel")])
    return ReplyKeyboardMarkup(keyboard=buttons, resize_keyboard=True)
