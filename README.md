# ⛅ Castly

A fast, async Telegram weather bot built with **aiogram v3**, **SQLAlchemy async**, and **Google Gemini AI**.

## Features

- **Current weather** — fetches current conditions from [Open-Meteo](https://open-meteo.com/) (temperature, wind, weather code) with in-memory caching and exponential-backoff retries.
- **Weather charts** — 7-day forecast charts rendered as PNG images and sent directly in chat. Five chart types available:
  - 🌡 Hourly temperature (line + fill, 168 data points)
  - 📅 Daily temperature range (grouped min/max bars)
  - 🌧 Daily precipitation (bar chart)
  - 💨 Hourly wind speed (line + fill)
  - 📊 Full overview (six panels with hourly/daily temperature, precipitation, and wind)
- **Languages** — choose English (default), Russian, or Uzbek from the main menu or `/language`; the preference is saved per Telegram user.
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
│   │   ├── charts.py         # /chart command + chart FSM (city → chart type → PNG)
│   │   ├── language.py       # language picker and preference updates
│   │   ├── profile.py        # profile create/edit FSM
│   │   └── source_handlers.py# /choose_source flow
│   ├── keyboards/
│   │   ├── keyboard.py       # main menu
│   │   ├── city_kb.py        # popular cities + Cancel
│   │   ├── choice_kb.py      # city selection
│   │   ├── chart_kb.py       # chart type picker (5 options)
│   │   ├── inline_profile.py # profile edit inline buttons
│   │   └── source_kb.py      # weather source picker
│   ├── middlewares/
│   │   ├── language.py       # loads the user's saved language per update
│   │   ├── session.py        # injects async DB session into handler context
│   │   └── throttle.py       # per-user rate limiting
│   ├── services/
│   │   ├── language.py       # persistent per-user language preferences
│   │   ├── charts/
│   │   │   └── builder.py    # Plotly figure builders + kaleido async PNG export
│   │   └── weather/
│   │       ├── forecast.py   # 7-day hourly+daily forecast fetcher with TTL cache
│   │       └── get_data.py   # WeatherService + WeatherReport + message formatter
│   ├── states/
│   │   ├── chart_state.py    # ChartState FSM (choosing_city, choosing_chart)
│   │   ├── choice_state.py   # city/source FSM states
│   │   └── profile_state.py  # profile FSM states
│   └── utils/
│       ├── coords.json       # city → lat/lon mapping
│       ├── get_coords.py     # coordinate lookup helper
│       └── i18n.py           # English, Russian, and Uzbek messages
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
| `/chart` | Open the chart flow (also available via the **📈 Charts** button) |
| `/language` | Choose English, Russian, or Uzbek |
| `/choose_source` | Pick a preferred weather data source |

## Stack

| Library | Purpose |
|---|---|
| `aiogram` 3.x | Telegram Bot API framework |
| `SQLAlchemy` + `aiosqlite` | Async ORM and SQLite driver |
| `httpx` | Async HTTP client for Open-Meteo requests |
| `plotly` | Chart figure construction |
| `kaleido` ≥ 1.5 | Async PNG export of Plotly figures (Chrome-based) |
| `loguru` | Structured logging |
| `google-genai` | Google Gemini AI client |
| `python-dotenv` | `.env` file loading |
| `ruff` | Linting and formatting |

### Chart rendering notes

Kaleido ≥ 1.5 uses a headless Chrome process to export charts. On first setup run:

```bash
python3 -c "import asyncio, kaleido; asyncio.run(kaleido.get_chrome())"
```

or use the CLI shortcut:

```bash
plotly_get_chrome
```

Chrome is downloaded once and reused for all subsequent exports. The export itself (`kaleido.calc_fig`) is a native async coroutine and runs safely inside the aiogram event loop without blocking it.

## License

MIT
