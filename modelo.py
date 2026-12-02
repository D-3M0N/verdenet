"""Paradigma orientado a objetos: modelo del invernadero VerdeNet.

Equipo: ______________________________   Grupo: ________
"""
from abc import ABC, abstractmethod
from dataclasses import dataclass


# ---------------------------------------------------------------- excepciones
class ErrorVerdeNet(Exception):
    """Raíz de las excepciones del proyecto."""


class LecturaInvalidaError(ErrorVerdeNet):
    """Un sensor reportó un valor fuera de su rango."""

    def __init__(self, sensor_id, valor):
        super().__init__(f"Lectura inválida en {sensor_id}: {valor}")
        self.sensor_id = sensor_id
        self.valor = valor


class SensorNoEncontradoError(ErrorVerdeNet):
    """Se lanza cuando se busca un sensor que no existe."""

    def __init__(self, sensor_id):
        super().__init__(f"No existe el sensor {sensor_id}")


class ActuadorNoEncontradoError(ErrorVerdeNet):
    """Se lanza cuando se busca un actuador que no existe."""

    def __init__(self, nombre):
        super().__init__(f"No existe el actuador {nombre}")


# -------------------------------------------------------------------- lectura
@dataclass(frozen=True)
class Lectura:
    sensor_id: str
    tipo: str
    valor: float
    tick: int


# --------------------------------------------------------------------- sensores
# TODO RF-OO-2: Sensor es una clase ABSTRACTA.
#   - atributos: sensor_id, ubicacion y los valores simulados (privados)
#   - propiedad de solo lectura `ultimo` (último valor leído válido, o None)
#   - método abstracto validar(valor) que lanza LecturaInvalidaError
#   - método leer(tick) que toma el siguiente valor simulado, lo valida,
#     lo guarda como `ultimo` y regresa una Lectura
class Sensor(ABC):
    TIPO = "generico"
    UNIDAD = ""


# TODO RF-OO-3: SensorTemperatura (válido entre -40 y 60 °C, TIPO="temperatura")
class SensorTemperatura(Sensor):
    pass


# TODO RF-OO-3: SensorHumedad (válido entre 0 y 100 %, TIPO="humedad")
class SensorHumedad(Sensor):
    pass


# ------------------------------------------------------------------ actuadores
# TODO RF-OO-4: Actuador con `nombre`, propiedad de solo lectura `encendido`,
#   activar() (regresa "<nombre> encendido") y desactivar() (regresa "<nombre> apagado").
class Actuador:
    pass


# TODO RF-OO-4: sobreescribe activar() usando super():
#   Ventilador  -> "<nombre> encendido (ventilando)"
class Ventilador(Actuador):
    pass


#   Riego       -> "<nombre> encendido (regando)"
class Riego(Actuador):
    pass


# ----------------------------------------------------------------- invernadero
# TODO RF-OO-6: Invernadero (composición). Guarda sensores y actuadores en
#   atributos privados y ofrece: agregar_sensor, agregar_actuador,
#   obtener_sensor(id), obtener_actuador(nombre) (lanzan las excepciones
#   propias si no existen) y la propiedad `sensores` que regresa una TUPLA.
class Invernadero:
    pass
