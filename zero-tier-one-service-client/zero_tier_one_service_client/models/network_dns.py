from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.network_dns_domain_type_1 import NetworkDNSDomainType1

T = TypeVar("T", bound="NetworkDNS")


@_attrs_define
class NetworkDNS:
    """
    Attributes:
        domain (NetworkDNSDomainType1 | str):
        servers (list[str]):
    """

    domain: NetworkDNSDomainType1 | str
    servers: list[str]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        domain: str
        if isinstance(self.domain, NetworkDNSDomainType1):
            domain = self.domain.value
        else:
            domain = self.domain

        servers = []
        for servers_item_data in self.servers:
            servers_item: str
            servers_item = servers_item_data
            servers.append(servers_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "domain": domain,
                "servers": servers,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_domain(data: object) -> NetworkDNSDomainType1 | str:
            try:
                if not isinstance(data, str):
                    raise TypeError()
                domain_type_1 = NetworkDNSDomainType1(data)

                return domain_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(NetworkDNSDomainType1 | str, data)

        domain = _parse_domain(d.pop("domain"))

        servers = []
        _servers = d.pop("servers")
        for servers_item_data in _servers:

            def _parse_servers_item(data: object) -> str:
                return cast(str, data)

            servers_item = _parse_servers_item(servers_item_data)

            servers.append(servers_item)

        network_dns = cls(
            domain=domain,
            servers=servers,
        )

        network_dns.additional_properties = d
        return network_dns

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
