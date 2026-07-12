from pydantic import BaseModel

from app.types.platform import Platform


class BaseWebhookEventDTO(BaseModel):
    """Fields every webhook event has, regardless of platform or kind."""

    platform: Platform
    repo_full_name: str | None = None
    sender: str | None = None


class PullRequestEventDTO(BaseWebhookEventDTO):
    action: str | None = None
    pr_number: int | None = None
    head_sha: str | None = None


class PushEventDTO(BaseWebhookEventDTO):
    ref: str | None = None
    before_sha: str | None = None
    after_sha: str | None = None
    commit_count: int = 0
