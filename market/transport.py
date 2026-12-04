"""Transport cost calculator for agricultural produce logistics."""


def calculate_transport_cost(
    distance_km: float,
    weight_quintals: float,
    rate_per_km_quintal: float = 2.5,
    loading_fee_per_quintal: float = 15.0,
) -> float:
    """Compute total logistics cost including distance haulage and loading."""
    if distance_km < 0 or weight_quintals <= 0:
        raise ValueError("Invalid distance or weight")
    return round((distance_km * rate_per_km_quintal + loading_fee_per_quintal) * weight_quintals, 2)
