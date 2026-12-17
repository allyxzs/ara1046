"""Practical decision trail for household drinking water.

Guidance follows widely published household advice (filter, boil,
store safely, test, contact the utility). It does NOT replace official
boil-water notices, laboratory testing, or health-authority advice.
"""
from __future__ import annotations

SOURCES = ("tap", "well", "river", "rain", "bottled")
DEMO = {
    "source": "tap", "clear": True, "odor_or_taste": False,
    "after_outage_or_repair": True, "has_filter": True,
    "stored_hours": 30, "vulnerable_person": False,
    "official_notice": False,
}


def validate(data: dict) -> None:
    if not isinstance(data, dict):
        raise ValueError("input must be a JSON object")
    if data.get("source", "tap") not in SOURCES:
        raise ValueError(f"source must be one of {SOURCES}")
    hours = data.get("stored_hours", 0)
    if not isinstance(hours, (int, float)) or isinstance(hours, bool) or not 0 <= hours <= 720:
        raise ValueError("stored_hours must be a number between 0 and 720")
    for key in ("clear", "odor_or_taste", "after_outage_or_repair",
                "has_filter", "vulnerable_person", "official_notice"):
        if key in data and not isinstance(data[key], bool):
            raise ValueError(f"{key} must be true or false")


def guide(data: dict) -> dict:
    """Return risk level, ordered step codes and a storage verdict."""
    validate(data)
    source = data.get("source", "tap")
    clear = data.get("clear", True)
    odor = data.get("odor_or_taste", False)
    outage = data.get("after_outage_or_repair", False)
    has_filter = data.get("has_filter", False)
    stored = float(data.get("stored_hours", 0))
    vulnerable = data.get("vulnerable_person", False)
    notice = data.get("official_notice", False)

    risk_points = 0
    steps: list[str] = []
    if notice:
        risk_points += 50
        steps.append("follow_official_notice")
    if source in ("river", "rain"):
        risk_points += 35
        steps.append("do_not_drink_untreated")
    elif source == "well":
        risk_points += 15
        steps.append("test_well_periodically")
    if not clear:
        risk_points += 25
        steps.append("let_settle_and_filter")
    if odor:
        risk_points += 20
        steps.append("odor_means_investigate")
    if outage:
        risk_points += 20
        steps.append("flush_taps_after_outage")
    if stored > 48:
        risk_points += 20
        steps.append("discard_old_stored_water")
    elif stored > 24:
        risk_points += 8
        steps.append("use_stored_water_soon")
    if vulnerable:
        risk_points += 10
        steps.append("extra_care_vulnerable")

    # Core treatment trail, always in a safe order.
    if source != "bottled":
        if has_filter:
            steps.append("filter_before_drinking")
        else:
            steps.append("consider_certified_filter")
        if risk_points >= 25 or source in ("river", "rain", "well"):
            steps.append("boil_one_minute")
    steps.append("store_covered_cool")
    steps.append("clean_container")
    if risk_points >= 40:
        steps.append("contact_utility_or_health")

    # De-duplicate preserving order.
    seen: set[str] = set()
    steps = [s for s in steps if not (s in seen or seen.add(s))]

    if risk_points >= 50:
        level = "high"
    elif risk_points >= 25:
        level = "medium"
    elif risk_points > 0:
        level = "low"
    else:
        level = "routine"
    storage = "discard" if stored > 48 else "use_soon" if stored > 24 else "ok"
    return {
        "input": {**DEMO, **data},
        "risk_level": level,
        "risk_points": risk_points,
        "steps": steps,
        "storage_verdict": storage,
        "reference_date": "2026-12-17",
    }


def grafico_svg() -> str:
    """Deterministic bar chart: risk points of four fixed scenarios."""
    scenarios = [
        ("tap, routine", {}),
        ("tap, after outage", {"after_outage_or_repair": True}),
        ("well, cloudy", {"source": "well", "clear": False}),
        ("river, untreated", {"source": "river", "clear": False, "odor_or_taste": True}),
    ]
    base = {**DEMO, "after_outage_or_repair": False, "stored_hours": 0}
    rows = []
    for i, (label, extra) in enumerate(scenarios):
        pts = guide({**base, **extra})["risk_points"]
        y = 92 + i * 58
        width = min(430, pts * 5)
        color = "#22d3ee" if pts < 25 else "#fbbf24" if pts < 50 else "#fb7185"
        rows.append(
            f'<text x="56" y="{y + 5}" fill="#e0fbff" font-family="sans-serif" font-size="16">{label}</text>'
            f'<rect x="300" y="{y - 16}" width="{width}" height="24" rx="12" fill="{color}"/>'
            f'<text x="{312 + width}" y="{y + 5}" fill="#a5f3fc" font-family="sans-serif" font-size="14">{pts} pts</text>'
        )
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" width="860" height="360" viewBox="0 0 860 360">\n'
        '<rect width="100%" height="100%" fill="#06202b"/>\n'
        '<text x="56" y="42" fill="#ecfeff" font-family="sans-serif" font-size="20" font-weight="bold">'
        'ARA 1046 — Risk points by scenario (fixed examples)</text>\n'
        + "\n".join(rows) + "\n</svg>\n"
    )
