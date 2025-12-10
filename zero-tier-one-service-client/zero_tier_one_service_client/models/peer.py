from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.peer_latency_type_1 import PeerLatencyType1
from ..models.peer_role import PeerRole
from ..models.peer_version_major_type_1 import PeerVersionMajorType1
from ..models.peer_version_minor_type_1 import PeerVersionMinorType1
from ..models.peer_version_rev_type_1 import PeerVersionRevType1

if TYPE_CHECKING:
    from ..models.peer_paths_item import PeerPathsItem


T = TypeVar("T", bound="Peer")


@_attrs_define
class Peer:
    """
    Attributes:
        address (str):
        is_bonded (bool):
        latency (int | PeerLatencyType1):
        paths (list[PeerPathsItem]):
        role (PeerRole):
        version (str):
        version_major (int | PeerVersionMajorType1):
        version_minor (int | PeerVersionMinorType1):
        version_rev (int | PeerVersionRevType1):
        tunneled (bool):
    """

    address: str
    is_bonded: bool
    latency: int | PeerLatencyType1
    paths: list[PeerPathsItem]
    role: PeerRole
    version: str
    version_major: int | PeerVersionMajorType1
    version_minor: int | PeerVersionMinorType1
    version_rev: int | PeerVersionRevType1
    tunneled: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        address = self.address

        is_bonded = self.is_bonded

        latency: int
        if isinstance(self.latency, PeerLatencyType1):
            latency = self.latency.value
        else:
            latency = self.latency

        paths = []
        for paths_item_data in self.paths:
            paths_item = paths_item_data.to_dict()
            paths.append(paths_item)

        role = self.role.value

        version = self.version

        version_major: int
        if isinstance(self.version_major, PeerVersionMajorType1):
            version_major = self.version_major.value
        else:
            version_major = self.version_major

        version_minor: int
        if isinstance(self.version_minor, PeerVersionMinorType1):
            version_minor = self.version_minor.value
        else:
            version_minor = self.version_minor

        version_rev: int
        if isinstance(self.version_rev, PeerVersionRevType1):
            version_rev = self.version_rev.value
        else:
            version_rev = self.version_rev

        tunneled = self.tunneled

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "address": address,
                "isBonded": is_bonded,
                "latency": latency,
                "paths": paths,
                "role": role,
                "version": version,
                "versionMajor": version_major,
                "versionMinor": version_minor,
                "versionRev": version_rev,
                "tunneled": tunneled,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.peer_paths_item import PeerPathsItem

        d = dict(src_dict)
        address = d.pop("address")

        is_bonded = d.pop("isBonded")

        def _parse_latency(data: object) -> int | PeerLatencyType1:
            try:
                if not isinstance(data, int):
                    raise TypeError()
                latency_type_1 = PeerLatencyType1(data)

                return latency_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(int | PeerLatencyType1, data)

        latency = _parse_latency(d.pop("latency"))

        paths = []
        _paths = d.pop("paths")
        for paths_item_data in _paths:
            paths_item = PeerPathsItem.from_dict(paths_item_data)

            paths.append(paths_item)

        role = PeerRole(d.pop("role"))

        version = d.pop("version")

        def _parse_version_major(data: object) -> int | PeerVersionMajorType1:
            try:
                if not isinstance(data, int):
                    raise TypeError()
                version_major_type_1 = PeerVersionMajorType1(data)

                return version_major_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(int | PeerVersionMajorType1, data)

        version_major = _parse_version_major(d.pop("versionMajor"))

        def _parse_version_minor(data: object) -> int | PeerVersionMinorType1:
            try:
                if not isinstance(data, int):
                    raise TypeError()
                version_minor_type_1 = PeerVersionMinorType1(data)

                return version_minor_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(int | PeerVersionMinorType1, data)

        version_minor = _parse_version_minor(d.pop("versionMinor"))

        def _parse_version_rev(data: object) -> int | PeerVersionRevType1:
            try:
                if not isinstance(data, int):
                    raise TypeError()
                version_rev_type_1 = PeerVersionRevType1(data)

                return version_rev_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(int | PeerVersionRevType1, data)

        version_rev = _parse_version_rev(d.pop("versionRev"))

        tunneled = d.pop("tunneled")

        peer = cls(
            address=address,
            is_bonded=is_bonded,
            latency=latency,
            paths=paths,
            role=role,
            version=version,
            version_major=version_major,
            version_minor=version_minor,
            version_rev=version_rev,
            tunneled=tunneled,
        )

        peer.additional_properties = d
        return peer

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
