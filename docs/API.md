# AgriGuard AI – API & Module Reference

## Core Platform (`core/`)
- `core/logging_config.py`: Structured JSON and console logging (`configure_logging`, `JsonFormatter`).
- `core/exceptions.py`: Typed domain exceptions (`AgriGuardError`, `ValidationError`, `NotFoundError`, `ServiceUnavailableError`, `DatabaseError`).
- `core/config_validator.py`: Configuration and port validation (`validate_required_keys`, `validate_port`).
- `core/health.py`: SQLite and component health reporting (`check_sqlite_health`, `build_health_report`).
- `core/rate_limiter.py`: Thread-safe sliding-window `RateLimiter`.
- `core/sanitizer.py`: Input sanitization and coordinate validation.
- `core/cache.py`: Thread-safe `TTLCache` with hit/miss metrics.
- `core/audit.py`: SQLite-backed `AuditLogger`.
- `core/auth.py`: RBAC (`Role`, `has_permission`, `require_permission`) and HMAC-SHA256 tokens (`create_token`, `verify_token`).

## AI Crop Intelligence (`ai/`)
- `ai/preprocessing.py`: RGB normalization and channel statistics.
- `ai/segmentation.py`: Excess Green (ExG) leaf segmentation.
- `ai/disease_classifier.py`: Leaf disease classification and severity scoring.
- `ai/pest_detector.py`: Pest infestation scoring.
- `ai/nutrient_detector.py`: N/P/K nutrient deficiency detection.
- `ai/stress_detector.py`: Abiotic water-deficit and heat stress detection.
- `ai/explainability.py`: Top-k XAI feature attributions.
- `ai/calibration.py`: Temperature scaling and uncertainty flagging.
- `ai/model_registry.py`: Model version registry and rollback.
- `ai/evaluation.py`: Binary classification metrics (accuracy, precision, recall, F1).

## Risk, Weather, Soil & Irrigation (`risk/`, `weather/`, `soil/`, `irrigation/`)
- `risk/drought.py`, `risk/flood.py`, `risk/heat_stress.py`: Climate risk predictors.
- `weather/alerts.py`, `weather/forecast.py`: Extreme weather alerts and spray-window summaries.
- `soil/fertility.py`, `soil/suitability.py`: Soil fertility scoring and crop suitability.
- `irrigation/water_needs.py`, `irrigation/scheduler.py`, `irrigation/conservation.py`: ET0/Kc water needs, scheduling, and drip savings.

## Market, Assistant, Farmer & Expert (`market/`, `assistant/`, `farmer/`, `expert/`)
- `market/mandi_compare.py`, `market/price_forecast.py`: Mandi net-profit ranking and price forecasting.
- `assistant/router.py`, `assistant/offline_kb.py`, `assistant/history.py`: English/Telugu routing, offline KB, and bounded history.
- `farmer/fields.py`, `farmer/expenses.py`, `farmer/yields.py`: Field, expense, and harvest yield registries.
- `expert/consultations.py`, `expert/analytics.py`: Consultation queue and SLA/rating analytics.
