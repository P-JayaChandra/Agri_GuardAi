"""Growing Degree Days (GDD) thermal-time calculator for crop phenology."""


def calculate_daily_gdd(t_min_c: float, t_max_c: float, t_base_c: float = 10.0) -> float:
    """Compute daily Growing Degree Days (GDD) above base temperature."""
    if t_max_c < t_min_c:
        raise ValueError("t_max_c must be >= t_min_c")
    t_avg = (t_min_c + t_max_c) / 2.0
    return round(max(0.0, t_avg - t_base_c), 2)
