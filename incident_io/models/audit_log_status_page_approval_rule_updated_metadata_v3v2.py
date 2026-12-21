from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="AuditLogStatusPageApprovalRuleUpdatedMetadataV3V2")


@_attrs_define(kw_only=True)
class AuditLogStatusPageApprovalRuleUpdatedMetadataV3V2:
    """
    Example:
        {'approvers': 'Priya Shah, Comms, Primary on-call', 'bypass_enabled': 'true', 'bypassers': 'Incident Lead,
            Primary on-call', 'dismiss_approvals_on_edit': 'true', 'enabled': 'true', 'exclude_authors': 'true',
            'require_approval_for_notices': 'true', 'require_approval_for_retrospectives': 'false', 'required_approvals':
            '2'}

    Attributes:
        approvers (str | Unset): Who can approve an update: the users, teams, schedules and incident roles chosen,
            separated by commas, with the names they had then Example: Priya Shah, Comms, Primary on-call.
        bypass_enabled (str | Unset): Whether some people can publish an update without enough approvals Example: true.
        bypassers (str | Unset): Who can publish an update without enough approvals: the users, teams, schedules and
            incident roles chosen, separated by commas, with the names they had then. They're kept while bypass_enabled is
            false, for when it's turned back on Example: Incident Lead, Primary on-call.
        dismiss_approvals_on_edit (str | Unset): Whether editing an update removes the approvals it already has Example:
            true.
        enabled (str | Unset): Whether updates to the status page need approval after the change Example: true.
        exclude_authors (str | Unset): Whether the people who wrote an update are stopped from approving it Example:
            true.
        require_approval_for_notices (str | Unset): Whether notices need approval. When false, notices are published
            without approval and incidents still need it Example: true.
        require_approval_for_retrospectives (str | Unset): Whether a draft that publishes a retrospective incident needs
            approval. When false, retrospective incidents are published without approval Example: false.
        required_approvals (str | Unset): How many approvals an update needs before it can be published Example: 2.
    """

    approvers: str | Unset = UNSET
    bypass_enabled: str | Unset = UNSET
    bypassers: str | Unset = UNSET
    dismiss_approvals_on_edit: str | Unset = UNSET
    enabled: str | Unset = UNSET
    exclude_authors: str | Unset = UNSET
    require_approval_for_notices: str | Unset = UNSET
    require_approval_for_retrospectives: str | Unset = UNSET
    required_approvals: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        approvers = self.approvers

        bypass_enabled = self.bypass_enabled

        bypassers = self.bypassers

        dismiss_approvals_on_edit = self.dismiss_approvals_on_edit

        enabled = self.enabled

        exclude_authors = self.exclude_authors

        require_approval_for_notices = self.require_approval_for_notices

        require_approval_for_retrospectives = self.require_approval_for_retrospectives

        required_approvals = self.required_approvals

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if approvers is not UNSET:
            field_dict["approvers"] = approvers
        if bypass_enabled is not UNSET:
            field_dict["bypass_enabled"] = bypass_enabled
        if bypassers is not UNSET:
            field_dict["bypassers"] = bypassers
        if dismiss_approvals_on_edit is not UNSET:
            field_dict["dismiss_approvals_on_edit"] = dismiss_approvals_on_edit
        if enabled is not UNSET:
            field_dict["enabled"] = enabled
        if exclude_authors is not UNSET:
            field_dict["exclude_authors"] = exclude_authors
        if require_approval_for_notices is not UNSET:
            field_dict["require_approval_for_notices"] = require_approval_for_notices
        if require_approval_for_retrospectives is not UNSET:
            field_dict["require_approval_for_retrospectives"] = (
                require_approval_for_retrospectives
            )
        if required_approvals is not UNSET:
            field_dict["required_approvals"] = required_approvals

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        approvers = d.pop("approvers", UNSET)

        bypass_enabled = d.pop("bypass_enabled", UNSET)

        bypassers = d.pop("bypassers", UNSET)

        dismiss_approvals_on_edit = d.pop("dismiss_approvals_on_edit", UNSET)

        enabled = d.pop("enabled", UNSET)

        exclude_authors = d.pop("exclude_authors", UNSET)

        require_approval_for_notices = d.pop("require_approval_for_notices", UNSET)

        require_approval_for_retrospectives = d.pop(
            "require_approval_for_retrospectives", UNSET
        )

        required_approvals = d.pop("required_approvals", UNSET)

        audit_log_status_page_approval_rule_updated_metadata_v3v2 = cls(
            approvers=approvers,
            bypass_enabled=bypass_enabled,
            bypassers=bypassers,
            dismiss_approvals_on_edit=dismiss_approvals_on_edit,
            enabled=enabled,
            exclude_authors=exclude_authors,
            require_approval_for_notices=require_approval_for_notices,
            require_approval_for_retrospectives=require_approval_for_retrospectives,
            required_approvals=required_approvals,
        )

        audit_log_status_page_approval_rule_updated_metadata_v3v2.additional_properties = d
        return audit_log_status_page_approval_rule_updated_metadata_v3v2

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
