from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="AuditLogAccessGrantSettingChangedMetadataV2")


@_attrs_define(kw_only=True)
class AuditLogAccessGrantSettingChangedMetadataV2:
    """
    Example:
        {'after_mode': 'exclude_ancestors', 'before_mode': 'all', 'resource_id': '01FCNDV6P870EA6S7TK1DSYDG0',
            'resource_type': 'telemetry_data_source'}

    Attributes:
        after_mode (str): Which grants the resource inherits after the change Example: exclude_ancestors.
        before_mode (str): Which grants the resource inherited before the change Example: all.
        resource_id (str): The ID of the resource the setting is on Example: 01FCNDV6P870EA6S7TK1DSYDG0.
        resource_type (str): The type of resource the setting is on Example: telemetry_data_source.
    """

    after_mode: str
    before_mode: str
    resource_id: str
    resource_type: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        after_mode = self.after_mode

        before_mode = self.before_mode

        resource_id = self.resource_id

        resource_type = self.resource_type

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "after_mode": after_mode,
                "before_mode": before_mode,
                "resource_id": resource_id,
                "resource_type": resource_type,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        after_mode = d.pop("after_mode")

        before_mode = d.pop("before_mode")

        resource_id = d.pop("resource_id")

        resource_type = d.pop("resource_type")

        audit_log_access_grant_setting_changed_metadata_v2 = cls(
            after_mode=after_mode,
            before_mode=before_mode,
            resource_id=resource_id,
            resource_type=resource_type,
        )

        audit_log_access_grant_setting_changed_metadata_v2.additional_properties = d
        return audit_log_access_grant_setting_changed_metadata_v2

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
