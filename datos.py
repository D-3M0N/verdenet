"""Datos simulados del invernadero (no modificar)."""

# 7 ticks de simulación. Los valores imposibles (-80 °C, 150 %) simulan sensores averiados.
LECTURAS_SIMULADAS = {
    "T1": [24.0, 27.5, 31.2, 35.8, 29.0, -80.0, 33.4],   # temperatura en °C
    "H1": [60.0, 55.0, 48.0, 35.0, 28.0, 42.0, 150.0],   # humedad relativa en %
}
