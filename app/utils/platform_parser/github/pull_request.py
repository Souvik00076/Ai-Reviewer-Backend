from typing import Any

from app.dtos.webhook_dto import PullRequestEventDTO


def parse_pull_request(payload: dict[str, Any], common: dict[str, Any]) -> PullRequestEventDTO:
    pr = payload.get("pull_request") or {}
    return PullRequestEventDTO(
        **common,
        action=payload.get("action"),
        pr_number=pr.get("number"),
        head_sha=(pr.get("head") or {}).get("sha"),
    )
