"""Exception hierarchy for the FortiOS (FortiGate) REST API v2 client."""

from __future__ import annotations

from typing import Any


class FortiGateApiError(Exception):
    """Base exception for FortiGate API errors."""

    def __init__(
        self,
        message: str,
        *,
        status_code: int | None = None,
        response_body: Any = None,
        request_url: str | None = None,
        cli_error: str | None = None,
        error_code: int | str | None = None,
        error: str | None = None,
        code: int | str | None = None,
    ) -> None:
        super().__init__(message)
        self.message = message
        self.status_code = status_code
        self.response_body = response_body
        self.request_url = request_url
        self.cli_error = cli_error
        self.error_code = error_code
        self.error = error if error is not None else (str(error_code) if error_code is not None else None)
        self.code = code if code is not None else error_code


class BadRequestError(FortiGateApiError):
    """Raised on HTTP 400 Bad Request."""


class AuthenticationError(FortiGateApiError):
    """Raised on HTTP 401 Unauthorized."""


class AuthorizationError(FortiGateApiError):
    """Raised on HTTP 403 Forbidden."""


class NotFoundError(FortiGateApiError):
    """Raised on HTTP 404 Not Found."""


class MethodNotAllowedError(FortiGateApiError):
    """Raised on HTTP 405 Method Not Allowed."""


class ConflictError(FortiGateApiError):
    """Raised on HTTP 409 Conflict."""


class UnprocessableEntityError(FortiGateApiError):
    """Raised on HTTP 422 Unprocessable Entity."""


class RateLimitError(FortiGateApiError):
    """Raised on HTTP 429 Too Many Requests."""

    def __init__(
        self,
        message: str,
        *,
        status_code: int | None = 429,
        response_body: Any = None,
        request_url: str | None = None,
        cli_error: str | None = None,
        error_code: int | str | None = None,
        error: str | None = None,
        code: int | str | None = None,
        retry_after: float | None = None,
    ) -> None:
        super().__init__(
            message,
            status_code=status_code,
            response_body=response_body,
            request_url=request_url,
            cli_error=cli_error,
            error_code=error_code,
            error=error,
            code=code,
        )
        self.retry_after = retry_after


class InternalServerError(FortiGateApiError):
    """Raised on HTTP 500 Internal Server Error."""


class BadGatewayError(FortiGateApiError):
    """Raised on HTTP 502 Bad Gateway."""


class ServiceUnavailableError(FortiGateApiError):
    """Raised on HTTP 503 Service Unavailable."""


class GatewayTimeoutError(FortiGateApiError):
    """Raised on HTTP 504 Gateway Timeout."""


class FortiGateConnectionError(FortiGateApiError):
    """Raised when a network/connection error occurs."""


class FortiGateTimeoutError(FortiGateApiError):
    """Raised when an HTTP request times out."""


STATUS_EXCEPTION_MAP: dict[int, type[FortiGateApiError]] = {
    400: BadRequestError,
    401: AuthenticationError,
    403: AuthorizationError,
    404: NotFoundError,
    405: MethodNotAllowedError,
    409: ConflictError,
    422: UnprocessableEntityError,
    429: RateLimitError,
    500: InternalServerError,
    502: BadGatewayError,
    503: ServiceUnavailableError,
    504: GatewayTimeoutError,
}


def raise_for_status(
    status_code: int,
    response_body: Any = None,
    request_url: str | None = None,
    *,
    retry_after: float | None = None,
) -> None:
    """Raise a typed `FortiGateApiError` for 4xx/5xx HTTP status codes or HTTP 200 error bodies."""
    if status_code < 400:
        if not isinstance(response_body, dict):
            return
        nested_status = response_body.get("http_status")
        if isinstance(nested_status, int) and not isinstance(nested_status, bool) and nested_status >= 400:
            status_code = nested_status
        elif response_body.get("status") != "error":
            return

    exc_cls = STATUS_EXCEPTION_MAP.get(status_code, FortiGateApiError)
    detail = ""
    cli_error: str | None = None
    error_code: int | str | None = None
    error: str | None = None
    code: int | str | None = None
    if isinstance(response_body, dict):
        raw_cli = response_body.get("cli_error")
        if raw_cli not in (None, ""):
            cli_error = str(raw_cli)
        raw_error = response_body.get("error")
        if raw_error not in (None, ""):
            error_code = raw_error
            error = str(raw_error)
        raw_code = response_body.get("code", raw_error)
        if isinstance(raw_code, (int, str)) and not isinstance(raw_code, bool):
            code = raw_code
        detail = str(raw_cli or response_body.get("message") or raw_error or response_body.get("detail") or "")
    elif isinstance(response_body, str) and response_body:
        detail = response_body[:300]

    msg = f"HTTP {status_code}"
    if detail:
        msg = f"{msg}: {detail}"
    if request_url:
        msg = f"{msg} ({request_url})"

    if exc_cls is RateLimitError:
        raise RateLimitError(
            msg,
            status_code=status_code,
            response_body=response_body,
            request_url=request_url,
            cli_error=cli_error,
            error_code=error_code,
            error=error,
            code=code,
            retry_after=retry_after,
        )

    raise exc_cls(
        msg,
        status_code=status_code,
        response_body=response_body,
        request_url=request_url,
        cli_error=cli_error,
        error_code=error_code,
        error=error,
        code=code,
    )


__all__ = [
    "STATUS_EXCEPTION_MAP",
    "AuthenticationError",
    "AuthorizationError",
    "BadGatewayError",
    "BadRequestError",
    "ConflictError",
    "FortiGateApiError",
    "FortiGateConnectionError",
    "FortiGateTimeoutError",
    "GatewayTimeoutError",
    "InternalServerError",
    "MethodNotAllowedError",
    "NotFoundError",
    "RateLimitError",
    "ServiceUnavailableError",
    "UnprocessableEntityError",
    "raise_for_status",
]
