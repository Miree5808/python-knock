from collections.abc import Generator
from contextlib import contextmanager
from types import TracebackType


class Section:
    def __init__(self, log: list[str], name: str) -> None:
        self.log = log
        self.name = name

    def __enter__(self) -> None:
        self.log.append(f"開始: {self.name}")

    def __exit__(
        self,
        exc_type: type[BaseException] | None,
        exc_value: BaseException | None,
        traceback: TracebackType | None,
    ) -> None:
        self.log.append(f"終了: {self.name}")


@contextmanager
def temporary_value[K, V](data: dict[K, V], key: K, value: V) -> Generator[None]:
    existed = key in data
    if existed:
        old = data[key]
    data[key] = value
    try:
        yield
    finally:
        if existed:
            data[key] = old
        else:
            data.pop(key, None)
