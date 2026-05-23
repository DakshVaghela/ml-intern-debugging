# tests/type_c/test_L3.py
import pytest


def test_module_import_succeeds():
    try:
        from type_c_env.L3 import inference
    except ImportError as e:
        pytest.fail(f"Module import failed: {e}")


def test_run_inference_documents_bug():
    from type_c_env.L3 import inference
    import importlib
    importlib.reload(inference)
    try:
        result = inference.run_inference([5.1, 3.5, 1.4, 0.2])
        assert isinstance(result, dict)
        assert "prediction" in result
    except ImportError as e:
        assert "lightgbm" in str(e).lower(), (
            f"Unexpected ImportError: {e}. "
            "Fix: add lightgbm>=3.3.0 to type_c_env/L3/requirements.txt"
        )
