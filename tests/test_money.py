import pytest

from app.money import Rounding, apply_pct


def test_whole_result_is_exact_for_every_rounding():
    for rounding in Rounding:
        assert apply_pct(10000, 1500, rounding) == 1500


@pytest.mark.parametrize(
    "paise, pct, rounding, expected",
    [
        (999, 1500, Rounding.DOWN, 149),       # 149.85
        (999, 1500, Rounding.UP, 150),
        (999, 1500, Rounding.HALF_UP, 150),
        (1001, 1000, Rounding.HALF_UP, 100),   # 100.1
        (1001, 1000, Rounding.UP, 101),
        (5, 1000, Rounding.HALF_UP, 1),        # 0.5
        (5, 1000, Rounding.HALF_EVEN, 0),
        (15, 1000, Rounding.HALF_EVEN, 2),     # 1.5
        (0, 2500, Rounding.UP, 0),
        (12345, 0, Rounding.UP, 0),
        (12345, 10000, Rounding.DOWN, 12345),
    ],
)
def test_rounding_modes(paise, pct, rounding, expected):
    assert apply_pct(paise, pct, rounding) == expected


def test_rounding_given_as_string():
    assert apply_pct(999, 1500, "up") == 150


@pytest.mark.parametrize("paise, pct", [(99.5, 1000), (100, 10.5), (True, 1000), ("100", 1000)])
def test_rejects_non_int(paise, pct):
    with pytest.raises(TypeError):
        apply_pct(paise, pct, Rounding.DOWN)


@pytest.mark.parametrize("paise, pct", [(-1, 1000), (100, -1), (100, 10001)])
def test_rejects_out_of_range(paise, pct):
    with pytest.raises(ValueError):
        apply_pct(paise, pct, Rounding.DOWN)


def test_rejects_unknown_rounding():
    with pytest.raises(ValueError):
        apply_pct(100, 1000, "sideways")
