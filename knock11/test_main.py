import pytest

from knock11.main import InvalidUrlError, UrlParts, build_url, parse_url


@pytest.mark.parametrize(
    "url, expected",
    [
        (
            "http://example.com/users",
            UrlParts("http", "example.com", 80, "/users", {}),
        ),
        (
            "https://example.com/users",
            UrlParts("https", "example.com", 443, "/users", {}),
        ),
        (
            "http://localhost:8000/items",
            UrlParts("http", "localhost", 8000, "/items", {}),
        ),
        (
            "https://example.com",
            UrlParts("https", "example.com", 443, "/", {}),
        ),
        (
            "https://example.com/users?page=2&sort=name",
            UrlParts(
                "https", "example.com", 443, "/users", {"page": "2", "sort": "name"}
            ),
        ),
        (
            "https://example.com/search?q=%E7%8C%AB&tag=",
            UrlParts("https", "example.com", 443, "/search", {"q": "猫", "tag": ""}),
        ),
        (
            "https://example.com/items?a=1&a=2",
            UrlParts("https", "example.com", 443, "/items", {"a": "2"}),
        ),
    ],
)
def test_parse_url_1(url, expected):
    assert parse_url(url) == expected


@pytest.mark.parametrize(
    "url",
    [
        "ftp://example.com/file",
        "example.com/users",
        "https:///users",
    ],
)
def test_parse_url_invalid(url):
    with pytest.raises(InvalidUrlError):
        parse_url(url)


@pytest.mark.parametrize(
    "base, path, params, expected",
    [
        (
            "https://example.com",
            "/users",
            {"page": "2"},
            "https://example.com/users?page=2",
        ),
        (
            "https://example.com/",
            "/users",
            {},
            "https://example.com/users",
        ),
        (
            "https://example.com",
            "search",
            {"q": "黒 猫"},
            "https://example.com/search?q=%E9%BB%92+%E7%8C%AB",
        ),
        (
            "https://example.com/",
            "items",
            {"color": "red", "size": "M"},
            "https://example.com/items?color=red&size=M",
        ),
        (
            "http://localhost:8000",
            "/items",
            {},
            "http://localhost:8000/items",
        ),
    ],
)
def test_build_url(base, path, params, expected):
    assert build_url(base, path, params) == expected
