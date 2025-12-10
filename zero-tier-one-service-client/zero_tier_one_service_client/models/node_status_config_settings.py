from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="NodeStatusConfigSettings")


@_attrs_define
class NodeStatusConfigSettings:
    """
    Attributes:
        allow_tcp_fallback_relay (bool):
        force_tcp_relay (bool):
        listening_on (list[str]):
        port_mapping_enabled (bool):
        primary_port (int):
        secondary_port (int):
        software_update (str):
        software_update_channel (str):
        surface_addresses (list[str]):
        tertiary_port (int):
        allow_management_from (list[str] | Unset):
    """

    allow_tcp_fallback_relay: bool
    force_tcp_relay: bool
    listening_on: list[str]
    port_mapping_enabled: bool
    primary_port: int
    secondary_port: int
    software_update: str
    software_update_channel: str
    surface_addresses: list[str]
    tertiary_port: int
    allow_management_from: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        allow_tcp_fallback_relay = self.allow_tcp_fallback_relay

        force_tcp_relay = self.force_tcp_relay

        listening_on = self.listening_on

        port_mapping_enabled = self.port_mapping_enabled

        primary_port = self.primary_port

        secondary_port = self.secondary_port

        software_update = self.software_update

        software_update_channel = self.software_update_channel

        surface_addresses = self.surface_addresses

        tertiary_port = self.tertiary_port

        allow_management_from: list[str] | Unset = UNSET
        if not isinstance(self.allow_management_from, Unset):
            allow_management_from = self.allow_management_from

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "allowTcpFallbackRelay": allow_tcp_fallback_relay,
                "forceTcpRelay": force_tcp_relay,
                "listeningOn": listening_on,
                "portMappingEnabled": port_mapping_enabled,
                "primaryPort": primary_port,
                "secondaryPort": secondary_port,
                "softwareUpdate": software_update,
                "softwareUpdateChannel": software_update_channel,
                "surfaceAddresses": surface_addresses,
                "tertiaryPort": tertiary_port,
            }
        )
        if allow_management_from is not UNSET:
            field_dict["allowManagementFrom"] = allow_management_from

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        allow_tcp_fallback_relay = d.pop("allowTcpFallbackRelay")

        force_tcp_relay = d.pop("forceTcpRelay")

        listening_on = cast(list[str], d.pop("listeningOn"))

        port_mapping_enabled = d.pop("portMappingEnabled")

        primary_port = d.pop("primaryPort")

        secondary_port = d.pop("secondaryPort")

        software_update = d.pop("softwareUpdate")

        software_update_channel = d.pop("softwareUpdateChannel")

        surface_addresses = cast(list[str], d.pop("surfaceAddresses"))

        tertiary_port = d.pop("tertiaryPort")

        allow_management_from = cast(list[str], d.pop("allowManagementFrom", UNSET))

        node_status_config_settings = cls(
            allow_tcp_fallback_relay=allow_tcp_fallback_relay,
            force_tcp_relay=force_tcp_relay,
            listening_on=listening_on,
            port_mapping_enabled=port_mapping_enabled,
            primary_port=primary_port,
            secondary_port=secondary_port,
            software_update=software_update,
            software_update_channel=software_update_channel,
            surface_addresses=surface_addresses,
            tertiary_port=tertiary_port,
            allow_management_from=allow_management_from,
        )

        node_status_config_settings.additional_properties = d
        return node_status_config_settings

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
