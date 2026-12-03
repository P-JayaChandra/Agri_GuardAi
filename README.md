# AgriGuard AI

AgriGuard AI is a Flask-based crop risk intelligence and decision-support web application for farmers and agricultural experts.

## Features

- **Field & Risk Dashboard** (`/dashboard`, `/field/add`, `/field/edit/<field_id>`): Tracks crop details, growth stages, weather signals, and composite risk scores (`LOW`, `MODERATE`, `HIGH`, `CRITICAL`) computed by `RiskEngine`.
- **Crop Scan Analysis** (`/scan`, `/analysis/<scan_id>`): Analyzes uploaded crop images via `AIService` and generates explainable risk drivers and recommended actions (`/action-plan/<alert_id>`).
- **Voice Assistant** (`/voice-ai`): Processes bilingual (Telugu and English) farmer queries for leaf symptoms, weather alerts, and market prices.
- **Market Intelligence** (`/markets`): Compares regional mandi prices and estimates potential extra revenue across markets via `MarketService`.
- **Expert Escalation** (`/expert-request/<scan_id>`, `/expert/dashboard`, `/expert/respond/<request_id>`): Allows farmers to escalate scans to agricultural experts for review and guidance.

## Project Structure

- `app.py` — Flask routes and request handlers
- `config.py` — Application configuration (`SECRET_KEY`, SQLite path, upload settings)
- `database.py` — SQLite schema initialization and seed data
- `risk_engine.py` — Composite crop/climate/soil/water risk scoring and explainability
- `ai_service.py` — Crop image scan and bilingual voice query service layer
- `weather_service.py` — Regional weather and forecast data provider
- `market_service.py` — Regional market price lookup and livelihood delta calculator
- `data/` — Synthetic scenario catalog for local demos and load testing (see [data/README_SYNTHETIC_CATALOG.md](data/README_SYNTHETIC_CATALOG.md))
- `templates/` & `static/` — Jinja templates, CSS, and client-side JavaScript
- `tests/` — Unit tests using Python's built-in `unittest`

## Getting Started

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Run the development server:
   ```bash
   python app.py
   ```
   The app runs on `http://127.0.0.1:5000`.

3. Run with Gunicorn (production):
   ```bash
   gunicorn app:app
   ```

## Running Tests

```bash
python -m unittest discover -s tests -v
```
