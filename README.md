# Equality in the Birthday Inequality for Products of Surreal Monomials

*When is b(xy) = b(x) ⊗ b(y) for x = rω^a, y = sω^c?*

**Author:** Park JuHyeok ([ORCID 0009-0003-7180-273X](https://orcid.org/0009-0003-7180-273X))
**Status:** working draft · v0.1.0 (2026-12-31) · not peer reviewed
**Paper:** [`paper/main.pdf`](paper/main.pdf) (source: [`paper/main.tex`](paper/main.tex))

## Main results

| exponents | equality b(xy) = b(x) ⊗ b(y) | tag |
|---|---|---|
| both non-dyadic | never | [A] |
| exactly one non-dyadic | iff the dyadic exponent is 0 and (\|r\|=1 or \|s\|=1 or r, s ∈ ℤ) | [A] |
| both dyadic | iff δ = 0 and the conditions of paper Theorem 4 | [A], [N] |

In all cases b(xy) ≤ b(x) ⊗ b(y).

| Tag | Meaning |
|---|---|
| **[A]** | proof written in the paper, using Gonshor Thm. 5.11/5.12; not independently refereed |
| **[N]** | exact computer check on a finite range |

## Correction to the research record

Condition J-1(B) also needs μ(short exponent) = 0. See [`docs/correction_theorem_J.md`](docs/correction_theorem_J.md).

## Limits

- Monomials only; nothing is claimed for general surreal numbers.
- Not formally verified. The non-dyadic theorems are not machine-checked.
- No systematic literature comparison; novelty is not established.

## Repository layout

```
paper/main.tex, main.pdf   paper
code/surreal.py            exact birthdays of monomials
code/theorem_j.py          proven classification; record and corrected wording
code/test_core.py          tests of the code and the lemmas
code/verify.py             exhaustive check (about 3 minutes)
docs/                      correction note
logs/                      run logs
run_all.sh                 re-run tests and checks
```

## Reproduce

Python 3.8+, standard library only.

```bash
bash run_all.sh
cd paper && latexmk -pdf main.tex
sha256sum -c CHECKSUMS.sha256   # from the repository root
```

## AI-assistance statement

The research record (problem, invariants, candidate theorems) was supplied by the author.
The proofs, code, computations, correction, paper and repository structure were produced with substantial assistance from Claude (Anthropic).
The author is responsible for the content.

## License

Code: MIT (see [`LICENSE`](LICENSE)). Paper text (`paper/`): CC BY 4.0.
