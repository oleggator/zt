from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ControllerNetworkMemberRequest")


@_attrs_define
class ControllerNetworkMemberRequest:
    """
    Attributes:
        authorized (bool | Unset):
        active_bridge (bool | Unset):
        ip_assignments (list[str] | Unset):
        name (str | Unset):
        no_auto_assign_ips (bool | Unset):
        sso_exempt (bool | Unset):
    """

    authorized: bool | Unset = UNSET
    active_bridge: bool | Unset = UNSET
    ip_assignments: list[str] | Unset = UNSET
    name: str | Unset = UNSET
    no_auto_assign_ips: bool | Unset = UNSET
    sso_exempt: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        authorized = self.authorized

        active_bridge = self.active_bridge

        ip_assignments: list[str] | Unset = UNSET
        if not isinstance(self.ip_assignments, Unset):
            ip_assignments = []
            for ip_assignments_item_data in self.ip_assignments:
                ip_assignments_item: str
                ip_assignments_item = ip_assignments_item_data
                ip_assignments.append(ip_assignments_item)

        name = self.name

        no_auto_assign_ips = self.no_auto_assign_ips

        sso_exempt = self.sso_exempt

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if authorized is not UNSET:
            field_dict["authorized"] = authorized
        if active_bridge is not UNSET:
            field_dict["activeBridge"] = active_bridge
        if ip_assignments is not UNSET:
            field_dict["ipAssignments"] = ip_assignments
        if name is not UNSET:
            field_dict["name"] = name
        if no_auto_assign_ips is not UNSET:
            field_dict["noAutoAssignIps"] = no_auto_assign_ips
        if sso_exempt is not UNSET:
            field_dict["ssoExempt"] = sso_exempt

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        authorized = d.pop("authorized", UNSET)

        active_bridge = d.pop("activeBridge", UNSET)

        _ip_assignments = d.pop("ipAssignments", UNSET)
        ip_assignments: list[str] | Unset = UNSET
        if _ip_assignments is not UNSET:
            ip_assignments = []
            for ip_assignments_item_data in _ip_assignments:

                def _parse_ip_assignments_item(data: object) -> str:
                    return cast(str, data)

                ip_assignments_item = _parse_ip_assignments_item(ip_assignments_item_data)

                ip_assignments.append(ip_assignments_item)

        name = d.pop("name", UNSET)

        no_auto_assign_ips = d.pop("noAutoAssignIps", UNSET)

        sso_exempt = d.pop("ssoExempt", UNSET)

        controller_network_member_request = cls(
            authorized=authorized,
            active_bridge=active_bridge,
            ip_assignments=ip_assignments,
            name=name,
            no_auto_assign_ips=no_auto_assign_ips,
            sso_exempt=sso_exempt,
        )

        controller_network_member_request.additional_properties = d
        return controller_network_member_request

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
