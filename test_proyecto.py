"""Pruebas de autoevaluación del proyecto VerdeNet.
Ejecuta:  python -m unittest -v test_proyecto
"""
import dataclasses
import unittest

from eventos import EventBus
from funcional import (a_fahrenheit, componer, crear_umbral, detectar_alertas,
                       lecturas_en_fahrenheit, promedio, resumen_por_tipo,
                       solo_tipo, valores)
from modelo import (Actuador, ErrorVerdeNet, Invernadero, Lectura,
                    LecturaInvalidaError, Riego, Sensor, SensorHumedad,
                    SensorNoEncontradoError, SensorTemperatura, Ventilador)
from sistema import construir_sistema


class PruebasOO(unittest.TestCase):
    def test_01_lectura_es_inmutable(self):
        lec = Lectura("T1", "temperatura", 20.0, 0)
        with self.assertRaises(dataclasses.FrozenInstanceError):
            lec.valor = 99

    def test_02_sensor_es_abstracto(self):
        with self.assertRaises(TypeError):
            Sensor("X", "Nave", [1, 2])

    def test_03_lectura_valida_y_ultimo_solo_lectura(self):
        s = SensorTemperatura("T9", "Nave", [22.5])
        lec = s.leer(0)
        self.assertEqual((lec.sensor_id, lec.tipo, lec.valor, lec.tick),
                         ("T9", "temperatura", 22.5, 0))
        self.assertEqual(s.ultimo, 22.5)
        with self.assertRaises(AttributeError):
            s.ultimo = 5

    def test_04_valor_imposible_lanza_excepcion_propia(self):
        s = SensorHumedad("H9", "Nave", [150.0])
        with self.assertRaises(LecturaInvalidaError) as ctx:
            s.leer(0)
        self.assertEqual(ctx.exception.sensor_id, "H9")
        self.assertEqual(ctx.exception.valor, 150.0)
        self.assertIsInstance(ctx.exception, ErrorVerdeNet)

    def test_05_polimorfismo_de_sensores(self):
        sensores = [SensorTemperatura("T1", "A", [20.0]), SensorHumedad("H1", "A", [50.0])]
        self.assertEqual([s.leer(0).tipo for s in sensores], ["temperatura", "humedad"])

    def test_06_actuadores_sobreescriben_activar(self):
        v, r = Ventilador("v"), Riego("r")
        self.assertFalse(v.encendido)
        self.assertIn("ventilando", v.activar())
        self.assertIn("regando", r.activar())
        self.assertTrue(v.encendido and r.encendido)
        self.assertIsInstance(v, Actuador)
        self.assertEqual(Actuador("x").activar(), "x encendido")

    def test_07_invernadero_busqueda_y_encapsulamiento(self):
        inv = Invernadero("Demo")
        inv.agregar_sensor(SensorTemperatura("T1", "A", [20.0]))
        self.assertEqual(inv.obtener_sensor("T1").sensor_id, "T1")
        self.assertIsInstance(inv.sensores, tuple)
        with self.assertRaises(SensorNoEncontradoError):
            inv.obtener_sensor("ZZ")


class PruebasFuncionales(unittest.TestCase):
    def setUp(self):
        self.lecs = (Lectura("T1", "temperatura", 20.0, 0),
                     Lectura("H1", "humedad", 50.0, 0),
                     Lectura("T1", "temperatura", 30.0, 1))

    def test_08_solo_tipo_y_valores_no_mutan(self):
        copia = tuple(self.lecs)
        self.assertEqual(valores(solo_tipo("temperatura", self.lecs)), (20.0, 30.0))
        self.assertEqual(self.lecs, copia)

    def test_09_promedio(self):
        self.assertEqual(promedio((20.0, 30.0)), 25.0)
        self.assertEqual(promedio(()), 0.0)

    def test_10_closure_umbral(self):
        alto = crear_umbral(maximo=32)
        bajo = crear_umbral(minimo=40)
        self.assertTrue(alto(35)); self.assertFalse(alto(30))
        self.assertTrue(bajo(35)); self.assertFalse(bajo(45))

    def test_11_detectar_alertas(self):
        reglas = {"temperatura": crear_umbral(maximo=25)}
        alertas = detectar_alertas(self.lecs, reglas)
        self.assertEqual(tuple(l.valor for l in alertas), (30.0,))

    def test_12_componer_izquierda_a_derecha(self):
        f = componer(lambda x: x + 1, lambda x: x * 10)
        self.assertEqual(f(2), 30)

    def test_13_fahrenheit_crea_lecturas_nuevas(self):
        nuevas = lecturas_en_fahrenheit(self.lecs)
        self.assertEqual(a_fahrenheit(20.0), 68.0)
        self.assertEqual(nuevas[0].valor, 68.0)
        self.assertEqual(nuevas[1].valor, 50.0)           # la humedad no cambia
        self.assertEqual(self.lecs[0].valor, 20.0)        # el original sigue igual
        self.assertIsNot(nuevas[0], self.lecs[0])

    def test_14_resumen_por_tipo(self):
        r = resumen_por_tipo(self.lecs)
        self.assertEqual(r["temperatura"], {"n": 2, "promedio": 25.0, "maximo": 30.0, "minimo": 20.0})
        self.assertEqual(r["humedad"]["n"], 1)


class PruebasEventos(unittest.TestCase):
    def test_15_publicar_suscribir_cancelar(self):
        bus, visto = EventBus(), []
        def a(x): visto.append(("a", x))
        def b(x): visto.append(("b", x))
        bus.suscribir("e", a); bus.suscribir("e", b)
        self.assertEqual(bus.publicar("e", x=1), 2)
        bus.cancelar("e", a)
        self.assertEqual(bus.publicar("e", x=2), 1)
        self.assertEqual(visto, [("a", 1), ("b", 1), ("b", 2)])

    def test_16_evento_sin_suscriptores_y_historial(self):
        bus = EventBus()
        self.assertEqual(bus.publicar("nadie"), 0)
        self.assertEqual(bus.historial, ("nadie",))


class PruebaIntegracion(unittest.TestCase):
    def test_17_simulacion_completa(self):
        inv, bus, estado = construir_sistema()
        for n in range(7):
            bus.publicar("tick", numero=n)
        self.assertEqual(len(estado["lecturas"]), 12)
        self.assertEqual(len(estado["alertas"]), 4)
        self.assertEqual(estado["errores"], 2)
        self.assertTrue(inv.obtener_actuador("ventilador").encendido)
        self.assertTrue(inv.obtener_actuador("riego").encendido)
        self.assertEqual(resumen_por_tipo(estado["lecturas"])["temperatura"]["promedio"], 30.15)
        self.assertIn("alerta", bus.historial)
        self.assertIn("actuador_cambio", bus.historial)


if __name__ == "__main__":
    unittest.main()
