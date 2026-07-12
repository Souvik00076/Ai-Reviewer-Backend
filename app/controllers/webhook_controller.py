import json

from fastapi import APIRouter, BackgroundTasks, HTTPException, Request, status

from app.lib import config
from app.services.webhook_service import webhook_service
from app.utils.platform_parser import github_parser, gitlab_parser
from app.utils.webhook_verify import verify_github_signature, verify_gitlab_token

router = APIRouter(prefix="/webhooks", tags=["webhooks"])


@router.post("/github", status_code=status.HTTP_204_NO_CONTENT)
async def github_webhook(request: Request, background_tasks: BackgroundTasks):
    body = await request.body()
    signature = request.headers.get("X-Hub-Signature-256")
    if not verify_github_signature(config.GITHUB_WEBHOOK_SECRET, body, signature):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid signature")
    event = github_parser.parse(request.headers, json.loads(body))
    if event is not None:
        background_tasks.add_task(webhook_service.handle_event, event)


@router.post("/gitlab", status_code=status.HTTP_204_NO_CONTENT)
async def gitlab_webhook(request: Request, background_tasks: BackgroundTasks):
    token = request.headers.get("X-Gitlab-Token")
    if not verify_gitlab_token(config.GITLAB_WEBHOOK_SECRET, token):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid token")
    event = gitlab_parser.parse(request.headers, await request.json())
    if event is not None:
        background_tasks.add_task(webhook_service.handle_event, event)
