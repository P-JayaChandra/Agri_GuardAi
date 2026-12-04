"""Unit tests for IoT telemetry engine."""

import unittest

from iot.telemetry import IoTTelemetryEngine


class TestIoTTelemetry(unittest.TestCase):
    def test_register_auth_calibrate_and_ingest(self) -> None:
        engine = IoTTelemetryEngine()
        creds = engine.register_sensor("sens-1", "field-1")
        key = creds["api_key"]
        self.assertTrue(engine.authenticate_sensor("sens-1", key))
        self.assertFalse(engine.authenticate_sensor("sens-1", "wrong-key"))

        engine.set_calibration("sens-1", {"temperature_c": -1.0})
        res = engine.ingest_telemetry("sens-1", key, temperature_c=31.0, soil_moisture_pct=40.0, humidity_pct=65.0)
        self.assertEqual(res["reading"]["temperature_c"], 30.0)
        self.assertEqual(res["alerts"], [])
        self.assertEqual(engine.compute_sensor_analytics("sens-1")["count"], 1)

    def test_invalid_telemetry_and_alerts(self) -> None:
        engine = IoTTelemetryEngine()
        key = engine.register_sensor("sens-2", "field-2")["api_key"]
        with self.assertRaises(ValueError):
            engine.ingest_telemetry("sens-2", key, 25.0, 120.0, 50.0)

        out = engine.ingest_telemetry("sens-2", key, 48.0, 8.0, 50.0)
        self.assertIn("temperature_c_out_of_range", out["alerts"])
        self.assertIn("soil_moisture_pct_out_of_range", out["alerts"])


if __name__ == "__main__":
    unittest.main()
