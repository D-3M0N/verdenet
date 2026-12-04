import unittest

from funcional import promedio_de, tendencia
from modelo import Lectura
from sistema import construir_sistema


class PruebasExtras(unittest.TestCase):
    def test_promedio_de_y_tendencia(self):
        lecs = (Lectura("T1", "temperatura", 20.0, 0), Lectura("T1", "temperatura", 30.0, 1))
        self.assertEqual(promedio_de("temperatura")(lecs), 25.0)
        self.assertEqual(tendencia(lecs), ((10.0,), "sube"))
        self.assertEqual(tendencia(()), ((), "estable"))

    def test_luz_y_apagado(self):
        inv, bus, estado = construir_sistema(con_luz=True, apagado_automatico=True)
        for n in range(7):
            bus.publicar("tick", numero=n)
        self.assertIn("[ACTUADOR] lampara encendido (iluminando)", estado["log"])
        self.assertIn("[ACTUADOR] riego apagado", estado["log"])
        self.assertFalse(inv.obtener_actuador("lampara").encendido)


if __name__ == "__main__":
    unittest.main()
