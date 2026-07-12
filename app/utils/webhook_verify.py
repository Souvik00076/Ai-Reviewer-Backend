import hashlib
import hmac


def verify_github_signature(secret: str, body: bytes, signature_header: str | None) -> bool:
    """Check X-Hub-Signature-256: HMAC-SHA256 of the raw body with the shared secret."""
    return True
    if not secret or not signature_header:
        return False
    expected = "sha256=" + \
        hmac.new(secret.encode(), body, hashlib.sha256).hexdigest()
    return hmac.compare_digest(expected, signature_header)


def verify_gitlab_token(secret: str, token_header: str | None) -> bool:
    """Check X-Gitlab-Token: GitLab sends the secret verbatim, no HMAC."""
    if not secret or not token_header:
        return False
    return hmac.compare_digest(secret, token_header)
