"""Build Plotly weather charts and export them as PNG bytes via kaleido."""
from __future__ import annotations

from datetime import datetime
from typing import Literal

import kaleido
import plotly.graph_objects as go
from plotly.subplots import make_subplots

from bot.services.weather.forecast import DailyForecast, HourlyForecast
from bot.utils.i18n import translate

# Chart type literal used across the bot
ChartType = Literal[
    "temperature_hourly",
    "temperature_daily",
    "precipitation",
    "wind",
    "overview",
]

# Shared export options passed to kaleido
_EXPORT_OPTS: dict = {"format": "png", "width": 900, "height": 500}
_EXPORT_OPTS_WIDE: dict = {"format": "png", "width": 1000, "height": 900}

# Dark theme palette
_BG = "#1a1a2e"
_PAPER = "#16213e"
_GRID = "#2a2a4a"
_TEXT = "#e0e0e0"
_BLUE = "#4fc3f7"
_ORANGE = "#ff8a65"
_GREEN = "#a5d6a7"
_PURPLE = "#ce93d8"
_RED = "#ef9a9a"


def _base_layout(title: str, wide: bool = False) -> dict:
    """Return a shared dark-theme layout dict."""
    height = 650 if wide else 500
    return dict(
        title=dict(text=title, font=dict(color=_TEXT, size=16)),
        paper_bgcolor=_BG,
        plot_bgcolor=_PAPER,
        font=dict(color=_TEXT),
        height=height,
        margin=dict(l=60, r=40, t=60, b=60),
        xaxis=dict(gridcolor=_GRID, zerolinecolor=_GRID),
        yaxis=dict(gridcolor=_GRID, zerolinecolor=_GRID),
        legend=dict(bgcolor=_BG, bordercolor=_GRID, borderwidth=1),
    )


def _fmt_hour(iso: str) -> str:
    """Convert '2024-06-01T14:00' → 'Jun 01 14:00'."""
    dt = datetime.fromisoformat(iso)
    return dt.strftime("%b %d %H:%M")


def _fmt_date(iso: str) -> str:
    """Convert '2024-06-01' → 'Jun 01'."""
    dt = datetime.strptime(iso, "%Y-%m-%d")
    return dt.strftime("%b %d")


# ---------------------------------------------------------------------------
# Individual chart builders
# ---------------------------------------------------------------------------


def _build_temperature_hourly(
    hourly: HourlyForecast, city: str, language: str
) -> go.Figure:
    labels = [_fmt_hour(t) for t in hourly.times]
    fig = go.Figure()
    fig.add_trace(
        go.Scatter(
            x=labels,
            y=hourly.temperature,
            name=translate(language, "series_temperature"),
            line=dict(color=_ORANGE, width=2),
            fill="tozeroy",
            fillcolor="rgba(255,138,101,0.15)",
            hovertemplate="%{x}<br>%{y:.1f}°C<extra></extra>",
        )
    )
    layout = _base_layout(translate(language, "plot_title_hourly", city=city))
    layout["yaxis"]["title"] = "°C"
    # Show every 24th label (once per day) to avoid crowding
    tick_step = 24
    layout["xaxis"].update(
        tickvals=labels[::tick_step],
        ticktext=[labels[i] for i in range(0, len(labels), tick_step)],
        tickangle=-30,
    )
    fig.update_layout(**layout)
    return fig


def _build_temperature_daily(
    daily: DailyForecast, city: str, language: str
) -> go.Figure:
    labels = [_fmt_date(d) for d in daily.dates]
    fig = go.Figure()
    fig.add_trace(
        go.Bar(
            x=labels,
            y=daily.temp_max,
            name=translate(language, "series_max"),
            marker_color=_ORANGE,
            hovertemplate=(
                f"%{{x}}<br>{translate(language, 'max_label')}: "
                "%{y:.1f}°C<extra></extra>"
            ),
        )
    )
    fig.add_trace(
        go.Bar(
            x=labels,
            y=daily.temp_min,
            name=translate(language, "series_min"),
            marker_color=_BLUE,
            hovertemplate=(
                f"%{{x}}<br>{translate(language, 'min_label')}: "
                "%{y:.1f}°C<extra></extra>"
            ),
        )
    )
    layout = _base_layout(translate(language, "plot_title_daily", city=city))
    layout["yaxis"]["title"] = "°C"
    layout["barmode"] = "group"
    fig.update_layout(**layout)
    return fig


