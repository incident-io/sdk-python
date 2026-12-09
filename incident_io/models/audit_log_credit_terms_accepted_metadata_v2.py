from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="AuditLogCreditTermsAcceptedMetadataV2")


@_attrs_define(kw_only=True)
class AuditLogCreditTermsAcceptedMetadataV2:
    """
    Example:
        {'accepted_by_user_id': '01JV9EMFCFRGCFVNDWTBKT2EBR', 'on_demand_rate': '1.00 USD', 'terms_version':
            '2026-12-15'}

    Attributes:
        accepted_by_user_id (str): The ID of the user who accepted the terms Example: 01JV9EMFCFRGCFVNDWTBKT2EBR.
        on_demand_rate (str): The on-demand rate per credit shown when the terms were accepted Example: 1.00 USD.
        terms_version (str): The version of the online terms that was accepted Example: 2026-12-15.
    """

    accepted_by_user_id: str
    on_demand_rate: str
    terms_version: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        accepted_by_user_id = self.accepted_by_user_id

        on_demand_rate = self.on_demand_rate

        terms_version = self.terms_version

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "accepted_by_user_id": accepted_by_user_id,
                "on_demand_rate": on_demand_rate,
                "terms_version": terms_version,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        accepted_by_user_id = d.pop("accepted_by_user_id")

        on_demand_rate = d.pop("on_demand_rate")

        terms_version = d.pop("terms_version")

        audit_log_credit_terms_accepted_metadata_v2 = cls(
            accepted_by_user_id=accepted_by_user_id,
            on_demand_rate=on_demand_rate,
            terms_version=terms_version,
        )

        audit_log_credit_terms_accepted_metadata_v2.additional_properties = d
        return audit_log_credit_terms_accepted_metadata_v2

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
