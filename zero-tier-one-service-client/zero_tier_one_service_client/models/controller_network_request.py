from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.controller_network_request_ip_assignment_pools_item import (
        ControllerNetworkRequestIpAssignmentPoolsItem,
    )
    from ..models.controller_network_request_routes_item import ControllerNetworkRequestRoutesItem
    from ..models.controller_network_request_v4_assign_mode import ControllerNetworkRequestV4AssignMode
    from ..models.controller_network_request_v6_assign_mode import ControllerNetworkRequestV6AssignMode
    from ..models.network_dns import NetworkDNS


T = TypeVar("T", bound="ControllerNetworkRequest")


@_attrs_define
class ControllerNetworkRequest:
    """
    Attributes:
        name (str | Unset):
        enable_broadcast (bool | Unset):
        mtu (int | Unset):
        dns (list[Any] | NetworkDNS | Unset):
        private (bool | Unset):
        ip_assignment_pools (list[ControllerNetworkRequestIpAssignmentPoolsItem] | Unset):
        v_4_assign_mode (ControllerNetworkRequestV4AssignMode | Unset):
        v_6_assign_mode (ControllerNetworkRequestV6AssignMode | Unset):
        multicast_limit (int | Unset):
        routes (list[ControllerNetworkRequestRoutesItem] | Unset):
    """

    name: str | Unset = UNSET
    enable_broadcast: bool | Unset = UNSET
    mtu: int | Unset = UNSET
    dns: list[Any] | NetworkDNS | Unset = UNSET
    private: bool | Unset = UNSET
    ip_assignment_pools: list[ControllerNetworkRequestIpAssignmentPoolsItem] | Unset = UNSET
    v_4_assign_mode: ControllerNetworkRequestV4AssignMode | Unset = UNSET
    v_6_assign_mode: ControllerNetworkRequestV6AssignMode | Unset = UNSET
    multicast_limit: int | Unset = UNSET
    routes: list[ControllerNetworkRequestRoutesItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.network_dns import NetworkDNS

        name = self.name

        enable_broadcast = self.enable_broadcast

        mtu = self.mtu

        dns: dict[str, Any] | list[Any] | Unset
        if isinstance(self.dns, Unset):
            dns = UNSET
        elif isinstance(self.dns, NetworkDNS):
            dns = self.dns.to_dict()
        else:
            dns = self.dns

        private = self.private

        ip_assignment_pools: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.ip_assignment_pools, Unset):
            ip_assignment_pools = []
            for ip_assignment_pools_item_data in self.ip_assignment_pools:
                ip_assignment_pools_item = ip_assignment_pools_item_data.to_dict()
                ip_assignment_pools.append(ip_assignment_pools_item)

        v_4_assign_mode: dict[str, Any] | Unset = UNSET
        if not isinstance(self.v_4_assign_mode, Unset):
            v_4_assign_mode = self.v_4_assign_mode.to_dict()

        v_6_assign_mode: dict[str, Any] | Unset = UNSET
        if not isinstance(self.v_6_assign_mode, Unset):
            v_6_assign_mode = self.v_6_assign_mode.to_dict()

        multicast_limit = self.multicast_limit

        routes: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.routes, Unset):
            routes = []
            for routes_item_data in self.routes:
                routes_item = routes_item_data.to_dict()
                routes.append(routes_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if name is not UNSET:
            field_dict["name"] = name
        if enable_broadcast is not UNSET:
            field_dict["enableBroadcast"] = enable_broadcast
        if mtu is not UNSET:
            field_dict["mtu"] = mtu
        if dns is not UNSET:
            field_dict["dns"] = dns
        if private is not UNSET:
            field_dict["private"] = private
        if ip_assignment_pools is not UNSET:
            field_dict["ipAssignmentPools"] = ip_assignment_pools
        if v_4_assign_mode is not UNSET:
            field_dict["v4AssignMode"] = v_4_assign_mode
        if v_6_assign_mode is not UNSET:
            field_dict["v6AssignMode"] = v_6_assign_mode
        if multicast_limit is not UNSET:
            field_dict["multicastLimit"] = multicast_limit
        if routes is not UNSET:
            field_dict["routes"] = routes

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.controller_network_request_ip_assignment_pools_item import (
            ControllerNetworkRequestIpAssignmentPoolsItem,
        )
        from ..models.controller_network_request_routes_item import ControllerNetworkRequestRoutesItem
        from ..models.controller_network_request_v4_assign_mode import ControllerNetworkRequestV4AssignMode
        from ..models.controller_network_request_v6_assign_mode import ControllerNetworkRequestV6AssignMode
        from ..models.network_dns import NetworkDNS

        d = dict(src_dict)
        name = d.pop("name", UNSET)

        enable_broadcast = d.pop("enableBroadcast", UNSET)

        mtu = d.pop("mtu", UNSET)

        def _parse_dns(data: object) -> list[Any] | NetworkDNS | Unset:
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                dns_type_0 = NetworkDNS.from_dict(data)

                return dns_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, list):
                raise TypeError()
            dns_type_1 = cast(list[Any], data)

            return dns_type_1

        dns = _parse_dns(d.pop("dns", UNSET))

        private = d.pop("private", UNSET)

        _ip_assignment_pools = d.pop("ipAssignmentPools", UNSET)
        ip_assignment_pools: list[ControllerNetworkRequestIpAssignmentPoolsItem] | Unset = UNSET
        if _ip_assignment_pools is not UNSET:
            ip_assignment_pools = []
            for ip_assignment_pools_item_data in _ip_assignment_pools:
                ip_assignment_pools_item = ControllerNetworkRequestIpAssignmentPoolsItem.from_dict(
                    ip_assignment_pools_item_data
                )

                ip_assignment_pools.append(ip_assignment_pools_item)

        _v_4_assign_mode = d.pop("v4AssignMode", UNSET)
        v_4_assign_mode: ControllerNetworkRequestV4AssignMode | Unset
        if isinstance(_v_4_assign_mode, Unset):
            v_4_assign_mode = UNSET
        else:
            v_4_assign_mode = ControllerNetworkRequestV4AssignMode.from_dict(_v_4_assign_mode)

        _v_6_assign_mode = d.pop("v6AssignMode", UNSET)
        v_6_assign_mode: ControllerNetworkRequestV6AssignMode | Unset
        if isinstance(_v_6_assign_mode, Unset):
            v_6_assign_mode = UNSET
        else:
            v_6_assign_mode = ControllerNetworkRequestV6AssignMode.from_dict(_v_6_assign_mode)

        multicast_limit = d.pop("multicastLimit", UNSET)

        _routes = d.pop("routes", UNSET)
        routes: list[ControllerNetworkRequestRoutesItem] | Unset = UNSET
        if _routes is not UNSET:
            routes = []
            for routes_item_data in _routes:
                routes_item = ControllerNetworkRequestRoutesItem.from_dict(routes_item_data)

                routes.append(routes_item)

        controller_network_request = cls(
            name=name,
            enable_broadcast=enable_broadcast,
            mtu=mtu,
            dns=dns,
            private=private,
            ip_assignment_pools=ip_assignment_pools,
            v_4_assign_mode=v_4_assign_mode,
            v_6_assign_mode=v_6_assign_mode,
            multicast_limit=multicast_limit,
            routes=routes,
        )

        controller_network_request.additional_properties = d
        return controller_network_request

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
