"""Composition root: the ONLY place that changes when a new event kind or platform is added."""

from app.utils.platform_parser.base import EventHandler, PlatformParser
from app.utils.platform_parser.github import GithubParser
from app.utils.platform_parser.github.pull_request import parse_pull_request
from app.utils.platform_parser.github.push import parse_push as parse_github_push
from app.utils.platform_parser.gitlab import GitlabParser
from app.utils.platform_parser.gitlab.merge_request import parse_merge_request
from app.utils.platform_parser.gitlab.push import parse_push as parse_gitlab_push

github_parser: PlatformParser = GithubParser(
    handlers={
        "pull_request": parse_pull_request,
        "push": parse_github_push,
    }
)

gitlab_parser: PlatformParser = GitlabParser(
    handlers={
        "merge_request": parse_merge_request,
        "push": parse_gitlab_push,
    }
)

__all__ = ["EventHandler", "PlatformParser", "github_parser", "gitlab_parser"]
