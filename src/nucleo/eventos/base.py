from enum import Enum, EnumMeta


class MetaEvento(EnumMeta):
    def __contains__(cls, item: object) -> bool:
        try:
            cls(item)
        except ValueError:
            return False
        return True


class Evento(Enum, metaclass=MetaEvento):
    pass
