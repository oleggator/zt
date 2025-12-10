from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="JoinedNetworkMulticastSubscriptionsItem")


@_attrs_define
class JoinedNetworkMulticastSubscriptionsItem:
    """
    Attributes:
        adi (int):
        mac (str):
    """

    adi: int
    mac: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        adi = self.adi

        mac = self.mac

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "adi": adi,
                "mac": mac,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        adi = d.pop("adi")

        mac = d.pop("mac")

        joined_network_multicast_subscriptions_item = cls(
            adi=adi,
            mac=mac,
        )

        joined_network_multicast_subscriptions_item.additional_properties = d
        return joined_network_multicast_subscriptions_item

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
