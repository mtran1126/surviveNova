"""Display values for the semester stat bars.

Gameplay code updates the numbers by assigning ``request.session["metrics"]``.
This module only reads those numbers and shapes them for the template.

    request.session["metrics"] = {
        "gpa": 3.2,         # 0.0–4.0
        "sleep": 70,        # 0–100
        "money": 45.50,     # 0.00–200.00
        "happiness": 80,    # 0–100
    }

Missing or invalid keys fall back to the starting semester values.
"""

import math

STARTING_METRICS = (
    {
        "key": "gpa",
        "label": "GPA",
        "default": 4.0,
        "max": 4.0,
        "kind": "gpa",
    },
    {
        "key": "sleep",
        "label": "Sleep",
        "default": 100.0,
        "max": 100.0,
        "kind": "percent",
    },
    {
        "key": "money",
        "label": "Money",
        "default": 200.0,
        "max": 200.0,
        "kind": "money",
    },
    {
        "key": "happiness",
        "label": "Happiness",
        "default": 100.0,
        "max": 100.0,
        "kind": "percent",
    },
)


def get_metrics(request):
    """Return the four stat bars ready for display."""
    stored = _stored_metrics(request)
    return [_metric_bar(spec, stored.get(spec["key"])) for spec in STARTING_METRICS]


def _stored_metrics(request):
    session = getattr(request, "session", None)
    if session is None:
        return {}
    stored = session.get("metrics")
    if isinstance(stored, dict):
        return stored
    return {}


def _metric_bar(spec, raw_value):
    value = _as_float(raw_value, spec["default"])
    return {
        "key": spec["key"],
        "label": spec["label"],
        "value": value,
        "max": spec["max"],
        "display": _format_value(spec["kind"], value),
        "percent": _bar_percent(value, spec["max"]),
    }


def _as_float(value, default):
    try:
        number = float(value)
    except (TypeError, ValueError):
        return default
    if not math.isfinite(number):
        return default
    return number


def _format_value(kind, value):
    if kind == "gpa":
        return f"{value:.2f}"
    if kind == "money":
        return f"${value:,.2f}"
    if value.is_integer():
        return f"{int(value)}%"
    return f"{value:.1f}%"


def _bar_percent(value, maximum):
    if maximum <= 0:
        return "0"
    ratio = max(0.0, min(100.0, (value / maximum) * 100))
    rounded = round(ratio, 1)
    if rounded.is_integer():
        return str(int(rounded))
    return f"{rounded:.1f}"
