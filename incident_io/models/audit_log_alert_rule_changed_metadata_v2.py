from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="AuditLogAlertRuleChangedMetadataV2")


@_attrs_define(kw_only=True)
class AuditLogAlertRuleChangedMetadataV2:
    """
    Example:
        {'changed': 'agent_access'}

    Attributes:
        changed (str | Unset): Settings the save changed that other entries name without the set of rules, comma
            separated (agent_access). Absent when it changed none of them. The access_grant entries in the same save say
            what the agent access change was Example: agent_access.
    """

    changed: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        changed = self.changed

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if changed is not UNSET:
            field_dict["changed"] = changed

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        changed = d.pop("changed", UNSET)

        audit_log_alert_rule_changed_metadata_v2 = cls(
            changed=changed,
        )

        audit_log_alert_rule_changed_metadata_v2.additional_properties = d
        return audit_log_alert_rule_changed_metadata_v2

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
