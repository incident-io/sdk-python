from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="WorkflowFailureNotificationConfigV2")


@_attrs_define(kw_only=True)
class WorkflowFailureNotificationConfigV2:
    """
    Example:
        {'chat_channel_ids': ['C02AW36C1M5'], 'email_addresses': ['ops@example.com'], 'notify_admins_and_owners': True,
            'use_organization_defaults': False}

    Attributes:
        use_organization_defaults (bool): If true, the workflow posts to your organization's default failure
            notification channel and emails every admin and owner, and we ignore the other fields. If false, the other
            fields replace those defaults. Example: False.
        chat_channel_ids (list[str] | Unset): Slack channel IDs to post to, up to 10. An empty list posts to no channel.
            Example: ['C02AW36C1M5'].
        email_addresses (list[str] | Unset): Email addresses to notify, up to 20 Example: ['ops@example.com'].
        notify_admins_and_owners (bool | Unset): Whether we email every admin and owner. Defaults to true. On a private
            incident, we only email the admins and owners who can see it. Example: True.
    """

    use_organization_defaults: bool
    chat_channel_ids: list[str] | Unset = UNSET
    email_addresses: list[str] | Unset = UNSET
    notify_admins_and_owners: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        use_organization_defaults = self.use_organization_defaults

        chat_channel_ids: list[str] | Unset = UNSET
        if not isinstance(self.chat_channel_ids, Unset):
            chat_channel_ids = self.chat_channel_ids

        email_addresses: list[str] | Unset = UNSET
        if not isinstance(self.email_addresses, Unset):
            email_addresses = self.email_addresses

        notify_admins_and_owners = self.notify_admins_and_owners

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "use_organization_defaults": use_organization_defaults,
            }
        )
        if chat_channel_ids is not UNSET:
            field_dict["chat_channel_ids"] = chat_channel_ids
        if email_addresses is not UNSET:
            field_dict["email_addresses"] = email_addresses
        if notify_admins_and_owners is not UNSET:
            field_dict["notify_admins_and_owners"] = notify_admins_and_owners

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        use_organization_defaults = d.pop("use_organization_defaults")

        chat_channel_ids = cast(list[str], d.pop("chat_channel_ids", UNSET))

        email_addresses = cast(list[str], d.pop("email_addresses", UNSET))

        notify_admins_and_owners = d.pop("notify_admins_and_owners", UNSET)

        workflow_failure_notification_config_v2 = cls(
            use_organization_defaults=use_organization_defaults,
            chat_channel_ids=chat_channel_ids,
            email_addresses=email_addresses,
            notify_admins_and_owners=notify_admins_and_owners,
        )

        workflow_failure_notification_config_v2.additional_properties = d
        return workflow_failure_notification_config_v2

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
