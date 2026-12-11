from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="AuditLogWorkflowTestedMetadataV2")


@_attrs_define(kw_only=True)
class AuditLogWorkflowTestedMetadataV2:
    """
    Example:
        {'escalation_count': '1', 'escalation_ids': '01FCNDV6P870EA6S7TK1DSYDG2', 'incident_count': '2', 'incident_ids':
            '01FCNDV6P870EA6S7TK1DSYDG0,01FCNDV6P870EA6S7TK1DSYDG1'}

    Attributes:
        escalation_count (str | Unset): The total number of unique escalations the test run's values belong to Example:
            1.
        escalation_ids (str | Unset): Up to 15 IDs of escalations the test run's values belong to, sorted and comma-
            separated Example: 01FCNDV6P870EA6S7TK1DSYDG2.
        incident_count (str | Unset): The total number of unique incidents the test run's values belong to Example: 2.
        incident_ids (str | Unset): Up to 15 IDs of incidents the test run's values belong to, sorted and comma-
            separated Example: 01FCNDV6P870EA6S7TK1DSYDG0,01FCNDV6P870EA6S7TK1DSYDG1.
    """

    escalation_count: str | Unset = UNSET
    escalation_ids: str | Unset = UNSET
    incident_count: str | Unset = UNSET
    incident_ids: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        escalation_count = self.escalation_count

        escalation_ids = self.escalation_ids

        incident_count = self.incident_count

        incident_ids = self.incident_ids

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if escalation_count is not UNSET:
            field_dict["escalation_count"] = escalation_count
        if escalation_ids is not UNSET:
            field_dict["escalation_ids"] = escalation_ids
        if incident_count is not UNSET:
            field_dict["incident_count"] = incident_count
        if incident_ids is not UNSET:
            field_dict["incident_ids"] = incident_ids

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        escalation_count = d.pop("escalation_count", UNSET)

        escalation_ids = d.pop("escalation_ids", UNSET)

        incident_count = d.pop("incident_count", UNSET)

        incident_ids = d.pop("incident_ids", UNSET)

        audit_log_workflow_tested_metadata_v2 = cls(
            escalation_count=escalation_count,
            escalation_ids=escalation_ids,
            incident_count=incident_count,
            incident_ids=incident_ids,
        )

        audit_log_workflow_tested_metadata_v2.additional_properties = d
        return audit_log_workflow_tested_metadata_v2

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
