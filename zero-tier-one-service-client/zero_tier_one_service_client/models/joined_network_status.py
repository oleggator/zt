from enum import Enum


class JoinedNetworkStatus(str, Enum):
    ACCESS_DENIED = "ACCESS_DENIED"
    AUTHENTICATION_REQUIRED = "AUTHENTICATION_REQUIRED"
    CLIENT_TOO_OLD = "CLIENT_TOO_OLD"
    NOT_FOUND = "NOT_FOUND"
    OK = "OK"
    PORT_ERROR = "PORT_ERROR"
    REQUESTING_CONFIGURATION = "REQUESTING_CONFIGURATION"

    def __str__(self) -> str:
        return str(self.value)
