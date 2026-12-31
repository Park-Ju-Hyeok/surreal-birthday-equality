"""Exhaustive comparison of the paper's dyadic theorem and the record's Theorem J with direct birthday computation."""
import sys
from fractions import Fraction as F
from surreal import equality, p, signs, is_dyadic
from theorem_j import predict, classify, flat

def run(bound, den, coeffs):
    E = [F(k, den) for k in range(-bound * den, bound * den + 1)]
    stats = dict(cases=0, trivial=0, equal=0, mismatch_theorem=0, mismatch_record=0, mismatch_corrected=0,
                 delta_neg=0, delta_pos_equal=0, tail_tail_equal=0)
    bad = {"record": [], "corrected": []}
    for i, a in enumerate(E):
        for c in E:
            d = p(a) + p(c) - p(a + c)
            stats["delta_neg"] += d < 0
            for r in coeffs:
                for s in coeffs:
                    eq = equality(r, a, s, c)
                    stats["mismatch_theorem"] += classify(r, a, s, c) != eq
                    if (a == 0 and abs(r) == 1) or (c == 0 and abs(s) == 1):
                        stats["trivial"] += 1
                        continue
                    stats["cases"] += 1
                    stats["equal"] += eq
                    stats["delta_pos_equal"] += eq and d > 0
                    stats["tail_tail_equal"] += eq and not flat(r, a) and not flat(s, c)
                    for key in bad:
                        if predict(r, a, s, c, key) != eq:
                            stats["mismatch_" + key] += 1
                            if len(bad[key]) < 3:
                                bad[key].append((str(r), str(a), str(s), str(c), "actual=%s" % eq))
    return stats, bad

COEFFS = [F(x) for x in ("1", "-1", "2", "-3", "1/2", "3/4", "3/2", "5/4", "1/3", "3", "-2/3")]

if __name__ == "__main__":
    for bound, den, co in ((5, 16, COEFFS), (4, 64, [F(1), F(-1), F(3, 4), F(1, 3), F(3)])):
        stats, bad = run(bound, den, co)
        print(f"exponents in [-{bound},{bound}], denominator <= {den}, coefficients {[str(x) for x in co]}")
        print(" ", stats)
        for k, v in bad.items():
            for row in v:
                print("  ", k, row)
