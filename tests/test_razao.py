"""Razao de estabilidade (Equacao 5 do TCC): parafrase / canonico."""

from tcc.evaluate import razao


def test_razao_valores_do_tcc():
    assert razao(1.00, 0.39) == 0.39
    assert round(razao(0.81, 0.85), 2) == 1.05


def test_razao_sem_acerto_no_canonico():
    assert razao(0.0, 0.5) is None
