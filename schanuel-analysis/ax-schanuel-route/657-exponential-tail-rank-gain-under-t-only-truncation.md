# Exponential tails create rank gain under t-only truncation

## Exact check

Using the actual centered-Stirling row generator and the epsilon=0 symbol
formula, with alpha=1 and jet cutoff T=(L+1)(2L+1), exact ranks over the
prime field of order 1000003 are:

```text
L   rows   columns   full rank   leading-symbol rank
1    48      36          36              28
2   285     225         225             100
3   952     784         784             216
```

The leading-symbol matrix keeps only p=u and r=v, while the full matrix
contains all Stirling excess terms. The excess terms therefore increase rank
inside the same t-jet window.

## Explanation

The finite matrix E_B from Note 654 is unitriangular only after quotienting by
the frequency ideals x^B and y^B. The actual centered-Stirling matrix does not
make that quotient: terms x^k and y^k with k>=B remain valid rows whenever
their total t-order is below T. These high-frequency tails are precisely what
the rank comparison detects.

Consequently, a proof of the full filtered lift needs a uniform tail control or
a larger frequency box closed under all terms contributing to the chosen
t-jet cutoff. The finite frequency-unit argument alone is insufficient.

## Status

BARRIER: t-only truncation is not equivalent to the leading symbol.

TARGET: construct a tail-stable filtration, or prove that the extra tail
columns are boundaries in the cone/Koszul complex and do not affect the
pointed quotient.
