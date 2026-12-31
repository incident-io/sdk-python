from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="StatusPagesLinkIncidentsToStatusPageIncidentPayloadV2")


@_attrs_define(kw_only=True)
class StatusPagesLinkIncidentsToStatusPageIncidentPayloadV2:
    """
    Example:
        {'incident_ids': ['01FDAG4SAP5TYPT98WGR2N7W91']}

    Attributes:
        incident_ids (list[str]): IDs of the incidents to link Example: ['01FDAG4SAP5TYPT98WGR2N7W91'].
    """

    incident_ids: list[str]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        incident_ids = self.incident_ids

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "incident_ids": incident_ids,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        incident_ids = cast(list[str], d.pop("incident_ids"))

        status_pages_link_incidents_to_status_page_incident_payload_v2 = cls(
            incident_ids=incident_ids,
        )

        status_pages_link_incidents_to_status_page_incident_payload_v2.additional_properties = d
        return status_pages_link_incidents_to_status_page_incident_payload_v2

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
