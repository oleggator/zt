from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.node_status_version_build_type_1 import NodeStatusVersionBuildType1
from ..models.node_status_version_major_type_1 import NodeStatusVersionMajorType1
from ..models.node_status_version_minor_type_1 import NodeStatusVersionMinorType1
from ..models.node_status_version_rev_type_1 import NodeStatusVersionRevType1

if TYPE_CHECKING:
    from ..models.node_status_config import NodeStatusConfig


T = TypeVar("T", bound="NodeStatus")


@_attrs_define
class NodeStatus:
    """
    Attributes:
        address (str):
        clock (int):
        config (NodeStatusConfig):
        online (bool):
        planet_world_id (int):
        planet_world_timestamp (int):
        public_identity (str):
        tcp_fallback_active (bool):
        version (str):
        version_build (int | NodeStatusVersionBuildType1):
        version_major (int | NodeStatusVersionMajorType1):
        version_minor (int | NodeStatusVersionMinorType1):
        version_rev (int | NodeStatusVersionRevType1):
    """

    address: str
    clock: int
    config: NodeStatusConfig
    online: bool
    planet_world_id: int
    planet_world_timestamp: int
    public_identity: str
    tcp_fallback_active: bool
    version: str
    version_build: int | NodeStatusVersionBuildType1
    version_major: int | NodeStatusVersionMajorType1
    version_minor: int | NodeStatusVersionMinorType1
    version_rev: int | NodeStatusVersionRevType1
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        address = self.address

        clock = self.clock

        config = self.config.to_dict()

        online = self.online

        planet_world_id = self.planet_world_id

        planet_world_timestamp = self.planet_world_timestamp

        public_identity = self.public_identity

        tcp_fallback_active = self.tcp_fallback_active

        version = self.version

        version_build: int
        if isinstance(self.version_build, NodeStatusVersionBuildType1):
            version_build = self.version_build.value
        else:
            version_build = self.version_build

        version_major: int
        if isinstance(self.version_major, NodeStatusVersionMajorType1):
            version_major = self.version_major.value
        else:
            version_major = self.version_major

        version_minor: int
        if isinstance(self.version_minor, NodeStatusVersionMinorType1):
            version_minor = self.version_minor.value
        else:
            version_minor = self.version_minor

        version_rev: int
        if isinstance(self.version_rev, NodeStatusVersionRevType1):
            version_rev = self.version_rev.value
        else:
            version_rev = self.version_rev

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "address": address,
                "clock": clock,
                "config": config,
                "online": online,
                "planetWorldId": planet_world_id,
                "planetWorldTimestamp": planet_world_timestamp,
                "publicIdentity": public_identity,
                "tcpFallbackActive": tcp_fallback_active,
                "version": version,
                "versionBuild": version_build,
                "versionMajor": version_major,
                "versionMinor": version_minor,
                "versionRev": version_rev,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.node_status_config import NodeStatusConfig

        d = dict(src_dict)
        address = d.pop("address")

        clock = d.pop("clock")

        config = NodeStatusConfig.from_dict(d.pop("config"))

        online = d.pop("online")

        planet_world_id = d.pop("planetWorldId")

        planet_world_timestamp = d.pop("planetWorldTimestamp")

        public_identity = d.pop("publicIdentity")

        tcp_fallback_active = d.pop("tcpFallbackActive")

        version = d.pop("version")

        def _parse_version_build(data: object) -> int | NodeStatusVersionBuildType1:
            try:
                if not isinstance(data, int):
                    raise TypeError()
                version_build_type_1 = NodeStatusVersionBuildType1(data)

                return version_build_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(int | NodeStatusVersionBuildType1, data)

        version_build = _parse_version_build(d.pop("versionBuild"))

        def _parse_version_major(data: object) -> int | NodeStatusVersionMajorType1:
            try:
                if not isinstance(data, int):
                    raise TypeError()
                version_major_type_1 = NodeStatusVersionMajorType1(data)

                return version_major_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(int | NodeStatusVersionMajorType1, data)

        version_major = _parse_version_major(d.pop("versionMajor"))

        def _parse_version_minor(data: object) -> int | NodeStatusVersionMinorType1:
            try:
                if not isinstance(data, int):
                    raise TypeError()
                version_minor_type_1 = NodeStatusVersionMinorType1(data)

                return version_minor_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(int | NodeStatusVersionMinorType1, data)

        version_minor = _parse_version_minor(d.pop("versionMinor"))

        def _parse_version_rev(data: object) -> int | NodeStatusVersionRevType1:
            try:
                if not isinstance(data, int):
                    raise TypeError()
                version_rev_type_1 = NodeStatusVersionRevType1(data)

                return version_rev_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(int | NodeStatusVersionRevType1, data)

        version_rev = _parse_version_rev(d.pop("versionRev"))

        node_status = cls(
            address=address,
            clock=clock,
            config=config,
            online=online,
            planet_world_id=planet_world_id,
            planet_world_timestamp=planet_world_timestamp,
            public_identity=public_identity,
            tcp_fallback_active=tcp_fallback_active,
            version=version,
            version_build=version_build,
            version_major=version_major,
            version_minor=version_minor,
            version_rev=version_rev,
        )

        node_status.additional_properties = d
        return node_status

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