def _build_precipitation(
    daily: DailyForecast, city: str, language: str
) -> go.Figure:
    labels = [_fmt_date(d) for d in daily.dates]
    fig = go.Figure()
    fig.add_trace(
        go.Bar(
            x=labels,
            y=daily.precipitation,
            name=translate(language, "series_precipitation"),
            marker_color=_BLUE,
            hovertemplate="%{x}<br>%{y:.1f} mm<extra></extra>",
        )
    )
    layout = _base_layout(
        translate(language, "plot_title_precipitation", city=city)
    )
    layout["yaxis"]["title"] = "mm"
    fig.update_layout(**layout)
    return fig


def _build_wind(hourly: HourlyForecast, city: str, language: str) -> go.Figure:
    labels = [_fmt_hour(t) for t in hourly.times]
    fig = go.Figure()
    fig.add_trace(
        go.Scatter(
            x=labels,
            y=hourly.windspeed,
            name=translate(language, "series_wind"),
            line=dict(color=_GREEN, width=2),
            fill="tozeroy",
            fillcolor="rgba(165,214,167,0.15)",
            hovertemplate="%{x}<br>%{y:.1f} km/h<extra></extra>",
        )
    )
    layout = _base_layout(translate(language, "plot_title_wind", city=city))
    layout["yaxis"]["title"] = "km/h"
    tick_step = 24
    layout["xaxis"].update(
        tickvals=labels[::tick_step],
        ticktext=[labels[i] for i in range(0, len(labels), tick_step)],
        tickangle=-30,
    )
    fig.update_layout(**layout)
    return fig


