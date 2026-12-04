"""Regional pest and disease outbreak early-warning forecaster."""

from typing import Dict


def forecast_outbreak_risk(
    nearby_infected_fields: int,
    humidity_pct: float,
    wind_kmh: float,
) -> Dict[str, object]:
    """Estimate regional outbreak spread risk from neighbor reports and weather."""
    if nearby_infected_fields < 0:
        raise ValueError("nearby_infected_fields must be non-negative")
    spread_score = min(50.0, nearby_infected_fields * 10.0)
    weather_score = (30.0 if humidity_pct >= 75.0 else 10.0) + (20.0 if wind_kmh >= 20.0 else 5.0)
    total = min(100.0, round(spread_score + weather_score, 2))
    alert = total >= 70.0
    return {"outbreak_score": total, "early_warning": alert}
