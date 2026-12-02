"""Paradigma orientado a eventos: bus de eventos (publicar / suscribir).

Equipo: ______________________________   Grupo: ________
"""


class EventBus:
    """RF-EV-1:
    - suscribir(evento, manejador): registra un callback para ese evento
    - cancelar(evento, manejador): lo elimina (si no existe, no pasa nada)
    - publicar(evento, **datos): llama a cada manejador como manejador(**datos),
      en el orden en que se suscribieron, y regresa cuántos manejadores se ejecutaron
    - historial: propiedad que regresa una tupla con los nombres de los eventos
      publicados (aunque no tengan suscriptores)
    """
