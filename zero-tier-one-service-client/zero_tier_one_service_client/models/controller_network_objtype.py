from enum import Enum


class ControllerNetworkObjtype(str, Enum):
    NETWORK = "network"

    def __str__(self) -> str:
        return str(self.value)
