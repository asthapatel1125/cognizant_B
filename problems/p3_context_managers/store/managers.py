"""Helpers for `with` blocks.

Everything below is a placeholder so the tests can import it. PROBLEM.md says what
each one has to become.
"""


from contextlib import contextmanager


class Transaction:
    def __init__(self, connection):
        self.connection = connection

    def __enter__(self):
        self.connection.begin()
        return self.connection

    def __exit__(self, exc_type, exc_value, traceback):
        if exec_type is None:
            self.connection.cmmit()


@contextmanager
def temporary_item(mapping, key, value):
    existed = key in mapping
    previous = mapping.get(key)

    mapping[key] = value

    try:
        yield previous
    finally:
        if existed:
            mapping[key] = previous
        else:
            mapping.pop(key, None)


@contextmanager
def ignoring(*exception_types):
    try:
        yield
    except exception_types:
        pass