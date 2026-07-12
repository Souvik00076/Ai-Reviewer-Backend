from typing import Any

from app.dtos.webhook_dto import PullRequestEventDTO


def parse_merge_request(payload: dict[str, Any], common: dict[str, Any]) -> PullRequestEventDTO:
    attrs = payload.get("object_attributes") or {}
    return PullRequestEventDTO(
        **common,
        action=attrs.get("action"),
        pr_number=attrs.get("iid"),
        head_sha=(attrs.get("last_commit") or {}).get("id"),
    )
