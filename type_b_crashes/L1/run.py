# type_b_crashes/L1/run.py
from type_b_crashes.L1.config_reader import load_model_config

config = {"model_type": "RandomForest", "n_estimators": 100, "max_depth": 5}
result = load_model_config(config)
print(f"Model config: {result}")
