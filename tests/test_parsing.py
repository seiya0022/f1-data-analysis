import math

import pytest

from f1_data_analysis.parsing import laptime_to_seconds


@pytest.mark.parametrize(
    "laptime, expected",
    [
        ("1:53.443", 113.443),
        ("1:00.000", 60.000),
        ("1:59.999", 119.999),
        ("2:00.000", 120.000),
        ("4:59.999", 299.999),
        ("0:59.999", 59.999),
        ("0:00.000", 0),
    ],
)
def test_laptime_to_seconds_valid(laptime, expected):
    assert laptime_to_seconds(laptime) == pytest.approx(expected)


@pytest.mark.parametrize("laptime", ["", " ", "    ", float("nan"), None])
def test_laptime_to_seconds_return_nans(laptime):
    output = laptime_to_seconds(laptime)
    assert math.isnan(output)


@pytest.mark.parametrize(
    "laptime",
    [
        "153:443",
        "1.25.554",
        "1:23:550",
        "1:443:120",
        "1:34,000",
        "5:00.000",
        "-2:14.567",
        "4:-21.000",
        "ab:cd.efg",
        "1:60.000",
    ],
)
def test_laptime_to_seconds_invalid_raises(laptime):
    with pytest.raises(ValueError):
        laptime_to_seconds(laptime)
