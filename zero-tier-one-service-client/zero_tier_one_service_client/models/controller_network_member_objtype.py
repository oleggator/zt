from enum import Enum


class ControllerNetworkMemberObjtype(str, Enum):
    MEMBER = "member"

    def __str__(self) -> str:
        return str(self.value)
