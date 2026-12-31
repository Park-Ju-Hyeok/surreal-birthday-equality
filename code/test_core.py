"""Checks of the birthday code and of the elementary lemma used for non-dyadic exponents."""
from fractions import Fraction as F
from surreal import signs, birthday, birthday_omega, nmul, is_dyadic

def value(w):
    lo = hi = None
    x = F(0)
    for s in w:
        if s == "+":
            lo, x = x, x + 1 if hi is None else (x + hi) / 2
        else:
            hi, x = x, x - 1 if lo is None else (x + lo) / 2
    return x

assert all(value(signs(F(k, 64))) == F(k, 64) for k in range(-320, 321))
assert birthday_omega(F(1)) == {1: 1}                  # omega
assert birthday_omega(F(-1)) == {1: 1}                 # 1/omega
assert birthday_omega(F(1, 2)) == {2: 1}               # sqrt(omega)
assert birthday(2, F(-1)) == {1: 1, 0: 1}              # 2/omega
# example from the research record
a, c = F(19, 256), F(-13, 4)
assert birthday(F(3, 4), a) == {3: 5}
assert birthday(1, c) == {2: 1}
assert birthday(F(3, 4), a + c) == nmul(birthday(F(3, 4), a), birthday(1, c)) == {5: 5}
# Lemma: b(rs) <= b(r)b(s), equality iff |r|=1 or |s|=1 or r, s integers
b = lambda t: len(signs(abs(t)))
D = [F(k, 16) for k in range(-96, 97) if k]
for r in D:
    for s in D:
        lhs, rhs = b(r * s), b(r) * b(s)
        eq = abs(r) == 1 or abs(s) == 1 or (r.denominator == 1 and s.denominator == 1)
        assert lhs <= rhs and (lhs == rhs) == eq, (r, s)
print("all core tests passed")
# p(e) (number of pluses) equals max(floor(e),0) + binary digit sum of the fractional part
from math import floor
from surreal import p
for k in range(-640, 641):
    e = F(k, 64)
    assert p(e) == max(floor(e), 0) + bin(((e - floor(e)) * 64).numerator).count("1"), e
print("p(e) formula checked")

# Lemmas of the paper, checked for all exponents with denominator <= 32 in [-6,6]
from theorem_j import mu, nu, flat
E = [F(k, 32) for k in range(-192, 193)]
frac = lambda e: int((e - floor(e)) * 32)
for e in E:
    n = p(e)
    for t in (F(1), F(-3), F(3, 4), F(1, 3)):
        rho = len(signs(abs(t))) - 1 if is_dyadic(t) else None
        if flat(t, e):
            want = {n: mu(e) + rho + 1}
        elif rho is None:
            want = {n + 1: nu(e) + 1}
        else:
            want = {n + 1: nu(e)}
            if rho:
                want[n] = rho
        assert birthday(t, e) == want, ("closed form", t, e)
for a in E:
    for c in E:
        d = p(a) + p(c) - p(a + c)
        assert d >= 0
        assert (d == 0) == (frac(a) & frac(c) == 0 and floor(a) * floor(c) >= 0), ("delta=0", a, c)
        if d == 0 and frac(a) and (not frac(c) or F(c).denominator < F(a).denominator):
            assert nu(a + c) <= nu(a), ("nu", a, c)
            if flat(1, a) and flat(1, c):
                assert flat(1, a + c) and mu(a + c) <= mu(a), ("mu", a, c)
        if d == 0 and flat(1, c):
            assert nu(a + c) <= nu(a), ("nu, flat c", a, c)
        if d == 1 and flat(1, a) and flat(1, c) and not flat(1, a + c):
            assert nu(a + c) < (mu(a) + 1) * (mu(c) + 1), ("delta=1", a, c)
print("lemmas checked")
