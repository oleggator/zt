from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.controller_network_member_objtype import ControllerNetworkMemberObjtype
from ..models.controller_network_member_v_major_type_1 import ControllerNetworkMemberVMajorType1
from ..models.controller_network_member_v_minor_type_1 import ControllerNetworkMemberVMinorType1
from ..models.controller_network_member_v_proto_type_1 import ControllerNetworkMemberVProtoType1
from ..models.controller_network_member_v_rev_type_1 import ControllerNetworkMemberVRevType1
from ..types import UNSET, Unset

T = TypeVar("T", bound="ControllerNetworkMember")


@_attrs_define
class ControllerNetworkMember:
    """
    Attributes:
        id (str):
        address (str):
        authentication_expiry_time (int):
        capabilities (list[int]):
        creation_time (int):
        last_authorized_credential (None | str):
        last_authorized_credential_type (None | str):
        last_authorized_time (int):
        last_deauthorized_time (int):
        nwid (str):
        objtype (ControllerNetworkMemberObjtype):
        remote_trace_level (int):
        remote_trace_target (None | str):
        revision (int):
        tags (Any):
        v_major (ControllerNetworkMemberVMajorType1 | int):
        v_minor (ControllerNetworkMemberVMinorType1 | int):
        v_proto (ControllerNetworkMemberVProtoType1 | int):
        v_rev (ControllerNetworkMemberVRevType1 | int):
        authorized (bool | Unset):
        active_bridge (bool | Unset):
        ip_assignments (list[str] | Unset):
        name (str | Unset):
        no_auto_assign_ips (bool | Unset):
        sso_exempt (bool | Unset):
        identity (str | Unset):
    """

    id: str
    address: str
    authentication_expiry_time: int
    capabilities: list[int]
    creation_time: int
    last_authorized_credential: None | str
    last_authorized_credential_type: None | str
    last_authorized_time: int
    last_deauthorized_time: int
    nwid: str
    objtype: ControllerNetworkMemberObjtype
    remote_trace_level: int
    remote_trace_target: None | str
    revision: int
    tags: Any
    v_major: ControllerNetworkMemberVMajorType1 | int
    v_minor: ControllerNetworkMemberVMinorType1 | int
    v_proto: ControllerNetworkMemberVProtoType1 | int
    v_rev: ControllerNetworkMemberVRevType1 | int
    authorized: bool | Unset = UNSET
    active_bridge: bool | Unset = UNSET
    ip_assignments: list[str] | Unset = UNSET
    name: str | Unset = UNSET
    no_auto_assign_ips: bool | Unset = UNSET
    sso_exempt: bool | Unset = UNSET
    identity: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        address = self.address

        authentication_expiry_time = self.authentication_expiry_time

        capabilities = self.capabilities

        creation_time = self.creation_time

        last_authorized_credential: None | str
        last_authorized_credential = self.last_authorized_credential

        last_authorized_credential_type: None | str
        last_authorized_credential_type = self.last_authorized_credential_type

        last_authorized_time = self.last_authorized_time

        last_deauthorized_time = self.last_deauthorized_time

        nwid = self.nwid

        objtype = self.objtype.value

        remote_trace_level = self.remote_trace_level

        remote_trace_target: None | str
        remote_trace_target = self.remote_trace_target

        revision = self.revision

        tags = self.tags

        v_major: int
        if isinstance(self.v_major, ControllerNetworkMemberVMajorType1):
            v_major = self.v_major.value
        else:
            v_major = self.v_major

        v_minor: int
        if isinstance(self.v_minor, ControllerNetworkMemberVMinorType1):
            v_minor = self.v_minor.value
        else:
            v_minor = self.v_minor

        v_proto: int
        if isinstance(self.v_proto, ControllerNetworkMemberVProtoType1):
            v_proto = self.v_proto.value
        else:
            v_proto = self.v_proto

        v_rev: int
        if isinstance(self.v_rev, ControllerNetworkMemberVRevType1):
            v_rev = self.v_rev.value
        else:
            v_rev = self.v_rev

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

        identity = self.identity

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "address": address,
                "authenticationExpiryTime": authentication_expiry_time,
                "capabilities": capabilities,
                "creationTime": creation_time,
                "lastAuthorizedCredential": last_authorized_credential,
                "lastAuthorizedCredentialType": last_authorized_credential_type,
                "lastAuthorizedTime": last_authorized_time,
                "lastDeauthorizedTime": last_deauthorized_time,
                "nwid": nwid,
                "objtype": objtype,
                "remoteTraceLevel": remote_trace_level,
                "remoteTraceTarget": remote_trace_target,
                "revision": revision,
                "tags": tags,
                "vMajor": v_major,
                "vMinor": v_minor,
                "vProto": v_proto,
                "vRev": v_rev,
            }
        )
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
        if identity is not UNSET:
            field_dict["identity"] = identity

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        address = d.pop("address")

        authentication_expiry_time = d.pop("authenticationExpiryTime")

        capabilities = cast(list[int], d.pop("capabilities"))

        creation_time = d.pop("creationTime")

        def _parse_last_authorized_credential(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        last_authorized_credential = _parse_last_authorized_credential(d.pop("lastAuthorizedCredential"))

        def _parse_last_authorized_credential_type(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        last_authorized_credential_type = _parse_last_authorized_credential_type(d.pop("lastAuthorizedCredentialType"))

        last_authorized_time = d.pop("lastAuthorizedTime")

        last_deauthorized_time = d.pop("lastDeauthorizedTime")

        nwid = d.pop("nwid")

        objtype = ControllerNetworkMemberObjtype(d.pop("objtype"))

        remote_trace_level = d.pop("remoteTraceLevel")

        def _parse_remote_trace_target(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        remote_trace_target = _parse_remote_trace_target(d.pop("remoteTraceTarget"))

        revision = d.pop("revision")

        tags = d.pop("tags")

        def _parse_v_major(data: object) -> ControllerNetworkMemberVMajorType1 | int:
            try:
                if not isinstance(data, int):
                    raise TypeError()
                v_major_type_1 = ControllerNetworkMemberVMajorType1(data)

                return v_major_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ControllerNetworkMemberVMajorType1 | int, data)

        v_major = _parse_v_major(d.pop("vMajor"))

        def _parse_v_minor(data: object) -> ControllerNetworkMemberVMinorType1 | int:
            try:
                if not isinstance(data, int):
                    raise TypeError()
                v_minor_type_1 = ControllerNetworkMemberVMinorType1(data)

                return v_minor_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ControllerNetworkMemberVMinorType1 | int, data)

        v_minor = _parse_v_minor(d.pop("vMinor"))

        def _parse_v_proto(data: object) -> ControllerNetworkMemberVProtoType1 | int:
            try:
                if not isinstance(data, int):
                    raise TypeError()
                v_proto_type_1 = ControllerNetworkMemberVProtoType1(data)

                return v_proto_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ControllerNetworkMemberVProtoType1 | int, data)

        v_proto = _parse_v_proto(d.pop("vProto"))

        def _parse_v_rev(data: object) -> ControllerNetworkMemberVRevType1 | int:
            try:
                if not isinstance(data, int):
                    raise TypeError()
                v_rev_type_1 = ControllerNetworkMemberVRevType1(data)

                return v_rev_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ControllerNetworkMemberVRevType1 | int, data)

        v_rev = _parse_v_rev(d.pop("vRev"))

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

        identity = d.pop("identity", UNSET)

        controller_network_member = cls(
            id=id,
            address=address,
            authentication_expiry_time=authentication_expiry_time,
            capabilities=capabilities,
            creation_time=creation_time,
            last_authorized_credential=last_authorized_credential,
            last_authorized_credential_type=last_authorized_credential_type,
            last_authorized_time=last_authorized_time,
            last_deauthorized_time=last_deauthorized_time,
            nwid=nwid,
            objtype=objtype,
            remote_trace_level=remote_trace_level,
            remote_trace_target=remote_trace_target,
            revision=revision,
            tags=tags,
            v_major=v_major,
            v_minor=v_minor,
            v_proto=v_proto,
            v_rev=v_rev,
            authorized=authorized,
            active_bridge=active_bridge,
            ip_assignments=ip_assignments,
            name=name,
            no_auto_assign_ips=no_auto_assign_ips,
            sso_exempt=sso_exempt,
            identity=identity,
        )

        controller_network_member.additional_properties = d
        return controller_network_member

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
