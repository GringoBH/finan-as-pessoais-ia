import pytest

pytest.importorskip("fastapi")

from fastapi import HTTPException

import seguranca


def test_codigo_tem_6_digitos():
    c = seguranca.gerar_codigo()
    assert len(c) == 6 and c.isdigit()


def test_hash_do_codigo_depende_do_usuario():
    assert seguranca.hash_codigo(1, "123456") != seguranca.hash_codigo(2, "123456")
    assert seguranca.hash_codigo(1, "123456") == seguranca.hash_codigo(1, "123456")


def test_limite_bloqueia_depois_do_maximo():
    chave = "teste-limite"
    seguranca.limpar_eventos(chave)
    for _ in range(3):
        seguranca.checar_limite(chave, 3, 60)
        seguranca.registrar_evento(chave, 60)
    with pytest.raises(HTTPException):
        seguranca.checar_limite(chave, 3, 60)
    seguranca.limpar_eventos(chave)
