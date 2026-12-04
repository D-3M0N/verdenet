"""Paradigma orientado a objetos: modelo del invernadero VerdeNet.

Equipo: 67   Grupo: 2026B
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
class Sensor(ABC):
    TIPO = "generico"
    UNIDAD = ""

    def __init__(self, sensor_id, ubicacion, valores):
        self.sensor_id = sensor_id
        self.ubicacion = ubicacion
        self.__valores = iter(valores)
        self.__ultimo = None

    @property
    def ultimo(self):
        return self.__ultimo

    @abstractmethod
    def validar(self, valor):
        """Lanza LecturaInvalidaError si el valor es imposible."""

    def leer(self, tick):
        valor = next(self.__valores)
        self.validar(valor)
        self.__ultimo = valor
        return Lectura(self.sensor_id, self.TIPO, valor, tick)

    def __str__(self):
        return f"Sensor {self.TIPO} {self.sensor_id} ({self.ubicacion})"


class SensorTemperatura(Sensor):
    TIPO = "temperatura"
    UNIDAD = "°C"

    def validar(self, valor):
        if not -40 <= valor <= 60:
            raise LecturaInvalidaError(self.sensor_id, valor)


class SensorHumedad(Sensor):
    TIPO = "humedad"
    UNIDAD = "%"

    def validar(self, valor):
        if not 0 <= valor <= 100:
            raise LecturaInvalidaError(self.sensor_id, valor)


class SensorLuz(Sensor):
    TIPO = "luz"
    UNIDAD = "lux"

    def validar(self, valor):
        if not 0 <= valor <= 100000:
            raise LecturaInvalidaError(self.sensor_id, valor)


# ------------------------------------------------------------------ actuadores
class Actuador:
    def __init__(self, nombre):
        self.nombre = nombre
        self.__encendido = False

    @property
    def encendido(self):
        return self.__encendido

    def activar(self):
        self.__encendido = True
        return f"{self.nombre} encendido"

    def desactivar(self):
        self.__encendido = False
        return f"{self.nombre} apagado"


class Ventilador(Actuador):
    def activar(self):
        return super().activar() + " (ventilando)"


class Riego(Actuador):
    def activar(self):
        return super().activar() + " (regando)"


class Lampara(Actuador):
    def activar(self):
        return super().activar() + " (iluminando)"


# ----------------------------------------------------------------- invernadero
class Invernadero:
    def __init__(self, nombre):
        self.nombre = nombre
        self.__sensores = {}
        self.__actuadores = {}

    def agregar_sensor(self, sensor):
        self.__sensores[sensor.sensor_id] = sensor

    def agregar_actuador(self, actuador):
        self.__actuadores[actuador.nombre] = actuador

    def obtener_sensor(self, sensor_id):
        try:
            return self.__sensores[sensor_id]
        except KeyError:
            raise SensorNoEncontradoError(sensor_id) from None

    def obtener_actuador(self, nombre):
        try:
            return self.__actuadores[nombre]
        except KeyError:
            raise ActuadorNoEncontradoError(nombre) from None

    @property
    def sensores(self):
        return tuple(self.__sensores.values())

    def __repr__(self):
        return f"Invernadero('{self.nombre}', sensores={len(self.__sensores)})"
