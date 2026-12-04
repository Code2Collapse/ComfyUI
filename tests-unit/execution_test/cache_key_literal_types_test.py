from comfy_execution.caching import to_hashable


def test_literals_of_different_types_hash_apart():
    keys = {to_hashable([("source", v)]) for v in (1, True, 1.0)}
    assert len(keys) == 3
    keys = {to_hashable([("source", v)]) for v in (0, False, 0.0)}
    assert len(keys) == 3


def test_equal_literals_still_match():
    assert to_hashable([("a", 1.5), ("b", True), ("c", 3)]) == to_hashable([("a", 1.5), ("b", True), ("c", 3)])


def test_nan_never_matches():
    assert to_hashable([float("nan")]) != to_hashable([float("nan")])
