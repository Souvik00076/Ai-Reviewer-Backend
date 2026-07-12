from abc import ABC, abstractmethod
from typing import Any, Callable, Mapping

from app.dtos.webhook_dto import BaseWebhookEventDTO

# (raw payload, common fields) -> neutral event DTO
EventHandler = Callable[[dict[str, Any], dict[str, Any]], BaseWebhookEventDTO]


class PlatformParser(ABC):
    """Template method over a registry of per-event handlers.

    Subclasses only say how to identify the event kind and extract the common
    fields; each event kind's payload mapping lives in its own handler, so new
    kinds are added by registration, never by editing existing parsers.
    """

    def __init__(self, handlers: dict[str, EventHandler]) -> None:
        self._handlers = handlers

    @abstractmethod
    def event_kind(self, headers: Mapping[str, str], payload: dict[str, Any]) -> str | None:
        """Which kind of event this request is, in the platform's own vocabulary."""

    @abstractmethod
    def common_fields(self, payload: dict[str, Any]) -> dict[str, Any]:
        """The BaseWebhookEventDTO fields: platform, repo_full_name, sender."""

    def parse(
        self, headers: Mapping[str, str], payload: dict[str, Any]
    ) -> BaseWebhookEventDTO | None:
        kind = self.event_kind(headers, payload)
        handler = self._handlers.get(kind) if kind else None
        if handler is None:
            return None
        return handler(payload, self.common_fields(payload))
