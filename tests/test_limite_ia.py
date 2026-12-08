import pytest

pytest.importorskip("fastapi")
import seguranca as s


def _repor(monkeypatch, por_usuario, global_):
    monkeypatch.setattr(s, "IA_LIMITE_DIA", por_usuario)
    monkeypatch.setattr(s, "IA_LIMITE_GLOBAL", global_)
    s._uso_ia.clear()
    s._uso_ia_global[1] = 0


def test_limite_por_usuario(monkeypatch):
    _repor(monkeypatch, 2, 100)
    assert s.pode_usar_ia(1) and s.pode_usar_ia(1)
    assert not s.pode_usar_ia(1)
    assert s.pode_usar_ia(2)  # outro utilizador não é afetado


def test_limite_global(monkeypatch):
    _repor(monkeypatch, 100, 3)
    assert all(s.pode_usar_ia(u) for u in (1, 2, 3))
    assert not s.pode_usar_ia(4)
