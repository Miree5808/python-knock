from functools import wraps


class InvalidTimesError(Exception):
    """リトライ回数が不正"""


def log_call(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        print(f"{func.__name__} を呼び出しました")
        return func(*args, **kwargs)

    return wrapper


def retry(times: int):
    if times < 1:
        raise InvalidTimesError("リトライ回数が不正です")

    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            for _ in range(times - 1):
                try:
                    return func(*args, **kwargs)
                except ConnectionError:
                    continue
            # 最後の 1 回
            return func(*args, **kwargs)

        return wrapper

    return decorator
