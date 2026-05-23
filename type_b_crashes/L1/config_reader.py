# type_b_crashes/L1/config_reader.py

def load_model_config(config: dict) -> str:
    """
    Extract model type from config dict.
    BUG LINE 9: accesses 'model_name' which doesn't exist -> KeyError.
    Fix: change 'model_name' to 'model_type'.
    """
    model_type = config["model_name"]  # BUG LINE 9: key is 'model_type' not 'model_name'
    n_estimators = config.get("n_estimators", 100)
    return f"{model_type}(n_estimators={n_estimators})"
