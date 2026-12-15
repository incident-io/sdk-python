from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.bulk_upsert_entry_payload_v3 import BulkUpsertEntryPayloadV3


T = TypeVar("T", bound="CatalogBulkUpsertEntriesPayloadV3")


@_attrs_define(kw_only=True)
class CatalogBulkUpsertEntriesPayloadV3:
    """
    Example:
        {'catalog_type_id': '01GW2G3V0S59R238FAHPDS1R66', 'entries': [{'aliases': ['lawrence@incident.io', 'lawrence'],
            'attribute_values': {'abc123': {'array_value': [{'literal': 'SEV123'}], 'value': {'literal': 'SEV123'}}},
            'external_id': '761722cd-d1d7-477b-ac7e-90f9e079dc33', 'name': 'Primary On-call', 'rank': 3}, {'aliases':
            ['lawrence@incident.io', 'lawrence'], 'attribute_values': {'abc123': {'array_value': [{'literal': 'SEV123'}],
            'value': {'literal': 'SEV123'}}}, 'external_id': '761722cd-d1d7-477b-ac7e-90f9e079dc33', 'name': 'Primary On-
            call', 'rank': 3}]}

    Attributes:
        catalog_type_id (str): The unique identifier of the catalog type to upsert entries into Example:
            01GW2G3V0S59R238FAHPDS1R66.
        entries (list[BulkUpsertEntryPayloadV3]): The entries to create or update. Maximum 250 entries per request.
            Example: [{'aliases': ['lawrence@incident.io', 'lawrence'], 'attribute_values': {'abc123': {'array_value':
            [{'literal': 'SEV123'}], 'value': {'literal': 'SEV123'}}}, 'external_id':
            '761722cd-d1d7-477b-ac7e-90f9e079dc33', 'name': 'Primary On-call', 'rank': 3}, {'aliases':
            ['lawrence@incident.io', 'lawrence'], 'attribute_values': {'abc123': {'array_value': [{'literal': 'SEV123'}],
            'value': {'literal': 'SEV123'}}}, 'external_id': '761722cd-d1d7-477b-ac7e-90f9e079dc33', 'name': 'Primary On-
            call', 'rank': 3}].
    """

    catalog_type_id: str
    entries: list[BulkUpsertEntryPayloadV3]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        catalog_type_id = self.catalog_type_id

        entries = []
        for entries_item_data in self.entries:
            entries_item = entries_item_data.to_dict()
            entries.append(entries_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "catalog_type_id": catalog_type_id,
                "entries": entries,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.bulk_upsert_entry_payload_v3 import (
            BulkUpsertEntryPayloadV3,
        )

        d = dict(src_dict)
        catalog_type_id = d.pop("catalog_type_id")

        entries = []
        _entries = d.pop("entries")
        for entries_item_data in _entries:
            entries_item = BulkUpsertEntryPayloadV3.from_dict(entries_item_data)

            entries.append(entries_item)

        catalog_bulk_upsert_entries_payload_v3 = cls(
            catalog_type_id=catalog_type_id,
            entries=entries,
        )

        catalog_bulk_upsert_entries_payload_v3.additional_properties = d
        return catalog_bulk_upsert_entries_payload_v3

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
