from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="AuditLogStatusPageIncidentUpdateApprovalBypassedMetadataV2")


@_attrs_define(kw_only=True)
class AuditLogStatusPageIncidentUpdateApprovalBypassedMetadataV2:
    """
    Example:
        {'allowed_as_kind': 'schedule', 'allowed_as_name': 'Primary on-call', 'approvals': '1', 'reason': 'Customers
            need to know now. Errors are up in every region.', 'required_approvals': '2'}

    Attributes:
        allowed_as_kind (str | Unset): What let the person publish without approval: user, team, role or schedule
            Example: schedule.
        allowed_as_name (str | Unset): The name of the user, team, role or schedule that let the person publish without
            approval, as it was then Example: Primary on-call.
        approvals (str | Unset): How many approvals the update had when it was published Example: 1.
        reason (str | Unset): Why the person published the update without waiting for approval Example: Customers need
            to know now. Errors are up in every region..
        required_approvals (str | Unset): How many approvals the status page requires Example: 2.
    """

    allowed_as_kind: str | Unset = UNSET
    allowed_as_name: str | Unset = UNSET
    approvals: str | Unset = UNSET
    reason: str | Unset = UNSET
    required_approvals: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        allowed_as_kind = self.allowed_as_kind

        allowed_as_name = self.allowed_as_name

        approvals = self.approvals

        reason = self.reason

        required_approvals = self.required_approvals

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if allowed_as_kind is not UNSET:
            field_dict["allowed_as_kind"] = allowed_as_kind
        if allowed_as_name is not UNSET:
            field_dict["allowed_as_name"] = allowed_as_name
        if approvals is not UNSET:
            field_dict["approvals"] = approvals
        if reason is not UNSET:
            field_dict["reason"] = reason
        if required_approvals is not UNSET:
            field_dict["required_approvals"] = required_approvals

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        allowed_as_kind = d.pop("allowed_as_kind", UNSET)

        allowed_as_name = d.pop("allowed_as_name", UNSET)

        approvals = d.pop("approvals", UNSET)

        reason = d.pop("reason", UNSET)

        required_approvals = d.pop("required_approvals", UNSET)

        audit_log_status_page_incident_update_approval_bypassed_metadata_v2 = cls(
            allowed_as_kind=allowed_as_kind,
            allowed_as_name=allowed_as_name,
            approvals=approvals,
            reason=reason,
            required_approvals=required_approvals,
        )

        audit_log_status_page_incident_update_approval_bypassed_metadata_v2.additional_properties = d
        return audit_log_status_page_incident_update_approval_bypassed_metadata_v2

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
