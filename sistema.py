"""Integración: objetos + funciones puras + eventos.

Equipo: ______________________________   Grupo: ________
"""
from datos import LECTURAS_SIMULADAS
from eventos import EventBus
from funcional import crear_umbral, detectar_alertas
from modelo import (Invernadero, LecturaInvalidaError, Riego, SensorHumedad,
                    SensorTemperatura, Ventilador)

REGLAS = {
    "temperatura": crear_umbral(maximo=32),
    "humedad": crear_umbral(minimo=40),
}
ACTUADOR_POR_TIPO = {"temperatura": "ventilador", "humedad": "riego"}


def construir_sistema():
    """Regresa (invernadero, bus, estado)."""
    invernadero = Invernadero("VerdeNet")
    invernadero.agregar_sensor(SensorTemperatura("T1", "Sección A", LECTURAS_SIMULADAS["T1"]))
    invernadero.agregar_sensor(SensorHumedad("H1", "Sección A", LECTURAS_SIMULADAS["H1"]))
    invernadero.agregar_actuador(Ventilador("ventilador"))
    invernadero.agregar_actuador(Riego("riego"))

    bus = EventBus()
    estado = {"lecturas": (), "alertas": (), "errores": 0, "log": []}

    def al_tick(numero):
        for sensor in invernadero.sensores:
            try:
                lectura = sensor.leer(numero)
            except LecturaInvalidaError as error:
                bus.publicar("lectura_invalida", sensor_id=error.sensor_id, valor=error.valor)
            except StopIteration:
                continue  # sensor sin más datos simulados
            else:
                bus.publicar("lectura_nueva", lectura=lectura)

    def registrar_lectura(lectura):
        estado["log"].append(
            f"[tick {lectura.tick}] {lectura.sensor_id} {lectura.tipo} = {lectura.valor}")

    def guardar_y_vigilar(lectura):
        estado["lecturas"] = estado["lecturas"] + (lectura,)
        for anomala in detectar_alertas((lectura,), REGLAS):
            bus.publicar("alerta", lectura=anomala)

    def atender_alerta(lectura):
        estado["alertas"] = estado["alertas"] + (lectura,)
        estado["log"].append(f"[ALERTA] {lectura.tipo} {lectura.valor} en {lectura.sensor_id}")
        actuador = invernadero.obtener_actuador(ACTUADOR_POR_TIPO[lectura.tipo])
        bus.publicar("actuador_cambio", mensaje=actuador.activar())

    def registrar_actuador(mensaje):
        estado["log"].append(f"[ACTUADOR] {mensaje}")

    def registrar_error(sensor_id, valor):
        estado["errores"] += 1
        estado["log"].append(f"[ERROR] sensor {sensor_id} reportó {valor}")

    bus.suscribir("tick", al_tick)
    bus.suscribir("lectura_nueva", registrar_lectura)   # primero el log
    bus.suscribir("lectura_nueva", guardar_y_vigilar)
    bus.suscribir("alerta", atender_alerta)
    bus.suscribir("actuador_cambio", registrar_actuador)
    bus.suscribir("lectura_invalida", registrar_error)
    return invernadero, bus, estado
