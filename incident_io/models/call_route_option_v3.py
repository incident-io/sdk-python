from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.call_route_option_v3_digit import CallRouteOptionV3Digit

if TYPE_CHECKING:
    from ..models.call_route_path_node_v3 import CallRoutePathNodeV3


T = TypeVar("T", bound="CallRouteOptionV3")


@_attrs_define(kw_only=True)
class CallRouteOptionV3:
    """One entry in a call route's phone-tree menu: the digit a caller presses, the
    prompt we read out to offer it, and who we page when they choose it.

        Example:
            {'digit': '1', 'id': '01FCNDV6P870EA6S7TK1DSYDG0', 'path': [{'id': '01FCNDV6P870EA6S7TK1DSYDG0', 'level':
                {'targets': [{'id': 'lawrencejones', 'interruption_level': 'high', 'schedule_mode': 'currently_on_call',
                'selected_rota_id': '01FCNDV6P870EA6S7TK1DSYDG0', 'type': 'schedule'}]}, 'type': 'level', 'voicemail':
                {'greeting_text': 'Sorry, no one is available to take your call. Please leave a message after the tone. This
                call will be recorded.'}}], 'prompt': 'For an urgent production outage, press 1'}

        Attributes:
            digit (CallRouteOptionV3Digit): The keypad digit a caller presses to choose this option Example: 1.
            id (str): Unique identifier for this option Example: 01FCNDV6P870EA6S7TK1DSYDG0.
            path (list[CallRoutePathNodeV3]): Who we page when a caller chooses this option Example: [{'id':
                '01FCNDV6P870EA6S7TK1DSYDG0', 'level': {'targets': [{'id': 'lawrencejones', 'interruption_level': 'high',
                'schedule_mode': 'currently_on_call', 'selected_rota_id': '01FCNDV6P870EA6S7TK1DSYDG0', 'type': 'schedule'}]},
                'type': 'level', 'voicemail': {'greeting_text': 'Sorry, no one is available to take your call. Please leave a
                message after the tone. This call will be recorded.'}}].
            prompt (str): What we read out to offer this option, via text-to-speech in the route's language, exactly as
                written Example: For an urgent production outage, press 1.
    """

    digit: CallRouteOptionV3Digit
    id: str
    path: list[CallRoutePathNodeV3]
    prompt: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        digit = self.digit.value

        id = self.id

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
                "id": id,
                "path": path,
                "prompt": prompt,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.call_route_path_node_v3 import (
            CallRoutePathNodeV3,
        )

        d = dict(src_dict)
        digit = CallRouteOptionV3Digit(d.pop("digit"))

        id = d.pop("id")

        path = []
        _path = d.pop("path")
        for path_item_data in _path:
            path_item = CallRoutePathNodeV3.from_dict(path_item_data)

            path.append(path_item)

        prompt = d.pop("prompt")

        call_route_option_v3 = cls(
            digit=digit,
            id=id,
            path=path,
            prompt=prompt,
        )

        call_route_option_v3.additional_properties = d
        return call_route_option_v3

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