def _build_overview(
    hourly: HourlyForecast, daily: DailyForecast, city: str, language: str
) -> go.Figure:
    """6-panel overview of hourly and daily weather variables."""
    h_labels = [_fmt_hour(t) for t in hourly.times]
    d_labels = [_fmt_date(d) for d in daily.dates]
    tick_step = 24

    fig = make_subplots(
        rows=3,
        cols=2,
        subplot_titles=(
            translate(language, "panel_hourly_temperature"),
            translate(language, "panel_daily_range"),
            translate(language, "panel_daily_precipitation"),
            translate(language, "panel_hourly_wind"),
            translate(language, "panel_daily_max_wind"),
            translate(language, "panel_hourly_precipitation"),
        ),
        vertical_spacing=0.10,
        horizontal_spacing=0.10,
    )

    # Hourly temperature
    fig.add_trace(
        go.Scatter(
            x=h_labels,
            y=hourly.temperature,
            name=translate(language, "series_temperature"),
            line=dict(color=_ORANGE, width=1.5),
            showlegend=False,
            hovertemplate="%{x}<br>%{y:.1f}°C<extra></extra>",
        ),
        row=1, col=1,
    )

    # Daily temp range (max/min bars)
    fig.add_trace(
        go.Bar(
            x=d_labels,
            y=daily.temp_max,
            name=translate(language, "series_max"),
            marker_color=_ORANGE,
            showlegend=False,
            hovertemplate=(
                f"%{{x}}<br>{translate(language, 'max_label')} "
                "%{y:.1f}°C<extra></extra>"
            ),
        ),
        row=1, col=2,
    )
    fig.add_trace(
        go.Bar(
            x=d_labels,
            y=daily.temp_min,
            name=translate(language, "series_min"),
            marker_color=_BLUE,
            showlegend=False,
            hovertemplate=(
                f"%{{x}}<br>{translate(language, 'min_label')} "
                "%{y:.1f}°C<extra></extra>"
            ),
        ),
        row=1, col=2,
    )

    # Precipitation
    fig.add_trace(
        go.Bar(
            x=d_labels,
            y=daily.precipitation,
            name=translate(language, "series_precipitation"),
            marker_color=_BLUE,
            showlegend=False,
            hovertemplate="%{x}<br>%{y:.1f} mm<extra></extra>",
        ),
        row=2, col=1,
    )

    # Wind
    fig.add_trace(
        go.Scatter(
            x=h_labels,
            y=hourly.windspeed,
            name=translate(language, "series_wind"),
            line=dict(color=_GREEN, width=1.5),
            showlegend=False,
            hovertemplate="%{x}<br>%{y:.1f} km/h<extra></extra>",
        ),
        row=2, col=2,
    )

    # Daily maximum wind speed
    fig.add_trace(
        go.Bar(
            x=d_labels,
            y=daily.windspeed_max,
            name=translate(language, "series_max_wind"),
            marker_color=_GREEN,
            showlegend=False,
            hovertemplate=(
                f"%{{x}}<br>{translate(language, 'series_max_wind')}: "
                "%{y:.1f} km/h<extra></extra>"
            ),
        ),
        row=3, col=1,
    )

    # Hourly precipitation
    fig.add_trace(
        go.Bar(
            x=h_labels,
            y=hourly.precipitation,
            name=translate(language, "series_hourly_precipitation"),
            marker_color=_BLUE,
            opacity=0.75,
            showlegend=False,
            hovertemplate="%{x}<br>%{y:.1f} mm<extra></extra>",
        ),
        row=3, col=2,
    )

    for row, col, title in (
        (1, 1, "°C"),
        (1, 2, "°C"),
        (2, 1, "mm"),
        (2, 2, "km/h"),
        (3, 1, "km/h"),
        (3, 2, "mm"),
    ):
        fig.update_yaxes(title_text=title, row=row, col=col)

    fig.update_layout(
        title=dict(
            text=translate(language, "plot_title_overview", city=city),
            font=dict(color=_TEXT, size=15),
        ),
        paper_bgcolor=_BG,
        plot_bgcolor=_PAPER,
        font=dict(color=_TEXT),
        height=900,
        width=1000,
        margin=dict(l=55, r=30, t=70, b=55),
        barmode="group",
    )

    # Apply dark grid to all axes
    for axis in (
        "xaxis", "yaxis", "xaxis2", "yaxis2", "xaxis3", "yaxis3",
        "xaxis4", "yaxis4", "xaxis5", "yaxis5", "xaxis6", "yaxis6",
    ):
        fig.update_layout(**{axis: dict(gridcolor=_GRID, zerolinecolor=_GRID)})

    # Sparse x-tick labels on hourly subplots
    for axis_key in ("xaxis", "xaxis4", "xaxis6"):
        fig.update_layout(**{
            axis_key: dict(
                gridcolor=_GRID,
                zerolinecolor=_GRID,
                tickvals=h_labels[::tick_step],
                ticktext=[h_labels[i] for i in range(0, len(h_labels), tick_step)],
                tickangle=-30,
                tickfont=dict(size=9),
            )
        })

    return fig


# ---------------------------------------------------------------------------
# Public API
# ---------------------------------------------------------------------------

CHART_LABELS: dict[ChartType, str] = {
    "temperature_hourly": "🌡 Hourly temperature",
    "temperature_daily": "📅 Daily temperature",
    "precipitation": "🌧 Precipitation",
    "wind": "💨 Wind speed",
    "overview": "📊 Full overview",
}


async def render_chart(
    chart_type: ChartType,
    city: str,
    hourly: HourlyForecast,
    daily: DailyForecast,
    language: str = "en",
) -> bytes:
    """Build a Plotly figure for *chart_type* and export it as PNG bytes.

    Uses ``kaleido.calc_fig`` which is a native async coroutine — safe to
    await directly inside the aiogram event loop without blocking it.
    """
    if chart_type == "temperature_hourly":
        fig = _build_temperature_hourly(hourly, city, language)
        opts = _EXPORT_OPTS
    elif chart_type == "temperature_daily":
        fig = _build_temperature_daily(daily, city, language)
        opts = _EXPORT_OPTS
    elif chart_type == "precipitation":
        fig = _build_precipitation(daily, city, language)
        opts = _EXPORT_OPTS
    elif chart_type == "wind":
        fig = _build_wind(hourly, city, language)
        opts = _EXPORT_OPTS
    else:  # overview
        fig = _build_overview(hourly, daily, city, language)
        opts = _EXPORT_OPTS_WIDE

    return await kaleido.calc_fig(fig.to_dict(), opts=opts)
