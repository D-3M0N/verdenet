"""Paradigma funcional: análisis de lecturas con funciones PURAS.

Reglas: sin variables globales, sin modificar los argumentos, sin print().
Equipo: ______________________________   Grupo: ________
"""
from dataclasses import replace
from functools import reduce


def solo_tipo(tipo, lecturas):
    """tupla con las lecturas de ese tipo (usa filter)."""
    return tuple(filter(lambda l: l.tipo == tipo, lecturas))


def valores(lecturas):
    """tupla con los valores numéricos (usa map)."""
    return tuple(map(lambda l: l.valor, lecturas))


def promedio(numeros):
    """promedio usando reduce. Si la colección está vacía regresa 0.0."""
    return reduce(lambda a, b: a + b, numeros) / len(numeros)


def crear_umbral(minimo=None, maximo=None):
    """CLOSURE. Regresa una función f(valor) que es True cuando el
    valor está fuera de [minimo, maximo]. Un límite None se ignora."""
    def fuera(valor):
        return ((minimo is not None and valor < minimo)
                or (maximo is not None and valor > maximo))
    return fuera


def detectar_alertas(lecturas, reglas):
    """`reglas` es un dict {tipo: función}. Regresa una tupla con las
    lecturas cuya regla (según su tipo) devuelve True."""
    return tuple(filter(lambda l: l.tipo in reglas and reglas[l.tipo](l.valor), lecturas))


def componer(*funciones):
    """RF-FP-5: función de orden superior. componer(f, g)(x) == g(f(x))."""
    raise NotImplementedError


def a_fahrenheit(celsius):
    """RF-FP-6: °F = °C * 9 / 5 + 32."""
    raise NotImplementedError


def lecturas_en_fahrenheit(lecturas):
    """RF-FP-6: tupla NUEVA donde las temperaturas se convierten a °F
    (usa dataclasses.replace; las lecturas originales no cambian)."""
    raise NotImplementedError


def resumen_por_tipo(lecturas):
    """RF-FP-7: dict {tipo: {"n","promedio","maximo","minimo"}} (promedio con
    round(..., 2)), ordenado por tipo. Construye el dict con una comprensión."""
    raise NotImplementedError
