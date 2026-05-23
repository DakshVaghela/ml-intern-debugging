# tests/type_c/test_L1.py
import pytest


def test_with_env_var(monkeypatch, tmp_path):
    fake_path = str(tmp_path / "model.pkl")
    monkeypatch.setenv("MODEL_PATH", fake_path)
    import importlib
    import type_c_env.L1.model_loader as mod
    importlib.reload(mod)
    path = mod.get_model_path()
    assert str(path) == fake_path


def test_without_env_var_raises(monkeypatch):
    monkeypatch.delenv("MODEL_PATH", raising=False)
    import importlib
    import type_c_env.L1.model_loader as mod
    importlib.reload(mod)
    with pytest.raises((KeyError, Exception)):
        mod.get_model_path()
