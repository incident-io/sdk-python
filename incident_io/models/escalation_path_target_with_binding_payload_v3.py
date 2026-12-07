from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.escalation_path_target_with_binding_payload_v3_interruption_level import (
    EscalationPathTargetWithBindingPayloadV3InterruptionLevel,
)
from ..models.escalation_path_target_with_binding_payload_v3_schedule_mode import (
    EscalationPathTargetWithBindingPayloadV3ScheduleMode,
)
from ..models.escalation_path_target_with_binding_payload_v3_type import (
    EscalationPathTargetWithBindingPayloadV3Type,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.engine_param_binding_payload_v3 import EngineParamBindingPayloadV3


T = TypeVar("T", bound="EscalationPathTargetWithBindingPayloadV3")


@_attrs_define(kw_only=True)
class EscalationPathTargetWithBindingPayloadV3:
    """
    Example:
        {'binding': {'array_value': [{'literal': 'SEV123', 'reference': 'incident.severity'}], 'value': {'literal':
            'SEV123', 'reference': 'incident.severity'}}, 'id': '01FCNDV6P870EA6S7TK1DSYDG0', 'interruption_level': 'high',
            'schedule_mode': 'currently_on_call', 'selected_rota_id': '01FCNDV6P870EA6S7TK1DSYDG0', 'type': 'schedule'}

    Attributes:
        interruption_level (EscalationPathTargetWithBindingPayloadV3InterruptionLevel): How we interrupt this target
            when we notify them: high or low Example: high.
        type_ (EscalationPathTargetWithBindingPayloadV3Type): Controls what type of entity this target identifies, such
            as EscalationPolicy or User Example: schedule.
        binding (EngineParamBindingPayloadV3 | Unset):  Example: {'array_value': [{'literal': 'SEV123', 'reference':
            'incident.severity'}], 'value': {'literal': 'SEV123', 'reference': 'incident.severity'}}.
        id (str | Unset): Uniquely identifies a concrete target. Omitted when binding is set. Example:
            01FCNDV6P870EA6S7TK1DSYDG0.
        schedule_mode (EscalationPathTargetWithBindingPayloadV3ScheduleMode | Unset): Only set for schedule targets,
            this specifies which users to fetch from the schedule. Example: currently_on_call.
        selected_rota_id (str | Unset): For schedule targets, identifies which rota on the schedule the schedule_mode
            applies to. Example: 01FCNDV6P870EA6S7TK1DSYDG0.
    """

    interruption_level: EscalationPathTargetWithBindingPayloadV3InterruptionLevel
    type_: EscalationPathTargetWithBindingPayloadV3Type
    binding: EngineParamBindingPayloadV3 | Unset = UNSET
    id: str | Unset = UNSET
    schedule_mode: EscalationPathTargetWithBindingPayloadV3ScheduleMode | Unset = UNSET
    selected_rota_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        interruption_level = self.interruption_level.value

        type_ = self.type_.value

        binding: dict[str, Any] | Unset = UNSET
        if not isinstance(self.binding, Unset):
            binding = self.binding.to_dict()

        id = self.id

        schedule_mode: str | Unset = UNSET
        if not isinstance(self.schedule_mode, Unset):
            schedule_mode = self.schedule_mode.value

        selected_rota_id = self.selected_rota_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "interruption_level": interruption_level,
                "type": type_,
            }
        )
        if binding is not UNSET:
            field_dict["binding"] = binding
        if id is not UNSET:
            field_dict["id"] = id
        if schedule_mode is not UNSET:
            field_dict["schedule_mode"] = schedule_mode
        if selected_rota_id is not UNSET:
            field_dict["selected_rota_id"] = selected_rota_id

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.engine_param_binding_payload_v3 import (
            EngineParamBindingPayloadV3,
        )

        d = dict(src_dict)
        interruption_level = EscalationPathTargetWithBindingPayloadV3InterruptionLevel(
            d.pop("interruption_level")
        )

        type_ = EscalationPathTargetWithBindingPayloadV3Type(d.pop("type"))

        _binding = d.pop("binding", UNSET)
        binding: EngineParamBindingPayloadV3 | Unset
        if isinstance(_binding, Unset):
            binding = UNSET
        else:
            binding = EngineParamBindingPayloadV3.from_dict(_binding)

        id = d.pop("id", UNSET)

        _schedule_mode = d.pop("schedule_mode", UNSET)
        schedule_mode: EscalationPathTargetWithBindingPayloadV3ScheduleMode | Unset
        if isinstance(_schedule_mode, Unset):
            schedule_mode = UNSET
        else:
            schedule_mode = EscalationPathTargetWithBindingPayloadV3ScheduleMode(
                _schedule_mode
            )

        selected_rota_id = d.pop("selected_rota_id", UNSET)

        escalation_path_target_with_binding_payload_v3 = cls(
            interruption_level=interruption_level,
            type_=type_,
            binding=binding,
            id=id,
            schedule_mode=schedule_mode,
            selected_rota_id=selected_rota_id,
        )

        escalation_path_target_with_binding_payload_v3.additional_properties = d
        return escalation_path_target_with_binding_payload_v3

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
