from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.escalation_path_target_v3_interruption_level import (
    EscalationPathTargetV3InterruptionLevel,
)
from ..models.escalation_path_target_v3_schedule_mode import (
    EscalationPathTargetV3ScheduleMode,
)
from ..models.escalation_path_target_v3_type import EscalationPathTargetV3Type
from ..types import UNSET, Unset

T = TypeVar("T", bound="EscalationPathTargetV3")


@_attrs_define(kw_only=True)
class EscalationPathTargetV3:
    """
    Example:
        {'id': 'lawrencejones', 'interruption_level': 'high', 'schedule_mode': 'currently_on_call', 'selected_rota_id':
            '01FCNDV6P870EA6S7TK1DSYDG0', 'type': 'schedule'}

    Attributes:
        id (str): Uniquely identifies an entity of this type Example: lawrencejones.
        interruption_level (EscalationPathTargetV3InterruptionLevel): How we interrupt this target when we notify them:
            high or low Example: high.
        type_ (EscalationPathTargetV3Type): Controls what type of entity this target identifies, such as
            EscalationPolicy or User Example: schedule.
        schedule_mode (EscalationPathTargetV3ScheduleMode | Unset): Only set for schedule targets, this specifies which
            users to fetch from the schedule. Use currently_on_call to notify whoever is on call right now across the
            schedule, all_users to notify every user attached to the schedule, or all_users_for_rota /
            currently_on_call_for_rota / next_on_call_for_rota to scope to a specific rota (in which case selected_rota_id
            is required). next_on_call notifies whoever is next on call across the schedule. Example: currently_on_call.
        selected_rota_id (str | Unset): For schedule targets, identifies which rota on the schedule the schedule_mode
            applies to. Required when schedule_mode is all_users_for_rota, currently_on_call_for_rota, or
            next_on_call_for_rota; must be omitted for other schedule_mode values. Example: 01FCNDV6P870EA6S7TK1DSYDG0.
    """

    id: str
    interruption_level: EscalationPathTargetV3InterruptionLevel
    type_: EscalationPathTargetV3Type
    schedule_mode: EscalationPathTargetV3ScheduleMode | Unset = UNSET
    selected_rota_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        interruption_level = self.interruption_level.value

        type_ = self.type_.value

        schedule_mode: str | Unset = UNSET
        if not isinstance(self.schedule_mode, Unset):
            schedule_mode = self.schedule_mode.value

        selected_rota_id = self.selected_rota_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "interruption_level": interruption_level,
                "type": type_,
            }
        )
        if schedule_mode is not UNSET:
            field_dict["schedule_mode"] = schedule_mode
        if selected_rota_id is not UNSET:
            field_dict["selected_rota_id"] = selected_rota_id

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        id = d.pop("id")

        interruption_level = EscalationPathTargetV3InterruptionLevel(
            d.pop("interruption_level")
        )

        type_ = EscalationPathTargetV3Type(d.pop("type"))

        _schedule_mode = d.pop("schedule_mode", UNSET)
        schedule_mode: EscalationPathTargetV3ScheduleMode | Unset
        if isinstance(_schedule_mode, Unset):
            schedule_mode = UNSET
        else:
            schedule_mode = EscalationPathTargetV3ScheduleMode(_schedule_mode)

        selected_rota_id = d.pop("selected_rota_id", UNSET)

        escalation_path_target_v3 = cls(
            id=id,
            interruption_level=interruption_level,
            type_=type_,
            schedule_mode=schedule_mode,
            selected_rota_id=selected_rota_id,
        )

        escalation_path_target_v3.additional_properties = d
        return escalation_path_target_v3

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
