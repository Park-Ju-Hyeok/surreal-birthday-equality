"""Exact birthdays of surreal monomials t*omega^e (t real, e dyadic).

Uses Gonshor's sign-expansion theorems 5.11 (omega^a) and 5.12 (r*omega^a).
Ordinals below omega^omega are dicts {exponent: coefficient} (Cantor normal form).
A non-dyadic coefficient t is passed as a Fraction whose denominator is not a power of 2.
"""
from fractions import Fraction
from functools import lru_cache

def is_dyadic(q):
    d = Fraction(q).denominator
    return d & (d - 1) == 0

@lru_cache(maxsize=None)
def signs(q):
    """Sign expansion of a dyadic rational, by descending the surreal tree."""
    q = Fraction(q)
    assert is_dyadic(q)
    lo = hi = None
    x, out = Fraction(0), ""
    while x != q:
        if q > x:
            out, lo = out + "+", x
            x = x + 1 if hi is None else (x + hi) / 2
        else:
            out, hi = out + "-", x
            x = x - 1 if lo is None else (x + lo) / 2
    return out

def add(a, b):
    """Ordinary ordinal addition a + b."""
    if not b:
        return dict(a)
    top = max(b)
    out = {e: c for e, c in a.items() if e > top}
    out.update(b)
    out[top] = out.get(top, 0) + a.get(top, 0)
    return out

def nmul(a, b):
    """Natural (Hessenberg) product."""
    out = {}
    for e, c in a.items():
        for f, d in b.items():
            out[e + f] = out.get(e + f, 0) + c * d
    return out

def p(e):
    return signs(e).count("+")

@lru_cache(maxsize=None)
def birthday_omega(e):
    total, plus = {0: 1}, 0
    for s in signs(e):
        total = add(total, {plus + 1: 1})
        plus += s == "+"
    return total

def birthday(t, e):
    """Birthday of t*omega^e for t != 0 and dyadic e."""
    t = Fraction(t)
    n = p(e)
    if is_dyadic(t):
        rest = len(signs(abs(t))) - 1
        tail = {n: rest} if rest else {}
    else:
        tail = {n + 1: 1}          # omega^n * omega
    return add(birthday_omega(e), tail)

def equality(r, a, s, c):
    return birthday(r * s, a + c) == nmul(birthday(r, a), birthday(s, c))
