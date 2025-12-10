from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.controller_network_objtype import ControllerNetworkObjtype

if TYPE_CHECKING:
    from ..models.controller_network_ip_assignment_pools_item import ControllerNetworkIpAssignmentPoolsItem
    from ..models.controller_network_routes_item import ControllerNetworkRoutesItem
    from ..models.controller_network_v4_assign_mode import ControllerNetworkV4AssignMode
    from ..models.controller_network_v6_assign_mode import ControllerNetworkV6AssignMode
    from ..models.network_dns import NetworkDNS
    from ..models.network_rule import NetworkRule


T = TypeVar("T", bound="ControllerNetwork")


@_attrs_define
class ControllerNetwork:
    """
    Attributes:
        name (str):
        enable_broadcast (bool):
        mtu (int):
        dns (list[Any] | NetworkDNS):
        private (bool):
        ip_assignment_pools (list[ControllerNetworkIpAssignmentPoolsItem]):
        v_4_assign_mode (ControllerNetworkV4AssignMode):
        v_6_assign_mode (ControllerNetworkV6AssignMode):
        multicast_limit (int):
        routes (list[ControllerNetworkRoutesItem]):
        id (str):
        nwid (str):
        creation_time (int):
        objtype (ControllerNetworkObjtype):
        revision (int):
        capabilities (list[list[int]]):
        rules (list[NetworkRule]):
        tags (list[list[int]]):
    """

    name: str
    enable_broadcast: bool
    mtu: int
    dns: list[Any] | NetworkDNS
    private: bool
    ip_assignment_pools: list[ControllerNetworkIpAssignmentPoolsItem]
    v_4_assign_mode: ControllerNetworkV4AssignMode
    v_6_assign_mode: ControllerNetworkV6AssignMode
    multicast_limit: int
    routes: list[ControllerNetworkRoutesItem]
    id: str
    nwid: str
    creation_time: int
    objtype: ControllerNetworkObjtype
    revision: int
    capabilities: list[list[int]]
    rules: list[NetworkRule]
    tags: list[list[int]]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.network_dns import NetworkDNS

        name = self.name

        enable_broadcast = self.enable_broadcast

        mtu = self.mtu

        dns: dict[str, Any] | list[Any]
        if isinstance(self.dns, NetworkDNS):
            dns = self.dns.to_dict()
        else:
            dns = self.dns

        private = self.private

        ip_assignment_pools = []
        for ip_assignment_pools_item_data in self.ip_assignment_pools:
            ip_assignment_pools_item = ip_assignment_pools_item_data.to_dict()
            ip_assignment_pools.append(ip_assignment_pools_item)

        v_4_assign_mode = self.v_4_assign_mode.to_dict()

        v_6_assign_mode = self.v_6_assign_mode.to_dict()

        multicast_limit = self.multicast_limit

        routes = []
        for routes_item_data in self.routes:
            routes_item = routes_item_data.to_dict()
            routes.append(routes_item)

        id = self.id

        nwid = self.nwid

        creation_time = self.creation_time

        objtype = self.objtype.value

        revision = self.revision

        capabilities = []
        for componentsschemas_network_caps_item_item_data in self.capabilities:
            componentsschemas_network_caps_item_item = componentsschemas_network_caps_item_item_data

            capabilities.append(componentsschemas_network_caps_item_item)

        rules = []
        for rules_item_data in self.rules:
            rules_item = rules_item_data.to_dict()
            rules.append(rules_item)

        tags = []
        for componentsschemas_network_tags_item_item_data in self.tags:
            componentsschemas_network_tags_item_item = componentsschemas_network_tags_item_item_data

            tags.append(componentsschemas_network_tags_item_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
                "enableBroadcast": enable_broadcast,
                "mtu": mtu,
                "dns": dns,
                "private": private,
                "ipAssignmentPools": ip_assignment_pools,
                "v4AssignMode": v_4_assign_mode,
                "v6AssignMode": v_6_assign_mode,
                "multicastLimit": multicast_limit,
                "routes": routes,
                "id": id,
                "nwid": nwid,
                "creationTime": creation_time,
                "objtype": objtype,
                "revision": revision,
                "capabilities": capabilities,
                "rules": rules,
                "tags": tags,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.controller_network_ip_assignment_pools_item import ControllerNetworkIpAssignmentPoolsItem
        from ..models.controller_network_routes_item import ControllerNetworkRoutesItem
        from ..models.controller_network_v4_assign_mode import ControllerNetworkV4AssignMode
        from ..models.controller_network_v6_assign_mode import ControllerNetworkV6AssignMode
        from ..models.network_dns import NetworkDNS
        from ..models.network_rule import NetworkRule

        d = dict(src_dict)
        name = d.pop("name")

        enable_broadcast = d.pop("enableBroadcast")

        mtu = d.pop("mtu")

        def _parse_dns(data: object) -> list[Any] | NetworkDNS:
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

        dns = _parse_dns(d.pop("dns"))

        private = d.pop("private")

        ip_assignment_pools = []
        _ip_assignment_pools = d.pop("ipAssignmentPools")
        for ip_assignment_pools_item_data in _ip_assignment_pools:
            ip_assignment_pools_item = ControllerNetworkIpAssignmentPoolsItem.from_dict(ip_assignment_pools_item_data)

            ip_assignment_pools.append(ip_assignment_pools_item)

        v_4_assign_mode = ControllerNetworkV4AssignMode.from_dict(d.pop("v4AssignMode"))

        v_6_assign_mode = ControllerNetworkV6AssignMode.from_dict(d.pop("v6AssignMode"))

        multicast_limit = d.pop("multicastLimit")

        routes = []
        _routes = d.pop("routes")
        for routes_item_data in _routes:
            routes_item = ControllerNetworkRoutesItem.from_dict(routes_item_data)

            routes.append(routes_item)

        id = d.pop("id")

        nwid = d.pop("nwid")

        creation_time = d.pop("creationTime")

        objtype = ControllerNetworkObjtype(d.pop("objtype"))

        revision = d.pop("revision")

        capabilities = []
        _capabilities = d.pop("capabilities")
        for componentsschemas_network_caps_item_item_data in _capabilities:
            componentsschemas_network_caps_item_item = cast(list[int], componentsschemas_network_caps_item_item_data)

            capabilities.append(componentsschemas_network_caps_item_item)

        rules = []
        _rules = d.pop("rules")
        for rules_item_data in _rules:
            rules_item = NetworkRule.from_dict(rules_item_data)

            rules.append(rules_item)

        tags = []
        _tags = d.pop("tags")
        for componentsschemas_network_tags_item_item_data in _tags:
            componentsschemas_network_tags_item_item = cast(list[int], componentsschemas_network_tags_item_item_data)

            tags.append(componentsschemas_network_tags_item_item)

        controller_network = cls(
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
            id=id,
            nwid=nwid,
            creation_time=creation_time,
            objtype=objtype,
            revision=revision,
            capabilities=capabilities,
            rules=rules,
            tags=tags,
        )

        controller_network.additional_properties = d
        return controller_network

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
