import pytest

from app.validators import is_valid_url


@pytest.mark.parametrize(
    "url, expected",
    [
        ("https://google.com", True),
        ("http://example.com", True),
        ("https://collexium.store", True),
        ("google.com", False),
        ("ftp://example.com", False),
        ("https://", False),
        ("https://example.com:99999", False),
        ("https://example.com/a b", False),
        ("", False),
    ],
)
def test_url_validation(url: str, expected: bool):
    assert is_valid_url(url) == expected