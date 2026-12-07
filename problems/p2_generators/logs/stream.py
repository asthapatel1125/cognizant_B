"""Streaming versions of the log tools.

Every function below is a placeholder so the tests can import it. PROBLEM.md says
what each one has to become.
"""


def parse(lines):
    for line in lines:
        line = line.strip()

        if not line:
            continue

        level, message = line.split(" ", 1)
        yield (level, message)


def only(entries, level):
    for entry in entries:
        if entry[0] == level:
            yield entry


def batched(items, size):
    if size < 1:
        raise ValueError("Size must be at least 1")

    def generate():
        batch = []

        for item in items:
            batch.append(item)

            if len(batch) == size:
                yield batch
                batch = []

        if batch:
            yield batch

    return generate()


def running_total(numbers):
    total = 0

    for number in numbers:
        total += number
        yield total


def chain_sources(*sources):
    for source in sources:
        yield from source


def error_messages(lines):
    for level, message in only(parse(lines), "ERROR"):
        yield message