"""Estabilidade: delta em p.p. (Equacao 5 do TCC) e razao parafrase / canonico (auxiliar)."""

from tcc.evaluate import delta, razao


def test_delta_valores_do_tcc():
    assert round(100 * delta(1.00, 0.39), 1) == 61.0
    assert round(100 * delta(0.81, 0.85), 1) == -4.0


def test_razao_auxiliar():
    assert razao(1.00, 0.39) == 0.39
    assert round(razao(0.81, 0.85), 2) == 1.05


def test_razao_sem_acerto_no_canonico():
    assert razao(0.0, 0.5) is None
