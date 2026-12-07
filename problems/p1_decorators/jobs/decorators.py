"""Reusable wrappers for jobs.

Both functions below are placeholders so the tests can import them. PROBLEM.md
says what each one has to become.
"""


from functools import wraps


def counted(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        wrapper.calls += 1
        return func(*args, **kwargs)
    wrapper.calls = 0
    return wrapper


def retry(attempts, exceptions=(Exception,)):
    if attempts < 1:
        raise ValueError("Attempts must be at least 1")

    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(attempts):
                try:
                    return func(*args, **kwargs)

                except exceptions:
                    if attempt == attempts - 1:
                        raise

        return wrapper

    return decorator