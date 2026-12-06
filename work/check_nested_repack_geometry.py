"""Check both compressed directions and midpoint repacking against all true digit edges."""

from array import array
from pathlib import Path
from random import Random
from subprocess import run
from sys import argv, path
from tempfile import TemporaryDirectory

path.insert(0, str(Path(__file__).resolve().parents[1] / "research"))

from exchanged_interval_bound import changed_data
from nested_interval_bound import Schedule, pinned_archive
from nested_path_span import grouped_coordinates, indices, path_cover
from verify_interval_repacking import find_json


def write_graph(schedule, target):
    ids, _, counts, accepts = grouped_coordinates(schedule)
    with target.open("wb") as stream:
        def words(values):
            array("I", values).tofile(stream)

        def rows(values):
            for row in values:
                words((len(row), *row))

        words((len(schedule.points), *counts))
        array("Q", schedule.widths).tofile(stream)
        for coordinate in ids:
            words(coordinate)
        for count, forward in zip(counts, accepts):
            rows([[x for x in range(count) if forward[x] & (1 << y)] for y in range(count)])
        rows(path_cover(schedule.incoming))
        rows([list(indices(mask)) for mask in schedule.incoming])


def brute_repacking(schedule, rounds):
    words = [tuple(u + v for u, v in zip(a, b))
             for a in schedule.points for b in schedule.points]
    weights = [a * b for a in schedule.widths for b in schedule.widths]
    n = len(words)
    incoming = [[] for _ in words]
    outgoing = [[] for _ in words]
    square_classes = [{i * i % p for i in range(1, p)} for p in schedule.ps]

    for i, a in enumerate(words):
        for j, b in enumerate(words):
            if i == j:
                continue
            signs = [next(((v - u) % p for u, v in zip(a[k], b[k]) if u != v), 0)
                     for k, p in enumerate(schedule.ps)]
            if all(d == 0 or d in qs for d, qs in zip(signs, square_classes)):
                assert i < j
                incoming[j].append(i)
                outgoing[i].append(j)

    for _ in range(rounds):
        before = [0] * n
        after = [0] * n
        for j in range(n):
            before[j] = max((before[i] + weights[i] for i in incoming[j]), default=0)
        for i in reversed(range(n)):
            after[i] = max((after[j] + weights[j] for j in outgoing[i]), default=0)
        span = max(a + w for a, w in zip(before, weights))
        assert span == max(a + w for a, w in zip(after, weights))
        starts = [(a + span - b - w) // 2 for a, b, w in zip(before, after, weights)]
        widened = [min((starts[j] for j in outgoing[i]), default=span) - starts[i]
                   for i in range(n)]
        assert all(x <= y for x, y in zip(weights, widened))
        assert all(starts[i] + widened[i] <= starts[j] for i in range(n) for j in outgoing[i])
        weights = widened
    return weights, incoming


def read_widths(path):
    raw = path.read_bytes()
    return [int.from_bytes(raw[i:i+16], "little", signed=True)
            for i in range(0, len(raw), 16)]


def path_span(widths, incoming):
    ends = []
    for width, edges in zip(widths, incoming, strict=True):
        assert width > 0
        ends.append(width + max((ends[i] for i in edges), default=0))
    return max(ends)


def main():
    source, executable = (Path(arg).resolve(strict=True) for arg in argv[1:])
    with pinned_archive(source) as archive:
        original = changed_data(find_json(archive, "/q437-"))
    rng = Random(23001926)
    points = original["points"]
    work = Path(__file__).resolve().parent
    with TemporaryDirectory(prefix="nested-repack-check-", dir=work) as temporary:
        graph_path = Path(temporary) / "small_graph.bin"
        widths_path = Path(temporary) / "small_widths.bin"
        for j in range(28):
            axis = j % 2
            ref = rng.choice(points)[axis]
            tied = [i for i, point in enumerate(points) if point[axis] == ref]
            count = 3 + j % 9
            chosen = set(rng.sample(tied, min(count // 2 + 1, len(tied))))
            while len(chosen) < count:
                chosen.add(rng.randrange(len(points)))
            schedule = Schedule({"primes": original["primes"],
                                 "points": [points[i] for i in sorted(chosen)],
                                 "width_numerators": [rng.randrange(1, 1000) for _ in chosen]})
            rounds = 1 + j % 5
            write_graph(schedule, graph_path)
            run([str(executable), str(graph_path), str(rounds), str(widths_path)],
                check=True, capture_output=True)
            weights, incoming = brute_repacking(schedule, rounds)
            assert read_widths(widths_path) == weights
            result = run([str(executable), str(graph_path), str(rounds), str(widths_path),
                          "retimed-widths", "3"], check=True, capture_output=True)
            final_line = result.stdout.decode("ascii").splitlines()[-1].split()
            assert final_line[:3] == ["retime", "3", "span"]
            assert path_span(read_widths(widths_path), incoming) == int(final_line[3])
    print("28 direct all-edge repacking and retimed path-span checks passed")


if __name__ == "__main__":
    main()
