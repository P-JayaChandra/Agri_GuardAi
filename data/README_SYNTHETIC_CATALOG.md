# Synthetic Scenario Catalog

This folder contains a deterministic synthetic scenario catalog intended for:
- local dashboard demonstrations;
- pagination and filtering tests;
- database/import pipeline load tests;
- UI development when no live field data is available.

**Important:** these rows are generated combinations, not real farm observations,
validated disease labels, agronomic diagnoses, or treatment recommendations.
Do not use them to make farming decisions.

Load it with:

```python
from data.synthetic_scenario_catalog import SCENARIOS
print(len(SCENARIOS))
```
