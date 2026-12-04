"""Consola interactiva: el usuario genera los eventos.

Equipo: 67   Grupo: 2026B
"""
from funcional import resumen_por_tipo, solo_tipo, tendencia
from sistema import ACTUADOR_POR_TIPO, construir_sistema


def main():
    invernadero, bus, estado = construir_sistema(con_luz=True, apagado_automatico=True)
    numero = vistas = 0
    while True:
        try:
            orden = input("tick / estado / salir > ").strip().lower()
        except (EOFError, KeyboardInterrupt):
            break
        if orden == "salir":
            break
        if orden == "tick":
            if numero == 7:
                print("No quedan datos simulados")
                continue
            bus.publicar("tick", numero=numero)
            numero += 1
            print("\n".join(estado["log"][vistas:]))
            vistas = len(estado["log"])
        elif orden == "estado":
            for tipo, r in resumen_por_tipo(estado["lecturas"]).items():
                _, clase = tendencia(solo_tipo(tipo, estado["lecturas"]))
                print(f"{tipo}: n={r['n']} promedio={r['promedio']} max={r['maximo']} "
                      f"min={r['minimo']} tendencia={clase}")
            for nombre in ACTUADOR_POR_TIPO.values():
                encendido = invernadero.obtener_actuador(nombre).encendido
                print(f"{nombre}: {'encendido' if encendido else 'apagado'}")
            print(f"Alertas: {len(estado['alertas'])} | Errores: {estado['errores']}")
        else:
            print("Orden no reconocida")


if __name__ == "__main__":
    main()
