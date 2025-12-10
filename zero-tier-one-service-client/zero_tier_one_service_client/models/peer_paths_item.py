from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="PeerPathsItem")


@_attrs_define
class PeerPathsItem:
    """
    Attributes:
        active (bool):
        address (str):
        expired (bool):
        last_receive (int):
        last_send (int):
        local_socket (int):
        preferred (bool):
        trusted_path_id (int):
    """

    active: bool
    address: str
    expired: bool
    last_receive: int
    last_send: int
    local_socket: int
    preferred: bool
    trusted_path_id: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        active = self.active

        address = self.address

        expired = self.expired

        last_receive = self.last_receive

        last_send = self.last_send

        local_socket = self.local_socket

        preferred = self.preferred

        trusted_path_id = self.trusted_path_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "active": active,
                "address": address,
                "expired": expired,
                "lastReceive": last_receive,
                "lastSend": last_send,
                "localSocket": local_socket,
                "preferred": preferred,
                "trustedPathId": trusted_path_id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        active = d.pop("active")

        address = d.pop("address")

        expired = d.pop("expired")

        last_receive = d.pop("lastReceive")

        last_send = d.pop("lastSend")

        local_socket = d.pop("localSocket")

        preferred = d.pop("preferred")

        trusted_path_id = d.pop("trustedPathId")

        peer_paths_item = cls(
            active=active,
            address=address,
            expired=expired,
            last_receive=last_receive,
            last_send=last_send,
            local_socket=local_socket,
            preferred=preferred,
            trusted_path_id=trusted_path_id,
        )

        peer_paths_item.additional_properties = d
        return peer_paths_item

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
