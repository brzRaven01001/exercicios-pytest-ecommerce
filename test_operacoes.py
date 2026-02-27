import pytest
from operacoes import (
    somar, subtrair, multiplicar, dividir, 
    raiz_quadrada, calcular_media, is_positivo
)


def test_somar():
    assert somar(2, 3) == 5

def test_subtrair():
    assert subtrair(10, 4) == 6

def test_multiplicar():
    assert multiplicar(3, 4) == 12

def test_dividir():
    assert dividir(10, 2) == 5

def test_dividir_por_zero():
    with pytest.raises(ValueError, match="Não é possível dividir por zero"):
        dividir(10, 0)


def test_raiz_quadrada_excecao():
    with pytest.raises(ValueError, match="raiz quadrada de um número negativo"):
        raiz_quadrada(-4)

def test_raiz_quadrada_sucesso():
    assert raiz_quadrada(9) == 3

def test_calcular_media_inteiros():
    assert calcular_media([1, 2, 3, 4, 5]) == 3.0

def test_calcular_media_flutuantes():
    resultado = calcular_media([1.1, 2.2, 3.3])
    assert resultado == pytest.approx(2.2)

def test_eh_positivo_verdadeiro():
    assert is_positivo(10) is True

def test_eh_positivo_falso():
    assert is_positivo(-5) is False
    assert is_positivo(0) is False