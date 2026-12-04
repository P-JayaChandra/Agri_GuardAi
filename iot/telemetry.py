"""IoT sensor registration, authentication, calibration, telemetry ingestion, and analytics."""

import hashlib
import hmac
import secrets
from datetime import datetime, timezone
from typing import Any, Dict, List, Optional


class IoTTelemetryEngine:
    """Manage agricultural IoT sensors, calibrated telemetry, alerts, and analytics."""

    def __init__(self) -> None:
        self._sensors: Dict[str, Dict[str, Any]] = {}
        self._calibration: Dict[str, Dict[str, float]] = {}
        self._readings: Dict[str, List[Dict[str, Any]]] = {}
        self._thresholds: Dict[str, Dict[str, float]] = {
            "temperature_c": {"min": -5.0, "max": 45.0},
            "soil_moisture_pct": {"min": 10.0, "max": 95.0},
            "humidity_pct": {"min": 10.0, "max": 98.0},
            "rainfall_mm": {"min": 0.0, "max": 150.0},
        }

    def register_sensor(self, sensor_id: str, field_id: str, sensor_type: str = "multi") -> Dict[str, str]:
        """Register a new IoT sensor and return its generated API key."""
        api_key = secrets.token_hex(16)
        key_hash = hashlib.sha256(api_key.encode("utf-8")).hexdigest()
        self._sensors[sensor_id] = {
            "sensor_id": sensor_id,
            "field_id": field_id,
            "sensor_type": sensor_type,
            "key_hash": key_hash,
            "status": "online",
            "last_heartbeat": datetime.now(timezone.utc).isoformat(),
        }
        return {"sensor_id": sensor_id, "api_key": api_key}

    def authenticate_sensor(self, sensor_id: str, api_key: str) -> bool:
        """Verify sensor API key in constant time."""
        sensor = self._sensors.get(sensor_id)
        if not sensor:
            return False
        candidate = hashlib.sha256(api_key.encode("utf-8")).hexdigest()
        return hmac.compare_digest(candidate, sensor["key_hash"])

    def set_calibration(self, sensor_id: str, offsets: Dict[str, float]) -> None:
        """Set per-metric calibration offsets for a registered sensor."""
        if sensor_id not in self._sensors:
            raise KeyError(f"Sensor {sensor_id} not registered")
        self._calibration[sensor_id] = dict(offsets)

    def ingest_telemetry(
        self,
        sensor_id: str,
        api_key: str,
        temperature_c: float,
        soil_moisture_pct: float,
        humidity_pct: float,
        rainfall_mm: float = 0.0,
    ) -> Dict[str, Any]:
        """Authenticate, validate, calibrate, store telemetry, and evaluate alerts."""
        if not self.authenticate_sensor(sensor_id, api_key):
            raise PermissionError("Invalid sensor credentials")
        if not (0.0 <= soil_moisture_pct <= 100.0) or not (0.0 <= humidity_pct <= 100.0):
            raise ValueError("soil_moisture_pct and humidity_pct must be in [0, 100]")
        if rainfall_mm < 0.0:
            raise ValueError("rainfall_mm must be non-negative")

        cal = self._calibration.get(sensor_id, {})
        reading = {
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "temperature_c": round(temperature_c + cal.get("temperature_c", 0.0), 2),
            "soil_moisture_pct": round(soil_moisture_pct + cal.get("soil_moisture_pct", 0.0), 2),
            "humidity_pct": round(humidity_pct + cal.get("humidity_pct", 0.0), 2),
            "rainfall_mm": round(rainfall_mm + cal.get("rainfall_mm", 0.0), 2),
        }
        self._readings.setdefault(sensor_id, []).append(reading)
        self._sensors[sensor_id]["last_heartbeat"] = reading["timestamp"]
        alerts = self._evaluate_alerts(reading)
        return {"reading": reading, "alerts": alerts}

    def _evaluate_alerts(self, reading: Dict[str, Any]) -> List[str]:
        alerts: List[str] = []
        for metric, bounds in self._thresholds.items():
            val = float(reading[metric])
            if val < bounds["min"] or val > bounds["max"]:
                alerts.append(f"{metric}_out_of_range")
        return alerts

    def get_history(self, sensor_id: str, limit: int = 50) -> List[Dict[str, Any]]:
        """Return recent telemetry readings for `sensor_id`."""
        return list(self._readings.get(sensor_id, [])[-limit:])

    def compute_sensor_analytics(self, sensor_id: str) -> Dict[str, Any]:
        """Compute average temperature and soil moisture for `sensor_id`."""
        rows = self._readings.get(sensor_id, [])
        if not rows:
            return {"count": 0, "avg_temperature_c": 0.0, "avg_soil_moisture_pct": 0.0}
        return {
            "count": len(rows),
            "avg_temperature_c": round(sum(r["temperature_c"] for r in rows) / len(rows), 2),
            "avg_soil_moisture_pct": round(sum(r["soil_moisture_pct"] for r in rows) / len(rows), 2),
        }
