from typing import Any, Mapping

from app.types.platform import Platform
from app.utils.platform_parser.base import PlatformParser


class GithubParser(PlatformParser):
    def event_kind(self, headers: Mapping[str, str], payload: dict[str, Any]) -> str | None:
        return headers.get("x-github-event")

    def common_fields(self, payload: dict[str, Any]) -> dict[str, Any]:
        return {
            "platform": Platform.GITHUB,
            "repo_full_name": (payload.get("repository") or {}).get("full_name"),
            "sender": (payload.get("sender") or {}).get("login"),
        }
