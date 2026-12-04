"""Deterministic generator for the synthetic scenario catalog parts.
Generated data only: not field observations, diagnoses, or treatment advice.
Run from the project root:  python tools/generate_catalog.py
"""
import itertools
import os

CROPS = ["wheat", "cotton", "sugarcane", "groundnut", "soybean", "chickpea", "tomato", "chilli"]
STAGES = ["germination", "seedling", "vegetative", "flowering", "fruiting",
          "maturity", "post_harvest", "transplanting", "tillering"]
CONDITIONS = ["healthy", "leaf_spot", "rust", "blight", "powdery_mildew", "root_rot",
              "nutrient_stress", "water_stress", "pest_pressure", "weed_pressure",
              "heat_stress", "unknown_symptom"]
SOILS = ["sandy", "clay", "loam", "silt", "red_soil", "black_soil", "laterite", "alluvial"]
WEATHER = ["dry", "humid", "rainy", "hot", "cool", "windy", "variable", "overcast"]
SEVERITY = ["none", "low", "moderate", "elevated", "high", "unknown", "recovering", "unrated"]

START_ID = 94808          # continues after the original rice/maize catalog
CROPS_PER_PART = 2
HEADER = '''"""Synthetic agricultural scenarios (part {n}) for local demos and load testing.
Generated data only: not field observations, diagnoses, or treatment advice.
Each row: (scenario_id, crop, growth_stage, observed_condition, soil, weather, severity).
"""
SCENARIOS = [
'''


def main():
    out_dir = os.path.join(os.path.dirname(__file__), "..", "data", "catalog_parts")
    os.makedirs(out_dir, exist_ok=True)
    sid = START_ID
    for n, i in enumerate(range(0, len(CROPS), CROPS_PER_PART), start=1):
        crops = CROPS[i:i + CROPS_PER_PART]
        path = os.path.join(out_dir, f"part_{n:02d}.py")
        with open(path, "w") as f:
            f.write(HEADER.format(n=n))
            for row in itertools.product(crops, STAGES, CONDITIONS, SOILS, WEATHER, SEVERITY):
                f.write(f"    ({sid}, " + ", ".join(f'"{v}"' for v in row) + "),\n")
                sid += 1
            f.write("]\n")
        print("wrote", path)


if __name__ == "__main__":
    main()
