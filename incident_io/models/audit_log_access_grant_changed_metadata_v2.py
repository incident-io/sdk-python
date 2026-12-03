from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="AuditLogAccessGrantChangedMetadataV2")


@_attrs_define(kw_only=True)
class AuditLogAccessGrantChangedMetadataV2:
    """
    Example:
        {'after_privileges': 'integrations.configure,integrations.manage', 'before_privileges':
            'integrations.configure', 'principal_id': '01FCNDV6P870EA6S7TK1DSYDG0', 'principal_type': 'access_group',
            'resource_id': '01FCNDV6P870EA6S7TK1DSYDG0', 'resource_type': 'telemetry_data_source'}

    Attributes:
        after_privileges (str): The privileges after the change, comma-separated. Empty when the grant is archived.
            Example: integrations.configure,integrations.manage.
        before_privileges (str): The privileges before the change, comma-separated. Empty when the grant is created.
            Example: integrations.configure.
        principal_id (str): The ID of the principal that holds the grant Example: 01FCNDV6P870EA6S7TK1DSYDG0.
        principal_type (str): The type of principal that holds the grant Example: access_group.
        resource_id (str): The ID of the resource the grant is on Example: 01FCNDV6P870EA6S7TK1DSYDG0.
        resource_type (str): The type of resource the grant is on Example: telemetry_data_source.
    """

    after_privileges: str
    before_privileges: str
    principal_id: str
    principal_type: str
    resource_id: str
    resource_type: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        after_privileges = self.after_privileges

        before_privileges = self.before_privileges

        principal_id = self.principal_id

        principal_type = self.principal_type

        resource_id = self.resource_id

        resource_type = self.resource_type

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "after_privileges": after_privileges,
                "before_privileges": before_privileges,
                "principal_id": principal_id,
                "principal_type": principal_type,
                "resource_id": resource_id,
                "resource_type": resource_type,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        after_privileges = d.pop("after_privileges")

        before_privileges = d.pop("before_privileges")

        principal_id = d.pop("principal_id")

        principal_type = d.pop("principal_type")

        resource_id = d.pop("resource_id")

        resource_type = d.pop("resource_type")

        audit_log_access_grant_changed_metadata_v2 = cls(
            after_privileges=after_privileges,
            before_privileges=before_privileges,
            principal_id=principal_id,
            principal_type=principal_type,
            resource_id=resource_id,
            resource_type=resource_type,
        )

        audit_log_access_grant_changed_metadata_v2.additional_properties = d
        return audit_log_access_grant_changed_metadata_v2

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
