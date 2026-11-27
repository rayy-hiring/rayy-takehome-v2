"""Money maths. All money in this codebase is integer paise.

Use ``apply_pct`` for every percentage of an amount, so the rounding rule is
always stated where the maths happens rather than left to floats.
"""

from enum import Enum

BPS_PER_WHOLE = 10_000  # 1 basis point = 0.01%; 10000 bps = 100%


class Rounding(str, Enum):
    """How to turn a fraction of a paisa into whole paise."""

    DOWN = "down"            # towards zero
    UP = "up"                # away from zero
    HALF_UP = "half_up"      # nearest; exactly half goes up
    HALF_EVEN = "half_even"  # nearest; exactly half goes to the even paisa


def _check_int(name: str, value) -> None:
    # bool is a subclass of int; it is never a valid amount.
    if isinstance(value, bool) or not isinstance(value, int):
        raise TypeError(f"{name} must be an int, got {type(value).__name__}")


def apply_pct(paise: int, pct: int, rounding: Rounding) -> int:
    """Return ``pct`` of ``paise`` as whole paise, rounded as asked.

    ``paise`` is a non-negative integer amount. ``pct`` is in basis points,
    the unit the discount codes use (1500 = 15%, 10000 = 100%), between 0 and
    10000. ``rounding`` has no default: the caller decides.

    Integer maths only, so the result is exact before rounding::

        apply_pct(10000, 1500, Rounding.DOWN)  == 1500
        apply_pct(999, 1500, Rounding.DOWN)    == 149   # 149.85
        apply_pct(999, 1500, Rounding.UP)      == 150

    Raises ``TypeError`` for a non-int amount or percentage and
    ``ValueError`` for one out of range.
    """
    _check_int("paise", paise)
    _check_int("pct", pct)
    if paise < 0:
        raise ValueError("paise must be >= 0")
    if not 0 <= pct <= BPS_PER_WHOLE:
        raise ValueError(f"pct must be between 0 and {BPS_PER_WHOLE} basis points")
    rounding = Rounding(rounding)

    whole, rest = divmod(paise * pct, BPS_PER_WHOLE)
    if rest == 0 or rounding is Rounding.DOWN:
        return whole
    if rounding is Rounding.UP:
        return whole + 1
    twice = rest * 2
    if twice > BPS_PER_WHOLE:
        return whole + 1
    if twice < BPS_PER_WHOLE:
        return whole
    # exactly half a paisa
    if rounding is Rounding.HALF_UP:
        return whole + 1
    return whole + (whole % 2)
