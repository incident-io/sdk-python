from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="AuditLogMobileSessionLifetimeSettingUpdatedMetadataV2")


@_attrs_define(kw_only=True)
class AuditLogMobileSessionLifetimeSettingUpdatedMetadataV2:
    """
    Example:
        {'lifetime_days': '90'}

    Attributes:
        lifetime_days (str | Unset): How many days a mobile session lasts without use after the update, empty when
            mobile sessions never expire Example: 90.
    """

    lifetime_days: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        lifetime_days = self.lifetime_days

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if lifetime_days is not UNSET:
            field_dict["lifetime_days"] = lifetime_days

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        lifetime_days = d.pop("lifetime_days", UNSET)

        audit_log_mobile_session_lifetime_setting_updated_metadata_v2 = cls(
            lifetime_days=lifetime_days,
        )

        audit_log_mobile_session_lifetime_setting_updated_metadata_v2.additional_properties = d
        return audit_log_mobile_session_lifetime_setting_updated_metadata_v2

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
