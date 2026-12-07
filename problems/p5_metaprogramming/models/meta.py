"""Building blocks that write the repeated parts of a class for you.

Everything below is a placeholder so the tests can import it. PROBLEM.md says what
each one has to become.
"""


class Positive:
    def __set_name__(self, owner, name):
        self.name = name

    def __get__(self, instance, owner):
        if instance is None:
            return self

        return instance.__dict__[self.name]

    def __set__(self, instance, value):
        if value <= 0:
            raise ValueError(
                f"{self.name} must be positive"
            )

        instance.__dict__[self.name] = value


class Registered:
    def __init_subclass__(cls, key=None, **kwargs):
        super().__init_subclass__(**kwargs)

        if Registered in cls.__bases__:
            cls.registry = {}

        elif key is not None:
            if key in cls.registry:
                raise ValueError(f"Duplicate key: {key}")

            cls.registry[key] = cls


class Proxy:
    def __init__(self, target):
        self.target = target
        self.forwarded = []

    def __getattr__(self, name):
        value = getattr(self.target, name)
        self.forwarded.append(name)
        return value


def auto_repr(cls):
    def __repr__(self):
        fields = []

        for name in cls.__annotations__:
            value = getattr(self, name)
            fields.append(f"{name}={value!r}")

        joined = ", ".join(fields)
        return f"{cls.__name__}({joined})"

    cls.__repr__ = __repr__
    return cls
