from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="AuditLogReliabilityReviewRepositoryUpdatedMetadataV2")


@_attrs_define(kw_only=True)
class AuditLogReliabilityReviewRepositoryUpdatedMetadataV2:
    """
    Example:
        {'after_automatic_reviews': 'once_per_pull_request', 'after_draft_reviews': 'skip', 'after_no_issue_reviews':
            'skip', 'before_automatic_reviews': 'organisation_default', 'before_draft_reviews': 'organisation_default',
            'before_no_issue_reviews': 'organisation_default', 'changed': 'draft_reviews', 'reviews': 'enabled'}

    Attributes:
        reviews (str): Whether pull requests to the repository are reviewed after the change (enabled, disabled)
            Example: enabled.
        after_automatic_reviews (str | Unset): Which pushes to the repository's pull requests are reviewed after the
            change (organisation_default, every_push, once_per_pull_request) Example: once_per_pull_request.
        after_draft_reviews (str | Unset): Whether the repository's draft pull requests are reviewed after the change
            (organisation_default, review, skip) Example: skip.
        after_no_issue_reviews (str | Unset): Whether a review of the repository's pull request that finds no issues
            posts a comment after the change (organisation_default, post, skip) Example: skip.
        before_automatic_reviews (str | Unset): Which pushes to the repository's pull requests were reviewed before the
            change (organisation_default, every_push, once_per_pull_request) Example: organisation_default.
        before_draft_reviews (str | Unset): Whether the repository's draft pull requests were reviewed before the change
            (organisation_default, review, skip) Example: organisation_default.
        before_no_issue_reviews (str | Unset): Whether a review of the repository's pull request that found no issues
            posted a comment before the change (organisation_default, post, skip) Example: organisation_default.
        changed (str | Unset): Which of the repository's review settings the update changed, comma separated
            (automatic_reviews, draft_reviews, no_issue_reviews). Absent when reviews were turned on or off Example:
            draft_reviews.
    """

    reviews: str
    after_automatic_reviews: str | Unset = UNSET
    after_draft_reviews: str | Unset = UNSET
    after_no_issue_reviews: str | Unset = UNSET
    before_automatic_reviews: str | Unset = UNSET
    before_draft_reviews: str | Unset = UNSET
    before_no_issue_reviews: str | Unset = UNSET
    changed: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        reviews = self.reviews

        after_automatic_reviews = self.after_automatic_reviews

        after_draft_reviews = self.after_draft_reviews

        after_no_issue_reviews = self.after_no_issue_reviews

        before_automatic_reviews = self.before_automatic_reviews

        before_draft_reviews = self.before_draft_reviews

        before_no_issue_reviews = self.before_no_issue_reviews

        changed = self.changed

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "reviews": reviews,
            }
        )
        if after_automatic_reviews is not UNSET:
            field_dict["after_automatic_reviews"] = after_automatic_reviews
        if after_draft_reviews is not UNSET:
            field_dict["after_draft_reviews"] = after_draft_reviews
        if after_no_issue_reviews is not UNSET:
            field_dict["after_no_issue_reviews"] = after_no_issue_reviews
        if before_automatic_reviews is not UNSET:
            field_dict["before_automatic_reviews"] = before_automatic_reviews
        if before_draft_reviews is not UNSET:
            field_dict["before_draft_reviews"] = before_draft_reviews
        if before_no_issue_reviews is not UNSET:
            field_dict["before_no_issue_reviews"] = before_no_issue_reviews
        if changed is not UNSET:
            field_dict["changed"] = changed

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        reviews = d.pop("reviews")

        after_automatic_reviews = d.pop("after_automatic_reviews", UNSET)

        after_draft_reviews = d.pop("after_draft_reviews", UNSET)

        after_no_issue_reviews = d.pop("after_no_issue_reviews", UNSET)

        before_automatic_reviews = d.pop("before_automatic_reviews", UNSET)

        before_draft_reviews = d.pop("before_draft_reviews", UNSET)

        before_no_issue_reviews = d.pop("before_no_issue_reviews", UNSET)

        changed = d.pop("changed", UNSET)

        audit_log_reliability_review_repository_updated_metadata_v2 = cls(
            reviews=reviews,
            after_automatic_reviews=after_automatic_reviews,
            after_draft_reviews=after_draft_reviews,
            after_no_issue_reviews=after_no_issue_reviews,
            before_automatic_reviews=before_automatic_reviews,
            before_draft_reviews=before_draft_reviews,
            before_no_issue_reviews=before_no_issue_reviews,
            changed=changed,
        )

        audit_log_reliability_review_repository_updated_metadata_v2.additional_properties = d
        return audit_log_reliability_review_repository_updated_metadata_v2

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
