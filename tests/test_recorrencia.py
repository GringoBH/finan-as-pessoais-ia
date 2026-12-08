from datetime import date

import pytest

from recorrencia import proxima_data


def test_semanal_soma_7_dias():
    assert proxima_data(date(2026, 11, 20), "semanal", 20) == date(2026, 11, 27)


def test_mensal_mantem_o_dia_base():
    # 31 de janeiro -> 28 de fevereiro -> volta ao dia 31 em março
    fev = proxima_data(date(2026, 1, 31), "mensal", 31)
    assert fev == date(2026, 2, 28)
    assert proxima_data(fev, "mensal", 31) == date(2026, 3, 31)


def test_mensal_passa_de_dezembro_para_janeiro():
    assert proxima_data(date(2026, 12, 15), "mensal", 15) == date(2027, 1, 15)


def test_anual_ano_bissexto():
    assert proxima_data(date(2028, 2, 29), "anual", 29) == date(2029, 2, 28)


def test_frequencia_invalida():
    with pytest.raises(ValueError):
        proxima_data(date(2026, 1, 1), "diaria", 1)
