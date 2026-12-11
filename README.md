# ⛅ Castly

A fast, async Telegram weather bot built with **aiogram v3**, **SQLAlchemy async**, and **Google Gemini AI**.

## Features

- **Weather forecasts** — fetches current conditions from [Open-Meteo](https://open-meteo.com/) (temperature, wind, weather code) with in-memory caching and exponential-backoff retries.
- **City selection** — quick-pick keyboard of popular cities plus free-text input with fuzzy matching for unknown names.
- **User profiles** — store name, city, age, and hobbies per Telegram user via inline FSM flows.
- **Weather source picker** — `/choose_source` command to select a preferred data provider.
- **Rate limiting** — per-user throttle middleware (1 req/s) and DB session middleware wired into the dispatcher.
- **Structured logging** — `loguru` with console output, rotating `app.log`, and a separate `errors.log`.
- **AI integration** — Google Gemini API key ready via `GEMINI_API_KEY` env variable.

## Project layout

```
weather-tg-bot/
├── bot/
│   ├── start.py              # entry point
│   ├── database/
│   │   └── base.py           # SQLAlchemy engine, session factory, User model
│   ├── handlers/
│   │   ├── common.py         # /start, /help, weather flow, quick-city buttons
│   │   ├── profile.py        # profile create/edit FSM
│   │   └── source_handlers.py# /choose_source flow
│   ├── keyboards/
│   │   ├── keyboard.py       # main menu
│   │   ├── city_kb.py        # popular cities + Cancel
│   │   ├── choice_kb.py      # city selection
│   │   ├── inline_profile.py # profile edit inline buttons
│   │   └── source_kb.py      # weather source picker
│   ├── middlewares/
│   │   ├── session.py        # injects async DB session into handler context
│   │   └── throttle.py       # per-user rate limiting
│   ├── services/
│   │   └── weather/
│   │       └── get_data.py   # WeatherService + WeatherReport + message formatter
│   ├── states/
│   │   ├── choice_state.py   # city/source FSM states
│   │   └── profile_state.py  # profile FSM states
│   └── utils/
│       ├── coords.json       # city → lat/lon mapping
│       └── get_coords.py     # coordinate lookup helper
├── core/
│   └── logger.py             # loguru setup + stdlib intercept handler
├── logs/
│   ├── app.log               # all log entries, rotates at 10 MB, kept 7 days
│   └── errors.log            # ERROR+ only, kept 30 days
├── db.sqlite3                # SQLite database (auto-created on first run)
├── pyproject.toml
└── .env
```

## Quick start

**Requirements:** Python 3.13+, [uv](https://github.com/astral-sh/uv) (or pip)

1. **Install dependencies:**

   ```bash
   uv sync
   # or: python -m venv .venv && source .venv/bin/activate && pip install -e .
   ```

2. **Configure environment variables** (create a `.env` file or export them):

   ```env
   BOT_TOKEN=<your-telegram-bot-token>
   GEMINI_API_KEY=<your-google-gemini-api-key>   # optional, for AI features
   ```

3. **Run the bot:**

   ```bash
   python bot/start.py
   ```

   The SQLite database and log files are created automatically on first run.

## Commands

| Command | Description |
|---|---|
| `/start` | Show the main menu |
| `/help` | List available commands |
| `/choose_source` | Pick a preferred weather data source |

## Stack

| Library | Purpose |
|---|---|
| `aiogram` 3.x | Telegram Bot API framework |
| `SQLAlchemy` + `aiosqlite` | Async ORM and SQLite driver |
| `httpx` | Async HTTP client for Open-Meteo requests |
| `loguru` | Structured logging |
| `google-genai` | Google Gemini AI client |
| `python-dotenv` | `.env` file loading |
| `ruff` | Linting and formatting |

## License

MIT
