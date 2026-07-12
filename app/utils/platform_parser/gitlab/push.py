from typing import Any

from app.dtos.webhook_dto import PushEventDTO


def parse_push(payload: dict[str, Any], common: dict[str, Any]) -> PushEventDTO:
    return PushEventDTO(
        **common,
        ref=payload.get("ref"),
        before_sha=payload.get("before"),
        after_sha=payload.get("after"),
        commit_count=len(payload.get("commits") or []),
    )
