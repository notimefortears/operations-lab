import csv
import sys


def windows(busy, duration=30, start=540, end=1020):
    if not 0 <= start < end <= 1440 or duration <= 0:
        raise ValueError("invalid schedule")
    cursor = start
    for a, b in sorted(busy):
        if not 0 <= a < b <= 1440:
            raise ValueError("invalid booking")
        if min(a, end) - cursor >= duration:
            yield cursor, min(a, end)
        cursor = max(cursor, b)
    if end - cursor >= duration:
        yield cursor, end


if __name__ == "__main__":
    with open(sys.argv[1]) as file:
        busy = [(int(r["start"]), int(r["end"])) for r in csv.DictReader(file)]
    for interval in windows(busy, int(sys.argv[2]) if len(sys.argv) > 2 else 30):
        print(" - ".join("%02d:%02d" % divmod(t, 60) for t in interval))
