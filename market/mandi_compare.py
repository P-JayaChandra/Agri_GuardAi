"""Mandi price comparison and net-profit ranking."""

from typing import Dict, List


def rank_mandis_by_net_profit(
    quantity_quintals: float,
    mandi_quotes: List[Dict[str, float]],
    transport_cost_per_km_quintal: float = 2.5,
) -> List[Dict[str, object]]:
    """Rank mandis by net revenue after transport cost."""
    if quantity_quintals <= 0:
        raise ValueError("quantity_quintals must be positive")
    ranked = []
    for quote in mandi_quotes:
        gross = quote["price_per_quintal"] * quantity_quintals
        transport = quote["distance_km"] * transport_cost_per_km_quintal * quantity_quintals
        net = round(gross - transport, 2)
        ranked.append(
            {
                "mandi": quote["mandi"],
                "gross_revenue": round(gross, 2),
                "transport_cost": round(transport, 2),
                "net_revenue": net,
            }
        )
    ranked.sort(key=lambda item: item["net_revenue"], reverse=True)
    return ranked
