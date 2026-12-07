from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.call_routes_update_option_payload_v3_digit import (
    CallRoutesUpdateOptionPayloadV3Digit,
)

if TYPE_CHECKING:
    from ..models.call_route_path_node_payload_v3 import CallRoutePathNodePayloadV3


T = TypeVar("T", bound="CallRoutesUpdateOptionPayloadV3")


@_attrs_define(kw_only=True)
class CallRoutesUpdateOptionPayloadV3:
    """
    Example:
        {'digit': '1', 'path': [{'id': '01FCNDV6P870EA6S7TK1DSYDG0', 'level': {'targets': [{'id': 'lawrencejones',
            'interruption_level': 'high', 'schedule_mode': 'currently_on_call', 'selected_rota_id':
            '01FCNDV6P870EA6S7TK1DSYDG0', 'type': 'schedule'}]}, 'type': 'level', 'voicemail': {'greeting_text': 'Sorry, no
            one is available to take your call. Please leave a message after the tone. This call will be recorded.'}}],
            'prompt': 'For an urgent production outage, press 1'}

    Attributes:
        digit (CallRoutesUpdateOptionPayloadV3Digit): The keypad digit a caller presses to choose this option Example:
            1.
        path (list[CallRoutePathNodePayloadV3]): Who to page when a caller chooses this option Example: [{'id':
            '01FCNDV6P870EA6S7TK1DSYDG0', 'level': {'targets': [{'id': 'lawrencejones', 'interruption_level': 'high',
            'schedule_mode': 'currently_on_call', 'selected_rota_id': '01FCNDV6P870EA6S7TK1DSYDG0', 'type': 'schedule'}]},
            'type': 'level', 'voicemail': {'greeting_text': 'Sorry, no one is available to take your call. Please leave a
            message after the tone. This call will be recorded.'}}].
        prompt (str): What we read out to offer this option, via text-to-speech in the route's language, exactly as
            written Example: For an urgent production outage, press 1.
    """

    digit: CallRoutesUpdateOptionPayloadV3Digit
    path: list[CallRoutePathNodePayloadV3]
    prompt: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        digit = self.digit.value

        path = []
        for path_item_data in self.path:
            path_item = path_item_data.to_dict()
            path.append(path_item)

        prompt = self.prompt

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "digit": digit,
                "path": path,
                "prompt": prompt,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.call_route_path_node_payload_v3 import (
            CallRoutePathNodePayloadV3,
        )

        d = dict(src_dict)
        digit = CallRoutesUpdateOptionPayloadV3Digit(d.pop("digit"))

        path = []
        _path = d.pop("path")
        for path_item_data in _path:
            path_item = CallRoutePathNodePayloadV3.from_dict(path_item_data)

            path.append(path_item)

        prompt = d.pop("prompt")

        call_routes_update_option_payload_v3 = cls(
            digit=digit,
            path=path,
            prompt=prompt,
        )

        call_routes_update_option_payload_v3.additional_properties = d
        return call_routes_update_option_payload_v3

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
