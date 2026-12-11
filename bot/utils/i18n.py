from __future__ import annotations

from typing import Literal

Language = Literal["en", "ru", "uz"]
DEFAULT_LANGUAGE: Language = "en"
SUPPORTED_LANGUAGES: tuple[Language, ...] = ("en", "ru", "uz")

LANGUAGE_NAMES: dict[Language, str] = {
    "en": "English",
    "ru": "Русский",
    "uz": "O‘zbekcha",
}

TRANSLATIONS: dict[Language, dict[str, str]] = {
    "en": {
        "menu_weather": "🌤️ Get weather",
        "menu_charts": "📈 Charts",
        "menu_profile": "👤 Profile",
        "menu_language": "🌐 Language",
        "welcome": "Hello! I'm a weather bot.",
        "weather_prompt": "Choose a city from the list or type its name in English:",
        "enter_city": "Please enter a city name.",
        "enter_city_example": "Enter the city name in English (e.g. London):",
        "other_city": "Other city",
        "cancel": "Cancel",
        "cancelled": "Cancelled.",
        "city_not_found_suggestions": (
            "City '{city}' not found. Did you mean: {suggestions}?\n"
            "Please enter the exact name or choose from the list."
        ),
        "city_not_found": "City '{city}' not found. Please try a different name.",
        "chart_city_not_found": "City '{city}' not found. Try a different name.",
        "coordinates_not_found": "Coordinates for this city were not found.",
        "weather_failed": "Failed to retrieve weather data. Please try again later.",
        "weather_report": "📊 Weather Report",
        "temperature": "Temperature",
        "condition": "Condition",
        "wind": "Wind",
        "time_utc": "Time (UTC)",
        "condition_clear": "Clear ☀️",
        "condition_mainly_clear": "Mainly clear 🌤",
        "condition_partly_cloudy": "Partly cloudy ⛅️",
        "condition_overcast": "Overcast ☁️",
        "condition_fog": "Fog 🌫",
        "condition_rime_fog": "Depositing rime fog ❄️",
        "condition_drizzle": "Light drizzle 🌧",
        "condition_rain": "Light rain 🌦",
        "condition_snow": "Light snowfall 🌨",
        "condition_thunderstorm": "Thunderstorm ⛈",
        "condition_unknown": "Code {code}",
        "chart_choose": "📍 <b>{city}</b>\n\nWhich chart would you like to see?",
        "chart_invalid": "Please choose one of the options from the keyboard.",
        "chart_progress": "⏳ Fetching forecast and rendering chart…",
        "chart_forecast_failed": (
            "Failed to retrieve forecast data. Please try again later."
        ),
        "chart_render_failed": "Failed to render the chart. Please try again later.",
        "chart_caption": "📊 {chart} — <b>{city}</b> (7-day forecast)",
        "chart_temperature_hourly": "🌡 Hourly temperature",
        "chart_temperature_daily": "📅 Daily temperature",
        "chart_precipitation": "🌧 Precipitation",
        "chart_wind": "💨 Wind speed",
        "chart_overview": "📊 Full overview",
        "plot_title_hourly": "🌡 Hourly Temperature — {city}",
        "plot_title_daily": "🌡 Daily Temperature — {city}",
        "plot_title_precipitation": "🌧 Daily Precipitation — {city}",
        "plot_title_wind": "💨 Hourly Wind Speed — {city}",
        "plot_title_overview": "📊 7-Day Weather Overview — {city}",
        "panel_hourly_temperature": "Hourly Temperature (°C)",
        "panel_daily_range": "Daily Temp Range (°C)",
        "panel_daily_precipitation": "Daily Precipitation (mm)",
        "panel_hourly_wind": "Hourly Wind Speed (km/h)",
        "panel_daily_max_wind": "Daily Max Wind Speed (km/h)",
        "panel_hourly_precipitation": "Hourly Precipitation (mm)",
        "series_temperature": "Temperature (°C)",
        "series_max": "Max",
        "series_min": "Min",
        "series_precipitation": "Precipitation (mm)",
        "series_wind": "Wind speed (km/h)",
        "series_max_wind": "Max wind",
        "series_hourly_precipitation": "Hourly precipitation",
        "max_label": "Max",
        "min_label": "Min",
        "source_prompt": "Choose a weather data source:",
        "source_other": "Other (placeholder)",
        "source_cancelled": "Cancelled",
        "source_selected": "Source selected: {source}",
        "profile_title": "📋 Your profile",
        "profile_name": "Name",
        "profile_city": "City",
        "profile_hobbies": "Hobbies",
        "profile_age": "Age",
        "profile_edit_hint": "To edit your profile, use /edit_profile",
        "profile_create_prompt": (
            "You don't have a profile yet. Let's create one!\n"
            "What is your name?"
        ),
        "profile_edit_prompt": "Let's edit your profile. What is your new name?",
        "profile_no_profile": (
            "You don't have a profile yet. Use the Profile button to create one."
        ),
        "profile_prompt_city": "Thanks! Now tell me your city:",
        "profile_prompt_hobbies": "Great! What are your hobbies?",
        "profile_prompt_age": "Finally, how old are you? (enter a number)",
        "profile_invalid_age": "Please enter a valid number for your age.",
        "profile_saved": "✅ Profile saved!",
        "profile_cancelled": "Profile setup cancelled.",
        "profile_edit_button": "Edit Profile",
        "language_prompt": "Choose your language:",
        "language_invalid": "This language option is no longer available.",
        "language_saved": "Language set to {language_name}.",
        "language_command": (
            "Commands:\n/start - show the main menu\n/help - show this message\n"
            "/language - change the language\n/chart - show weather charts"
        ),
        "throttled": "Please avoid spamming — try again in a few seconds.",
    },
    "ru": {
        "menu_weather": "🌤️ Погода",
        "menu_charts": "📈 Графики",
        "menu_profile": "👤 Профиль",
        "menu_language": "🌐 Язык",
        "welcome": "Здравствуйте! Я бот прогноза погоды.",
        "weather_prompt": (
            "Выберите город из списка или введите его название на английском:"
        ),
        "enter_city": "Введите название города.",
        "enter_city_example": (
            "Введите название города на английском (например, London):"
        ),
        "other_city": "Другой город",
        "cancel": "Отмена",
        "cancelled": "Отменено.",
        "city_not_found_suggestions": (
            "Город «{city}» не найден. Возможно, вы имели в виду: {suggestions}?\n"
            "Введите точное название или выберите город из списка."
        ),
        "city_not_found": "Город «{city}» не найден. Попробуйте другое название.",
        "chart_city_not_found": "Город «{city}» не найден. Попробуйте другое название.",
        "coordinates_not_found": "Координаты этого города не найдены.",
        "weather_failed": "Не удалось получить данные о погоде. Попробуйте позже.",
        "weather_report": "📊 Прогноз погоды",
        "temperature": "Температура",
        "condition": "Условия",
        "wind": "Ветер",
        "time_utc": "Время (UTC)",
        "condition_clear": "Ясно ☀️",
        "condition_mainly_clear": "Преимущественно ясно 🌤",
        "condition_partly_cloudy": "Переменная облачность ⛅️",
        "condition_overcast": "Пасмурно ☁️",
        "condition_fog": "Туман 🌫",
        "condition_rime_fog": "Изморозевый туман ❄️",
        "condition_drizzle": "Морось 🌧",
        "condition_rain": "Небольшой дождь 🌦",
        "condition_snow": "Небольшой снег 🌨",
        "condition_thunderstorm": "Гроза ⛈",
        "condition_unknown": "Код {code}",
        "chart_choose": "📍 <b>{city}</b>\n\nКакой график показать?",
        "chart_invalid": "Выберите один из вариантов на клавиатуре.",
        "chart_progress": "⏳ Получаю прогноз и строю график…",
        "chart_forecast_failed": "Не удалось получить прогноз. Попробуйте позже.",
        "chart_render_failed": "Не удалось построить график. Попробуйте позже.",
        "chart_caption": "📊 {chart} — <b>{city}</b> (прогноз на 7 дней)",
        "chart_temperature_hourly": "🌡 Почасовая температура",
        "chart_temperature_daily": "📅 Температура по дням",
        "chart_precipitation": "🌧 Осадки",
        "chart_wind": "💨 Скорость ветра",
        "chart_overview": "📊 Полный обзор",
        "plot_title_hourly": "🌡 Почасовая температура — {city}",
        "plot_title_daily": "🌡 Температура по дням — {city}",
        "plot_title_precipitation": "🌧 Осадки по дням — {city}",
        "plot_title_wind": "💨 Скорость ветра по часам — {city}",
        "plot_title_overview": "📊 Погода на 7 дней — {city}",
        "panel_hourly_temperature": "Температура по часам (°C)",
        "panel_daily_range": "Диапазон температуры по дням (°C)",
        "panel_daily_precipitation": "Осадки по дням (мм)",
        "panel_hourly_wind": "Скорость ветра по часам (км/ч)",
        "panel_daily_max_wind": "Максимальная скорость ветра по дням (км/ч)",
        "panel_hourly_precipitation": "Осадки по часам (мм)",
        "series_temperature": "Температура (°C)",
        "series_max": "Макс.",
        "series_min": "Мин.",
        "series_precipitation": "Осадки (мм)",
        "series_wind": "Скорость ветра (км/ч)",
        "series_max_wind": "Макс. скорость ветра",
        "series_hourly_precipitation": "Осадки по часам",
        "max_label": "Макс.",
        "min_label": "Мин.",
        "source_prompt": "Выберите источник данных о погоде:",
        "source_other": "Другой (заглушка)",
        "source_cancelled": "Отменено",
        "source_selected": "Выбран источник: {source}",
        "profile_title": "📋 Ваш профиль",
        "profile_name": "Имя",
        "profile_city": "Город",
        "profile_hobbies": "Увлечения",
        "profile_age": "Возраст",
        "profile_edit_hint": "Для редактирования профиля используйте /edit_profile",
        "profile_create_prompt": (
            "У вас ещё нет профиля. Давайте создадим его!\nКак вас зовут?"
        ),
        "profile_edit_prompt": "Изменение профиля. Как вас зовут?",
        "profile_no_profile": "Профиля пока нет. Нажмите «Профиль», чтобы создать его.",
        "profile_prompt_city": "Спасибо! В каком городе вы живёте?",
        "profile_prompt_hobbies": "Отлично! Какие у вас увлечения?",
        "profile_prompt_age": "Сколько вам лет? Введите число.",
        "profile_invalid_age": "Введите корректный возраст числом.",
        "profile_saved": "✅ Профиль сохранён!",
        "profile_cancelled": "Создание профиля отменено.",
        "profile_edit_button": "Изменить профиль",
        "language_prompt": "Выберите язык:",
        "language_invalid": "Этот вариант языка больше недоступен.",
        "language_saved": "Язык изменён на {language_name}.",
        "language_command": (
            "Команды:\n/start — главное меню\n/help — эта справка\n"
            "/language — сменить язык\n/chart — графики погоды"
        ),
        "throttled": (
            "Не отправляйте сообщения слишком часто — попробуйте через "
            "несколько секунд."
        ),
    },
    "uz": {
        "menu_weather": "🌤️ Ob-havo",
        "menu_charts": "📈 Grafiklar",
        "menu_profile": "👤 Profil",
        "menu_language": "🌐 Til",
        "welcome": "Assalomu alaykum! Men ob-havo botiman.",
        "weather_prompt": (
            "Shaharni ro‘yxatdan tanlang yoki nomini ingliz tilida kiriting:"
        ),
        "enter_city": "Shahar nomini kiriting.",
        "enter_city_example": "Shahar nomini ingliz tilida kiriting (masalan, London):",
        "other_city": "Boshqa shahar",
        "cancel": "Bekor qilish",
        "cancelled": "Bekor qilindi.",
        "city_not_found_suggestions": (
            "“{city}” shahri topilmadi. Balki quyidagilardan birini nazarda "
            "tutgandirsiz: {suggestions}?\nAniq nomni kiriting yoki ro‘yxatdan tanlang."
        ),
        "city_not_found": "“{city}” shahri topilmadi. Boshqa nom bilan urinib ko‘ring.",
        "chart_city_not_found": (
            "“{city}” shahri topilmadi. Boshqa nom bilan urinib ko‘ring."
        ),
        "coordinates_not_found": "Bu shahar koordinatalari topilmadi.",
        "weather_failed": (
            "Ob-havo ma’lumotlarini olib bo‘lmadi. Keyinroq urinib ko‘ring."
        ),
        "weather_report": "📊 Ob-havo ma’lumoti",
        "temperature": "Harorat",
        "condition": "Ob-havo",
        "wind": "Shamol",
        "time_utc": "Vaqt (UTC)",
        "condition_clear": "Ochiq ☀️",
        "condition_mainly_clear": "Asosan ochiq 🌤",
        "condition_partly_cloudy": "Qisman bulutli ⛅️",
        "condition_overcast": "Bulutli ☁️",
        "condition_fog": "Tuman 🌫",
        "condition_rime_fog": "Qirovli tuman ❄️",
        "condition_drizzle": "Mayda yomg‘ir 🌧",
        "condition_rain": "Yengil yomg‘ir 🌦",
        "condition_snow": "Yengil qor 🌨",
        "condition_thunderstorm": "Momaqaldiroq ⛈",
        "condition_unknown": "Kod {code}",
        "chart_choose": "📍 <b>{city}</b>\n\nQaysi grafikni ko‘rmoqchisiz?",
        "chart_invalid": "Klaviaturadagi variantlardan birini tanlang.",
        "chart_progress": "⏳ Prognoz olinmoqda va grafik tayyorlanmoqda…",
        "chart_forecast_failed": "Prognozni olib bo‘lmadi. Keyinroq urinib ko‘ring.",
        "chart_render_failed": "Grafikni yaratib bo‘lmadi. Keyinroq urinib ko‘ring.",
        "chart_caption": "📊 {chart} — <b>{city}</b> (7 kunlik prognoz)",
        "chart_temperature_hourly": "🌡 Soatlik harorat",
        "chart_temperature_daily": "📅 Kunlik harorat",
        "chart_precipitation": "🌧 Yog‘ingarchilik",
        "chart_wind": "💨 Shamol tezligi",
        "chart_overview": "📊 To‘liq ob-havo",
        "plot_title_hourly": "🌡 Soatlik harorat — {city}",
        "plot_title_daily": "🌡 Kunlik harorat — {city}",
        "plot_title_precipitation": "🌧 Kunlik yog‘ingarchilik — {city}",
        "plot_title_wind": "💨 Soatlik shamol tezligi — {city}",
        "plot_title_overview": "📊 7 kunlik ob-havo — {city}",
        "panel_hourly_temperature": "Soatlik harorat (°C)",
        "panel_daily_range": "Kunlik harorat oralig‘i (°C)",
        "panel_daily_precipitation": "Kunlik yog‘ingarchilik (mm)",
        "panel_hourly_wind": "Soatlik shamol tezligi (km/soat)",
        "panel_daily_max_wind": "Kunlik eng yuqori shamol tezligi (km/soat)",
        "panel_hourly_precipitation": "Soatlik yog‘ingarchilik (mm)",
        "series_temperature": "Harorat (°C)",
        "series_max": "Maks.",
        "series_min": "Min.",
        "series_precipitation": "Yog‘ingarchilik (mm)",
        "series_wind": "Shamol tezligi (km/soat)",
        "series_max_wind": "Eng yuqori shamol tezligi",
        "series_hourly_precipitation": "Soatlik yog‘ingarchilik",
        "max_label": "Maks.",
        "min_label": "Min.",
        "source_prompt": "Ob-havo ma’lumotlari manbasini tanlang:",
        "source_other": "Boshqa (namuna)",
        "source_cancelled": "Bekor qilindi",
        "source_selected": "Tanlangan manba: {source}",
        "profile_title": "📋 Profilingiz",
        "profile_name": "Ism",
        "profile_city": "Shahar",
        "profile_hobbies": "Qiziqishlar",
        "profile_age": "Yosh",
        "profile_edit_hint": (
            "Profilni tahrirlash uchun /edit_profile buyrug‘idan foydalaning"
        ),
        "profile_create_prompt": (
            "Hali profilingiz yo‘q. Keling, yaratamiz!\nIsmingiz nima?"
        ),
        "profile_edit_prompt": "Profilni tahrirlash. Yangi ismingiz nima?",
        "profile_no_profile": (
            "Profilingiz hali yo‘q. Yaratish uchun “Profil” tugmasini bosing."
        ),
        "profile_prompt_city": "Rahmat! Qaysi shaharda yashaysiz?",
        "profile_prompt_hobbies": "Ajoyib! Qiziqishlaringiz qanday?",
        "profile_prompt_age": "Yoshingiz nechada? Raqam kiriting.",
        "profile_invalid_age": "Yoshingizni to‘g‘ri raqam bilan kiriting.",
        "profile_saved": "✅ Profil saqlandi!",
        "profile_cancelled": "Profil yaratish bekor qilindi.",
        "profile_edit_button": "Profilni tahrirlash",
        "language_prompt": "Tilni tanlang:",
        "language_invalid": "Bu til varianti endi mavjud emas.",
        "language_saved": "Til {language_name} qilib o‘rnatildi.",
        "language_command": (
            "Buyruqlar:\n/start — asosiy menyu\n/help — ushbu yordam\n"
            "/language — tilni o‘zgartirish\n/chart — ob-havo grafiklari"
        ),
        "throttled": (
            "Juda tez-tez xabar yubormang — bir necha soniyadan keyin "
            "urinib ko‘ring."
        ),
    },
}


def translate(language: str, key: str, **values: str) -> str:
    """Return a localized message, raising if a message key is missing."""
    messages = TRANSLATIONS.get(language, TRANSLATIONS[DEFAULT_LANGUAGE])
    return messages[key].format(**values)


def localized_labels(key: str) -> set[str]:
    """Return a message's button labels in every supported language."""
    return {translate(language, key) for language in SUPPORTED_LANGUAGES}
