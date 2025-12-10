from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="ControllerStatus")


@_attrs_define
class ControllerStatus:
    """
    Attributes:
        controller (bool):
        api_version (int):
        clock (int):
        database_ready (bool):
    """

    controller: bool
    api_version: int
    clock: int
    database_ready: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        controller = self.controller

        api_version = self.api_version

        clock = self.clock

        database_ready = self.database_ready

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "controller": controller,
                "apiVersion": api_version,
                "clock": clock,
                "databaseReady": database_ready,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        controller = d.pop("controller")

        api_version = d.pop("apiVersion")

        clock = d.pop("clock")

        database_ready = d.pop("databaseReady")

        controller_status = cls(
            controller=controller,
            api_version=api_version,
            clock=clock,
            database_ready=database_ready,
        )

        controller_status.additional_properties = d
        return controller_status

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
