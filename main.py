"""Programa principal: simula 7 ticks del invernadero (no modificar)."""
from funcional import resumen_por_tipo
from sistema import construir_sistema


def main():
    invernadero, bus, estado = construir_sistema()
    for numero in range(7):
        bus.publicar("tick", numero=numero)
    for linea in estado["log"]:
        print(linea)
    print("--- Resumen ---")
    for tipo, r in resumen_por_tipo(estado["lecturas"]).items():
        print(f"{tipo}: n={r['n']} promedio={r['promedio']} max={r['maximo']} min={r['minimo']}")
    print(f"Alertas: {len(estado['alertas'])} | Errores: {estado['errores']}")


if __name__ == "__main__":
    main()
