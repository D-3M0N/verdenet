"""Integración: objetos + funciones puras + eventos.

Equipo: ______________________________   Grupo: ________
"""
from datos import LECTURAS_SIMULADAS      # noqa: F401  (úsalo al crear los sensores)
from eventos import EventBus              # noqa: F401
from funcional import crear_umbral, detectar_alertas   # noqa: F401
from modelo import (Invernadero, LecturaInvalidaError, Riego, SensorHumedad,  # noqa: F401
                    SensorTemperatura, Ventilador)

# TODO RF-EV-3: reglas de alerta (crear_umbral):
#   temperatura -> alerta si pasa de 32 °C      humedad -> alerta si baja de 40 %
REGLAS = {}


def construir_sistema():
    """RF-EV-2 y RF-EV-3. Debe regresar la tupla (invernadero, bus, estado).

    1. Crea el Invernadero con los sensores "T1" (SensorTemperatura) y "H1"
       (SensorHumedad) usando LECTURAS_SIMULADAS, ambos en "Sección A", y los
       actuadores "ventilador" (Ventilador) y "riego" (Riego).
    2. Crea el EventBus y el diccionario de estado:
         {"lecturas": (), "alertas": (), "errores": 0, "log": []}
    3. Define los manejadores (funciones internas) y suscríbelos:
         tick            -> lee cada sensor; publica "lectura_nueva"(lectura=...)
                            o "lectura_invalida"(sensor_id=..., valor=...)
         lectura_nueva   -> (a) agrega una línea al log:  "[tick 3] T1 temperatura = 35.8"
                            (b) guarda la lectura en estado["lecturas"] (tupla nueva)
                                y publica "alerta"(lectura=...) por cada anomalía
         alerta          -> guarda en estado["alertas"], agrega "[ALERTA] temperatura 35.8 en T1",
                            activa ventilador (temperatura) o riego (humedad) y publica
                            "actuador_cambio"(mensaje=...)
         actuador_cambio -> log:  "[ACTUADOR] ventilador encendido (ventilando)"
         lectura_invalida-> estado["errores"] += 1 y log: "[ERROR] sensor T1 reportó -80.0"
       ¡Ojo!: el ORDEN en que suscribes los manejadores de "lectura_nueva" cambia el orden del log.
    """
    raise NotImplementedError
