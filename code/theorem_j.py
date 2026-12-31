"""Theorem J of the research record.

variant="record":    condition B as literally worded in the record.
variant="corrected": condition B additionally requires mu(short exponent) = 0.
"""
from fractions import Fraction
from surreal import signs, p, is_dyadic, birthday

def mu(e):
    w = signs(e)
    i = w.rfind("+")
    if i < 0:
        return 0
    head = w[:i]
    return len(head) - len(head.rstrip("-"))

def nu(e):
    w = signs(e)
    return len(w) - len(w.rstrip("-"))

def flat(t, e):
    w = signs(e)
    return (not w or w[-1] == "+") and is_dyadic(t)

def frac_digits(e):
    return Fraction(e).denominator.bit_length() - 1

def len_r(t):
    """Birthday of a real coefficient; None stands for omega."""
    return len(signs(abs(Fraction(t)))) if is_dyadic(t) else None

def coeff_mult(r, s):
    a, b, c = len_r(r), len_r(s), len_r(r * s)
    return None not in (a, b, c) and c == a * b

def predict(r, a, s, c, variant="corrected"):
    if p(a) + p(c) != p(a + c):
        return False
    X, Y = (r, a), (s, c)
    fx, fy = flat(*X), flat(*Y)
    if not fx and not fy:
        return False
    # (short, long) pairs; on a tie either side may be called long
    if frac_digits(a) < frac_digits(c):
        orders = [(X, Y)]
    elif frac_digits(a) > frac_digits(c):
        orders = [(Y, X)]
    else:
        orders = [(X, Y), (Y, X)]
    for short, long_ in orders:
        if fx and fy:
            A = mu(short[1]) == 0 and mu(long_[1]) == 0 and coeff_mult(r, s)
            B = abs(short[0]) == 1 and mu(a + c) == mu(long_[1])
            if variant == "corrected":
                B = B and mu(short[1]) == 0
            if A or B:
                return True
        else:
            F, T = (X, Y) if fx else (Y, X)
            if abs(F[0]) != 1 or mu(F[1]) != 0:
                continue
            w = signs(T[1])
            if not w or w[-1] == "+":
                return True
            if T == long_ and nu(a + c) == nu(long_[1]):
                return True
    return False

def classify(r, a, s, c):
    """The dyadic-exponent theorem of the paper, trivial cases included."""
    if p(a) + p(c) != p(a + c):
        return False
    X, Y = (r, a), (s, c)
    fx, fy = flat(*X), flat(*Y)
    if fx and fy:
        # delta = 0 gives different digit counts unless both are integers (then symmetric)
        short, long_ = (X, Y) if frac_digits(a) <= frac_digits(c) else (Y, X)
        if mu(short[1]) != 0 or mu(a + c) != mu(long_[1]):
            return False
        both_int = Fraction(r).denominator == 1 and Fraction(s).denominator == 1
        return abs(short[0]) == 1 or (mu(long_[1]) == 0 and (abs(long_[0]) == 1 or both_int))
    if fx or fy:
        F, T = (X, Y) if fx else (Y, X)
        return abs(F[0]) == 1 and mu(F[1]) == 0 and nu(a + c) == nu(T[1])
    return False
