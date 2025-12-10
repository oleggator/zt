from enum import Enum


class PeerRole(str, Enum):
    LEAF = "LEAF"
    MOON = "MOON"
    PLANET = "PLANET"

    def __str__(self) -> str:
        return str(self.value)
