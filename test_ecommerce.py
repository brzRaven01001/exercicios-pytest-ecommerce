import pytest
from ecommerce import calcular_preco_final

def test_preco_invalido():
    with pytest.raises(ValueError, match="maior que zero"):
        calcular_preco_final(-50.0)
    
    with pytest.raises(ValueError):
        calcular_preco_final(0)

def test_cupom_promo10_com_frete_pago():
    resultado = calcular_preco_final(100.0, cupom="PROMO10")
    assert resultado == pytest.approx(110.0)

def test_cupom_promo20_com_frete_pago():
    resultado = calcular_preco_final(100.0, cupom="PROMO20")
    assert resultado == pytest.approx(100.0)

def test_cupom_invalido_com_frete_pago():
    resultado = calcular_preco_final(100.0, cupom="CUPOM_FALSO")
    assert resultado == pytest.approx(120.0)

def test_frete_gratis_via_parametro():
    resultado = calcular_preco_final(100.0, frete_gratis=True)
    assert resultado == pytest.approx(100.0)

def test_frete_gratis_por_valor():
    resultado = calcular_preco_final(600.0)
    assert resultado == pytest.approx(600.0)