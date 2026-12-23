import pytest

from f1_data_analysis.api_client import sanitize_input


@pytest.mark.parametrize(
    "endpoint, expected",
    [
        ("  Qualifying  ", "qualifying"),
        (" RESULTS ", "results"),
    ],
)
def test_sanitize_endpoint(endpoint, expected):
    output, _ = sanitize_input(endpoint, ["ferrari"])
    assert output == expected


@pytest.mark.parametrize(
    "constructors, expected",
    [
        ([" Ferrari "], ["ferrari"]),
        ([" Red Bull "], ["red_bull"]),
        (["  AStoN-maRTIn  "], ["aston_martin"]),
        (["  RED BULL ", "  McLaren  "], ["red_bull", "mclaren"]),
        (None, None),
    ],
)
def test_sanitize_constructors_valid(constructors, expected):
    _, output = sanitize_input("qualifying", constructors)
    assert output == expected
