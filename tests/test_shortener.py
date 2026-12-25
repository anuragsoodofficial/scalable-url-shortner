import pytest

from app.shortener import (
    CodeGenerationError,
    InvalidUrlError,
    URLShortener,
    generate_code,
)


def test_code_length():
    assert len(generate_code()) == 6


def test_code_characters():
    assert generate_code().isalnum()


def test_shorten_url():
    shortener = URLShortener()

    link = shortener.shorten("https://example.com")

    assert len(link.code) == 6
    assert link.original_url == "https://example.com"


def test_resolve_url():
    shortener = URLShortener()

    link = shortener.shorten("https://example.com")

    assert shortener.resolve(link.code) == link.original_url


def test_unknown_code():
    shortener = URLShortener()

    assert shortener.resolve("unknown") is None


def test_invalid_url():
    shortener = URLShortener()

    with pytest.raises(InvalidUrlError):
        shortener.shorten("invalid-url")

def test_code_collision():
    codes = iter(["abc123", "abc123", "xyz789"])

    shortener = URLShortener(
        code_factory=lambda: next(codes)
    )

    first = shortener.shorten("https://example.com")
    second = shortener.shorten("https://collexium.store")

    assert first.code == "abc123"
    assert second.code == "xyz789"


def test_collision_retry_limit():
    shortener = URLShortener(
        code_factory=lambda: "abc123"
    )

    shortener.shorten("https://example.com")

    with pytest.raises(CodeGenerationError):
        shortener.shorten("https://collexium.store")