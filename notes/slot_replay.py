"""Recalculate the five-order Slot AMM fixture using only Python 3.9+.

Input amounts and reserves follow the first case in
https://github.com/Gaganub/Slot-Solana-Automated-Market-Maker-AMM-/blob/4ff1047871eddd6d343737e539c2af0de65bb0ae/slot-amm/tests/judge.test.ts#L366-L504

The five labeled orders all have zero minimum output. Only their order within
the fixed batch changes. This calculation does not run a validator, simulate
slot membership, or model LP fees, settlement, inclusion or network latency.
"""
from fractions import Fraction
from itertools import permutations
from math import factorial

UNIT = 10**6  # Both tokens in this fixture use six decimals.
START_A, START_B = 2_000_000 * UNIT, 13_200 * UNIT
ORDERS = (
    ("B1", "A", 1_000 * UNIT),
    ("B2", "A", 1_000 * UNIT),
    ("B3", "A", 1_000 * UNIT),
    ("S1", "B", 5 * UNIT),
    ("S2", "B", 5 * UNIT),
)


def evaluate(orders):
    """Return the exact A/B ratio and each labeled order's floored output."""
    a, b = START_A, START_B
    for _, token, amount in orders:
        if token == "A":
            a += amount
        elif token == "B":
            b += amount
        else:
            raise ValueError("Unknown input token")
    price = Fraction(a, b)
    fills = []
    for label, token, amount in orders:
        if token == "A":
            fills.append((label, "B", amount * b // a))
        else:
            fills.append((label, "A", amount * a // b))
    return price, tuple(sorted(fills))


def replay():
    reference = evaluate(ORDERS)
    assert reference[0] == Fraction(2_003_000, 13_210)
    count = 0
    for ordering in permutations(ORDERS):
        assert evaluate(ordering) == reference
        count += 1
    assert count == factorial(len(ORDERS))
    return count, reference


if __name__ == "__main__":
    count, (price, fills) = replay()
    print(f"{count} labeled orderings, one price: {float(price):.2f} A per B (rounded)")
    for label, token, amount in fills:
        print(f"{label} receives {amount // UNIT}.{amount % UNIT:06d} {token}")
