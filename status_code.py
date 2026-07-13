from typing import Final

STATUS_CODES: Final[dict[int, str]] = {
    200: "OK",
    201: "Created",
    204: "No Content",

    301: "Moved Permanently",
    302: "Found",

    400: "Bad Request",
    401: "Unauthorized",
    403: "Forbidden",
    404: "Not Found",
    405: "Method Not Allowed",
    408: "Request Timeout",
    429: "Too Many Requests",

    500: "Internal Server Error",
    501: "Not Implemented",
    502: "Bad Gateway",
    503: "Service Unavailable",
    504: "Gateway Timeout",
}


def get_status_description(code: int | None) -> str:
    if code is None:
        return "-"

    return STATUS_CODES.get(code, "Unknown")