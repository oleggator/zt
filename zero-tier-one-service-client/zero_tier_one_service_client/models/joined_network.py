from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.joined_network_status import JoinedNetworkStatus
from ..models.joined_network_type import JoinedNetworkType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.joined_network_multicast_subscriptions_item import JoinedNetworkMulticastSubscriptionsItem
    from ..models.joined_network_routes_item import JoinedNetworkRoutesItem
    from ..models.network_dns import NetworkDNS


T = TypeVar("T", bound="JoinedNetwork")


@_attrs_define
class JoinedNetwork:
    """
    Attributes:
        allow_dns (bool):
        allow_default (bool):
        allow_managed (bool):
        allow_global (bool):
        assigned_addresses (list[str]):
        bridge (bool):
        broadcast_enabled (bool):
        dns (list[Any] | NetworkDNS):
        id (str):
        mac (str):
        mtu (int):
        multicast_subscriptions (list[JoinedNetworkMulticastSubscriptionsItem]):
        name (str):
        netconf_revision (int):
        port_device_name (str):
        port_error (int):
        routes (list[JoinedNetworkRoutesItem]):
        status (JoinedNetworkStatus):
        type_ (JoinedNetworkType):
        authentication_url (str | Unset):
        authentication_expiry_time (int | Unset):
    """

    allow_dns: bool
    allow_default: bool
    allow_managed: bool
    allow_global: bool
    assigned_addresses: list[str]
    bridge: bool
    broadcast_enabled: bool
    dns: list[Any] | NetworkDNS
    id: str
    mac: str
    mtu: int
    multicast_subscriptions: list[JoinedNetworkMulticastSubscriptionsItem]
    name: str
    netconf_revision: int
    port_device_name: str
    port_error: int
    routes: list[JoinedNetworkRoutesItem]
    status: JoinedNetworkStatus
    type_: JoinedNetworkType
    authentication_url: str | Unset = UNSET
    authentication_expiry_time: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.network_dns import NetworkDNS

        allow_dns = self.allow_dns

        allow_default = self.allow_default

        allow_managed = self.allow_managed

        allow_global = self.allow_global

        assigned_addresses = self.assigned_addresses

        bridge = self.bridge

        broadcast_enabled = self.broadcast_enabled

        dns: dict[str, Any] | list[Any]
        if isinstance(self.dns, NetworkDNS):
            dns = self.dns.to_dict()
        else:
            dns = self.dns

        id = self.id

        mac = self.mac

        mtu = self.mtu

        multicast_subscriptions = []
        for multicast_subscriptions_item_data in self.multicast_subscriptions:
            multicast_subscriptions_item = multicast_subscriptions_item_data.to_dict()
            multicast_subscriptions.append(multicast_subscriptions_item)

        name = self.name

        netconf_revision = self.netconf_revision

        port_device_name = self.port_device_name

        port_error = self.port_error

        routes = []
        for routes_item_data in self.routes:
            routes_item = routes_item_data.to_dict()
            routes.append(routes_item)

        status = self.status.value

        type_ = self.type_.value

        authentication_url = self.authentication_url

        authentication_expiry_time = self.authentication_expiry_time

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "allowDNS": allow_dns,
                "allowDefault": allow_default,
                "allowManaged": allow_managed,
                "allowGlobal": allow_global,
                "assignedAddresses": assigned_addresses,
                "bridge": bridge,
                "broadcastEnabled": broadcast_enabled,
                "dns": dns,
                "id": id,
                "mac": mac,
                "mtu": mtu,
                "multicastSubscriptions": multicast_subscriptions,
                "name": name,
                "netconfRevision": netconf_revision,
                "portDeviceName": port_device_name,
                "portError": port_error,
                "routes": routes,
                "status": status,
                "type": type_,
            }
        )
        if authentication_url is not UNSET:
            field_dict["authenticationURL"] = authentication_url
        if authentication_expiry_time is not UNSET:
            field_dict["authenticationExpiryTime"] = authentication_expiry_time

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.joined_network_multicast_subscriptions_item import JoinedNetworkMulticastSubscriptionsItem
        from ..models.joined_network_routes_item import JoinedNetworkRoutesItem
        from ..models.network_dns import NetworkDNS

        d = dict(src_dict)
        allow_dns = d.pop("allowDNS")

        allow_default = d.pop("allowDefault")

        allow_managed = d.pop("allowManaged")

        allow_global = d.pop("allowGlobal")

        assigned_addresses = cast(list[str], d.pop("assignedAddresses"))

        bridge = d.pop("bridge")

        broadcast_enabled = d.pop("broadcastEnabled")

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

        id = d.pop("id")

        mac = d.pop("mac")

        mtu = d.pop("mtu")

        multicast_subscriptions = []
        _multicast_subscriptions = d.pop("multicastSubscriptions")
        for multicast_subscriptions_item_data in _multicast_subscriptions:
            multicast_subscriptions_item = JoinedNetworkMulticastSubscriptionsItem.from_dict(
                multicast_subscriptions_item_data
            )

            multicast_subscriptions.append(multicast_subscriptions_item)

        name = d.pop("name")

        netconf_revision = d.pop("netconfRevision")

        port_device_name = d.pop("portDeviceName")

        port_error = d.pop("portError")

        routes = []
        _routes = d.pop("routes")
        for routes_item_data in _routes:
            routes_item = JoinedNetworkRoutesItem.from_dict(routes_item_data)

            routes.append(routes_item)

        status = JoinedNetworkStatus(d.pop("status"))

        type_ = JoinedNetworkType(d.pop("type"))

        authentication_url = d.pop("authenticationURL", UNSET)

        authentication_expiry_time = d.pop("authenticationExpiryTime", UNSET)

        joined_network = cls(
            allow_dns=allow_dns,
            allow_default=allow_default,
            allow_managed=allow_managed,
            allow_global=allow_global,
            assigned_addresses=assigned_addresses,
            bridge=bridge,
            broadcast_enabled=broadcast_enabled,
            dns=dns,
            id=id,
            mac=mac,
            mtu=mtu,
            multicast_subscriptions=multicast_subscriptions,
            name=name,
            netconf_revision=netconf_revision,
            port_device_name=port_device_name,
            port_error=port_error,
            routes=routes,
            status=status,
            type_=type_,
            authentication_url=authentication_url,
            authentication_expiry_time=authentication_expiry_time,
        )

        joined_network.additional_properties = d
        return joined_network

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
