from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ControllerNetworkRequestV6AssignMode")


@_attrs_define
class ControllerNetworkRequestV6AssignMode:
    """
    Attributes:
        field_6plane (bool | Unset):
        rfc4193 (bool | Unset):
        zt (bool | Unset):
    """

    field_6plane: bool | Unset = UNSET
    rfc4193: bool | Unset = UNSET
    zt: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        field_6plane = self.field_6plane

        rfc4193 = self.rfc4193

        zt = self.zt

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if field_6plane is not UNSET:
            field_dict["6plane"] = field_6plane
        if rfc4193 is not UNSET:
            field_dict["rfc4193"] = rfc4193
        if zt is not UNSET:
            field_dict["zt"] = zt

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        field_6plane = d.pop("6plane", UNSET)

        rfc4193 = d.pop("rfc4193", UNSET)

        zt = d.pop("zt", UNSET)

        controller_network_request_v6_assign_mode = cls(
            field_6plane=field_6plane,
            rfc4193=rfc4193,
            zt=zt,
        )

        controller_network_request_v6_assign_mode.additional_properties = d
        return controller_network_request_v6_assign_mode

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
