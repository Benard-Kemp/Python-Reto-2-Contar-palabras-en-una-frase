import pytest
from reto_02_contar_palabras import contar_palabras


def test_frase_normal():
    assert contar_palabras("hola mundo") == 2


def test_espacios_extra():
    assert contar_palabras("  hola   mundo  ") == 2


def test_cadena_vacia():
    assert contar_palabras("") == 0


def test_solo_espacios():
    assert contar_palabras("     ") == 0


def test_none_devuelve_cero():
    assert contar_palabras(None) == 0


def test_tipo_incorrecto_lanza_typeerror():
    with pytest.raises(TypeError):
        contar_palabras(123)
