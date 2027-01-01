from dataclasses import dataclass
from urllib.parse import parse_qsl, urlencode, urlsplit

DEFAULT_PORTS = {
    "http": 80,
    "https": 443,
}


class InvalidUrlError(Exception):
    """スキームもしくはホストが不正"""


@dataclass
class UrlParts:
    scheme: str
    host: str
    port: int
    path: str
    query: dict[str, str]


def parse_url(url: str) -> UrlParts:
    parts = urlsplit(url)
    scheme = parts.scheme
    if scheme not in DEFAULT_PORTS:
        raise InvalidUrlError("スキームが対象外です")

    host = parts.hostname
    if host is None:
        raise InvalidUrlError("ホストがありません")

    port = parts.port
    if port is None:
        port = DEFAULT_PORTS[scheme]

    path = parts.path
    if not path:
        path = "/"

    query = dict(parse_qsl(parts.query, keep_blank_values=True))

    return UrlParts(
        scheme=scheme,
        host=host,
        port=port,
        path=path,
        query=query,
    )


def build_url(base: str, path: str, params: dict[str, str]) -> str:
    base_url = base.rstrip("/") + "/" + path.lstrip("/")
    if not params:
        return base_url
    return base_url + "?" + urlencode(params)
