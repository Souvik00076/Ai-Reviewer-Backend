import logging

from app.dtos.webhook_dto import BaseWebhookEventDTO, PullRequestEventDTO, PushEventDTO

logger = logging.getLogger("uvicorn.error")

# GitHub: opened / synchronize / reopened; GitLab: open / update / reopen
REVIEW_ACTIONS = {"opened", "synchronize", "reopened", "open", "update", "reopen"}


class WebhookService:
    def handle_event(self, event: BaseWebhookEventDTO) -> None:
        match event:
            case PullRequestEventDTO(action=action) if action in REVIEW_ACTIONS:
                self._enqueue_review(event)
            case PushEventDTO():
                self._analyze_push(event)
            case _:
                logger.info(
                    "Ignoring %s %s", event.platform.value, type(event).__name__
                )

    def _enqueue_review(self, event: PullRequestEventDTO) -> None:
        # Placeholder: this is where the AI review job will be kicked off.
        logger.info(
            "Review queued: %s %s #%s @ %s",
            event.platform.value,
            event.repo_full_name,
            event.pr_number,
            event.head_sha,
        )

    def _analyze_push(self, event: PushEventDTO) -> None:
        # Placeholder: push analysis will go here.
        logger.info(
            "Push received: %s %s %s (%s commits, %s -> %s)",
            event.platform.value,
            event.repo_full_name,
            event.ref,
            event.commit_count,
            event.before_sha,
            event.after_sha,
        )


webhook_service = WebhookService()
