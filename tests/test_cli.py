import pytest

from f1_data_analysis.cli import normalize_constructor


@pytest.mark.parametrize(
    "constructors, expected",
    [
        (" Ferrari ", "ferrari"),
        (" Red Bull ", "red_bull"),
        ("  AStoN-maRTIn  ", "aston_martin"),
    ],
)
def test_normalize_constructor_valid(constructors, expected):
    output = normalize_constructor(constructors)
    assert output == expected
