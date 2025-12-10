from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="JoinedNetworkRequest")


@_attrs_define
class JoinedNetworkRequest:
    """
    Attributes:
        allow_dns (bool | Unset):
        allow_default (bool | Unset):
        allow_managed (bool | Unset):
        allow_global (bool | Unset):
    """

    allow_dns: bool | Unset = UNSET
    allow_default: bool | Unset = UNSET
    allow_managed: bool | Unset = UNSET
    allow_global: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        allow_dns = self.allow_dns

        allow_default = self.allow_default

        allow_managed = self.allow_managed

        allow_global = self.allow_global

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if allow_dns is not UNSET:
            field_dict["allowDNS"] = allow_dns
        if allow_default is not UNSET:
            field_dict["allowDefault"] = allow_default
        if allow_managed is not UNSET:
            field_dict["allowManaged"] = allow_managed
        if allow_global is not UNSET:
            field_dict["allowGlobal"] = allow_global

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        allow_dns = d.pop("allowDNS", UNSET)

        allow_default = d.pop("allowDefault", UNSET)

        allow_managed = d.pop("allowManaged", UNSET)

        allow_global = d.pop("allowGlobal", UNSET)

        joined_network_request = cls(
            allow_dns=allow_dns,
            allow_default=allow_default,
            allow_managed=allow_managed,
            allow_global=allow_global,
        )

        joined_network_request.additional_properties = d
        return joined_network_request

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
