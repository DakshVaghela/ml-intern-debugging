# type_c_env/L3/run.py
from type_c_env.L3 import inference  # succeeds — lightgbm import is lazy
print("Module imported successfully")
print("Now calling inference function...")
result = inference.run_inference([5.1, 3.5, 1.4, 0.2])  # fails here
print(result)
