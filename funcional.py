"""Paradigma funcional: análisis de lecturas con funciones PURAS.

Reglas: sin variables globales, sin modificar los argumentos, sin print().
Equipo: 67   Grupo: 2026B
"""
from dataclasses import replace
from functools import partial, reduce


def solo_tipo(tipo, lecturas):
    """tupla con las lecturas de ese tipo (usa filter)."""
    return tuple(filter(lambda l: l.tipo == tipo, lecturas))


def valores(lecturas):
    """tupla con los valores numéricos (usa map)."""
    return tuple(map(lambda l: l.valor, lecturas))


def promedio(numeros):
    """promedio usando reduce. Si la colección está vacía regresa 0.0."""
    if not numeros:
        return 0.0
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
    """función de orden superior. componer(f, g)(x) == g(f(x))."""
    return lambda x: reduce(lambda acc, f: f(acc), funciones, x)


def a_fahrenheit(celsius):
    """°F = °C * 9 / 5 + 32."""
    return celsius * 9 / 5 + 32


def lecturas_en_fahrenheit(lecturas):
    """tupla NUEVA donde las temperaturas se convierten a °F
    (usa dataclasses.replace; las lecturas originales no cambian)."""
    return tuple(replace(l, valor=a_fahrenheit(l.valor)) if l.tipo == "temperatura" else l
                 for l in lecturas)


def resumen_por_tipo(lecturas):
    """dict {tipo: {"n","promedio","maximo","minimo"}} (promedio con
    round(..., 2)), ordenado por tipo. Construye el dict con una comprensión."""
    grupos = {t: valores(solo_tipo(t, lecturas)) for t in sorted({l.tipo for l in lecturas})}
    return {t: {"n": len(v), "promedio": round(promedio(v), 2),
                "maximo": max(v), "minimo": min(v)}
            for t, v in grupos.items()}


def promedio_de(tipo):
    """Regresa una función lecturas -> promedio de ese tipo."""
    return componer(partial(solo_tipo, tipo), valores, promedio)


def tendencia(lecturas, margen=0.5):
    """Diferencias entre lecturas consecutivas de un mismo sensor y su
    clasificación según el cambio total: "sube", "baja" o "estable"."""
    v = valores(lecturas)
    difs = tuple(b - a for a, b in zip(v, v[1:]))
    total = sum(difs)
    clase = "sube" if total > margen else "baja" if total < -margen else "estable"
    return difs, clase
