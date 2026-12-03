"""Paradigma orientado a eventos: bus de eventos (publicar / suscribir).

Equipo: ______________________________   Grupo: ________
"""


class EventBus:
    """Conecta componentes sin que se conozcan entre sí."""

    def __init__(self):
        self.__suscriptores = {}
        self.__historial = []

    def suscribir(self, evento, manejador):
        self.__suscriptores.setdefault(evento, []).append(manejador)

    def cancelar(self, evento, manejador):
        if manejador in self.__suscriptores.get(evento, []):
            self.__suscriptores[evento].remove(manejador)

    def publicar(self, evento, **datos):
        self.__historial.append(evento)
        # copia: un manejador puede cancelar mientras se publica
        manejadores = tuple(self.__suscriptores.get(evento, ()))
        for manejador in manejadores:
            manejador(**datos)
        return len(manejadores)

    @property
    def historial(self):
        return tuple(self.__historial)
