from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="ControllerNetworkRequestIpAssignmentPoolsItem")


@_attrs_define
class ControllerNetworkRequestIpAssignmentPoolsItem:
    """
    Attributes:
        ip_range_start (str):
        ip_range_end (str):
    """

    ip_range_start: str
    ip_range_end: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        ip_range_start: str
        ip_range_start = self.ip_range_start

        ip_range_end: str
        ip_range_end = self.ip_range_end

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "ipRangeStart": ip_range_start,
                "ipRangeEnd": ip_range_end,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_ip_range_start(data: object) -> str:
            return cast(str, data)

        ip_range_start = _parse_ip_range_start(d.pop("ipRangeStart"))

        def _parse_ip_range_end(data: object) -> str:
            return cast(str, data)

        ip_range_end = _parse_ip_range_end(d.pop("ipRangeEnd"))

        controller_network_request_ip_assignment_pools_item = cls(
            ip_range_start=ip_range_start,
            ip_range_end=ip_range_end,
        )

        controller_network_request_ip_assignment_pools_item.additional_properties = d
        return controller_network_request_ip_assignment_pools_item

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
