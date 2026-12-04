# AgriGuard AI – System Architecture

## Layer Overview
1. **Web & API Layer**: `app.py`, `templates/`, `static/`
2. **Core Platform (`core/`)**: Structured logging, typed exceptions, config validation, health checks, rate limiting, input sanitization, TTL caching, audit logging, RBAC/token auth, PBKDF2 password hashing, and CSRF protection.
3. **Domain Intelligence**:
   - `ai/`: Preprocessing, segmentation, disease/pest/nutrient/stress classifiers, XAI, calibration, model registry, evaluation, damage & yield estimation, treatment recommendations.
   - `risk/`: Drought, flood, heat stress, composite risk, outbreak early warning, dynamic thresholds, historical trends, insurance premium estimation.
   - `weather/`: Extreme weather alerts, forecast summarizer, GDD, frost, VPD, solar adequacy.
   - `soil/`: Fertility scoring, crop suitability, pH remediation, salinity EC, organic carbon, NPK dosage.
   - `irrigation/`: ET0/Kc water needs, moisture-based scheduling, drip conservation, rainwater harvesting, pump runtime, root-zone deficit.
   - `market/`: Mandi net-profit ranking, short-term price forecasting, storage vs. sale, transport logistics, MSP comparison, quality-grade pricing.
   - `assistant/`: English/Telugu intent router, offline KB, bounded conversation history, voice normalizer, FAQ search, TTS formatter.
   - `farmer/` & `expert/`: Field/profile/lifecycle/activity/expense/yield registries, notifications, expert verification, consultation queue, scan review, SLA analytics, advisory templates.
4. **Platform Operations (`platform_ops/`)**: Metrics, feature flags, background task queue, SQLite online backup, idempotent migrations, circuit breaker, env config, request-ID context, pagination, retry policy, shutdown hooks, CSV export, webhook signing, chunker, idempotency store.
