"""Comparison of Python inputs that JSON conformance fixtures cannot express."""
from __future__ import annotations

import pytest

import purejq


class Record(dict):
    pass


@pytest.mark.parametrize("program, value, expected", [
    ('. == {"n": 2}', Record(n=2), True),
    ("sort", [Record(n=2), {"n": 1}], [{"n": 1}, {"n": 2}]),
    ("unique", [Record(n=2), {"n": 2}, Record(n=2)], [{"n": 2}]),
])
def test_dict_subclass_comparisons(program, value, expected):
    assert purejq.first(program, value) == expected


def test_subclasses_keep_jq_order_and_booleans_stay_distinct_from_numbers():
    class Integer(int):
        pass

    class Number(float):
        pass

    class Text(str):
        pass

    class Array(list):
        pass

    values = [Record(n=2), Array([1]), Text("a"), Integer(0), Number(-1.5),
              True, False, None, 0, -1.5, "a", [1], {"n": 2}]
    assert purejq.first("unique", values) == [None, False, True, -1.5, 0, "a", [1], {"n": 2}]


def test_comparing_non_json_values_raises_jq_error():
    with pytest.raises(purejq.JqError, match="Unknown value type"):
        purejq.first(". == null", object())
