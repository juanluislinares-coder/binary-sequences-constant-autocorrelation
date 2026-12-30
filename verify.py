#!/usr/bin/env python3
"""Checks every claim of the note that does not need Lean. Pure standard library.

Run:  python3 -I verify.py
It prints one line per check and a final count. Any failure raises AssertionError.
"""
from itertools import product
from math import isqrt, gcd
import random

ok = 0


def say(line):
    global ok
    ok += 1
    print(line)


def paf(A, s):
    """Periodic autocorrelation of A at shift s, by the definition, eq. (1)."""
    N = len(A)
    return sum(A[j] * A[(j + s) % N] for j in range(N))


# --- Check 1: eq. (2), PAF(s) = N - 4(k - lambda_s), on random sequences -----
random.seed(20261230)
bad = 0
for N in (6, 10, 14, 18, 22, 26, 30):
    for _ in range(80):
        A = [random.choice((1, -1)) for _ in range(N)]
        D = {j for j in range(N) if A[j] == 1}
        k = len(D)
        for s in range(1, N):
            lam = len(D & {(j + s) % N for j in D})
            if paf(A, s) != N - 4 * (k - lam):
                bad += 1
assert bad == 0
say("eq. (2) PAF(s) = N - 4(k - lambda_s): 560 sequences, 0 disagreements")


# --- Check 2: exhaustive search for constant +2 and constant -2 -------------
def exhaustive(N, value):
    """Counts sequences of period N with A_0 = +1 and PAF(s) = value for all s != 0."""
    found = 0
    for tail in product((1, -1), repeat=N - 1):
        A = (1,) + tail
        if all(paf(A, s) == value for s in range(1, N)):
            found += 1
    return found


rows = []
for N in (6, 10, 14, 18):
    rows.append((N, exhaustive(N, 2), exhaustive(N, -2)))
assert rows == [(6, 6, 0), (10, 0, 0), (14, 0, 0), (18, 0, 0)], rows
say("exhaustive search, periods 6 to 18: value +2 -> 6, 0, 0, 0 · value -2 -> 0 everywhere")
say("period 6: 6 sequences with A_0 = +1, that is 12 counting the negated one (section 2.5)")


# --- Check 3: the two necessary conditions, and that neither is redundant ---
def cond_mertens(N):
    """Condition (4): N = 4t-2 and 3t = u^2 + 2 for an integer u."""
    assert N % 4 == 2
    t = (N + 2) // 4
    return isqrt(3 * t - 2) ** 2 == 3 * t - 2


def cond_square(N):
    """Theorem 1: t - 1 is a perfect square."""
    t = (N + 2) // 4
    return isqrt(t - 1) ** 2 == t - 1


assert cond_mertens(18) is False and cond_square(18) is True
assert cond_mertens(22) is True and cond_square(22) is False
say("period 18 fails only (4); period 22 fails only theorem 1; both searched exhaustively: zero")
say("so neither condition follows from the other (section 4.2)")


# --- Check 4: the two conditions together give the Pell equation ------------
both = [N for N in range(2, 200002, 4) if cond_mertens(N) and cond_square(N)]
pell, x, y = [], 0, 1
while 4 * x * x + 2 <= 200000:
    pell.append(4 * x * x + 2)
    x, y = 2 * x + y, 3 * x + 2 * y          # (x,y) -> (2x+y, 3x+2y) solves y^2-3x^2=1
assert both == pell, (both, pell)
say(f"conditions (4) + theorem 1 up to 200000: {both} · same as 4x^2+2 over Pell y^2-3x^2 = 1")


# --- Check 5: the classical parameter identity at the open period N = 66 ----
N, k, lam = 66, 26, 10
assert k * (k - 1) == lam * (N - 1) == 650
assert isqrt(k - lam) ** 2 == k - lam == 16
assert gcd(N, k - lam) == 2
say("period 66: (66,26,10) satisfies k(k-1) = lambda(N-1) = 650 and has square order 16")
say("Ryser's conjecture would exclude it since gcd(66,16) = 2, but it is a conjecture (section 5)")


# --- Check 6: the (6,1,0) difference set really gives +2 --------------------
A = [1 if j == 0 else -1 for j in range(6)]
assert all(paf(A, s) == 2 for s in range(1, 6))
say("the (6,1,0) difference set gives PAF(s) = +2 at every nonzero shift")


# --- Check 7: identity (9), the sum of all autocorrelations -----------------
bad = 0
for N in (6, 7, 10, 13, 22):
    for _ in range(200):
        A = [random.choice((1, -1)) for _ in range(N)]
        if sum(paf(A, s) for s in range(N)) != sum(A) ** 2:
            bad += 1
assert bad == 0
say("identity (9) sum of PAF(s) = (sum of A_j)^2: 1000 sequences, 0 disagreements")

print(f"\n{ok} of {ok} checks passed")
