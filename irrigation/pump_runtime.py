"""Irrigation pump runtime calculator from required water volume and flow rate."""


def calculate_pump_runtime_hours(volume_liters: float, flow_rate_lph: float) -> float:
    """Compute required pump runtime in hours."""
    if volume_liters < 0 or flow_rate_lph <= 0:
        raise ValueError("volume_liters must be >= 0 and flow_rate_lph must be > 0")
    return round(volume_liters / flow_rate_lph, 2)
