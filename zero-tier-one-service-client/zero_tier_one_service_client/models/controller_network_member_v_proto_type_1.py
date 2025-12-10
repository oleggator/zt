from enum import IntEnum


class ControllerNetworkMemberVProtoType1(IntEnum):
    VALUE_NEGATIVE_1 = -1

    def __str__(self) -> str:
        return str(self.value)
