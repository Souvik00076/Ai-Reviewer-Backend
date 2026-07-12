from typing import Any, Mapping

from app.types.platform import Platform
from app.utils.platform_parser.base import PlatformParser


class GitlabParser(PlatformParser):
    def event_kind(self, headers: Mapping[str, str], payload: dict[str, Any]) -> str | None:
        return payload.get("object_kind")

    def common_fields(self, payload: dict[str, Any]) -> dict[str, Any]:
        return {
            "platform": Platform.GITLAB,
            "repo_full_name": (payload.get("project") or {}).get("path_with_namespace"),
            # MR events carry a "user" object; push events use top-level "user_username"
            "sender": (payload.get("user") or {}).get("username") or payload.get("user_username"),
        }
