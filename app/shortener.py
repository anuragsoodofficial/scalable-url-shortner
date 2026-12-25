import secrets
import string
from collections.abc import Callable
from dataclasses import dataclass

from app.validators import is_valid_url

ALPHABET = string.ascii_letters + string.digits

class InvalidUrlError(Exception):
    pass


class CodeGenerationError(Exception):
    pass


@dataclass(frozen=True)
class ShortLink:
    code: str
    original_url: str


def generate_code(length=6):
    return ''.join(secrets.choice(ALPHABET) for _ in range(length))


class URLShortener:

    def __init__(
        self,
        code_factory: Callable[[], str] = generate_code
    ):
        self.links: dict[str, str] = {}
        self.code_factory = code_factory

    def shorten(self, url: str) -> ShortLink:
        if not is_valid_url(url):
            raise InvalidUrlError(f"Invalid URL: {url}")

        for _ in range(5):
            code = self.code_factory()

            if code not in self.links:
                self.links[code] = url
                return ShortLink(code=code, original_url=url)

        raise CodeGenerationError(
            "Failed to generate a unique code."
        )

    def resolve(self, code: str) -> str | None:
        return self.links.get(code)