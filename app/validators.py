from urllib.parse import urlparse


def is_valid_url(url: str) -> bool:
    if any(char.isspace() for char in url):
        return False

    try:
        parsed_url = urlparse(url)

        if parsed_url.scheme not in ("http", "https"):
            return False

        if not parsed_url.hostname:
            return False

        _ = parsed_url.port

        return True

    except ValueError:
        return False
