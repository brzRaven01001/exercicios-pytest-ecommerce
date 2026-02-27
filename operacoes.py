import math

def somar(a, b):
    return a + b

def subtrair(a, b):
    return a - b

def multiplicar(a, b):
    return a * b

def dividir(a, b):
    if b == 0:
        raise ValueError("Não é possível dividir por zero.")
    return a / b

def raiz_quadrada(numero):
    if numero < 0:
        raise ValueError("Não é possível calcular a raiz quadrada de um número negativo.")
    return math.sqrt(numero)

def calcular_media(lista_numeros):
    if not lista_numeros:
        return 0.0
    return sum(lista_numeros) / len(lista_numeros)

def is_positivo(numero):
    if numero > 0:
        return True
    else:
        return False