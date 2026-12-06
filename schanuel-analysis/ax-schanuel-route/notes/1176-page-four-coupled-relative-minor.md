# Page four forces the coupled relative minor

The corrected relative-block checker was extended experimentally to page
(s=4), using the actual triangular-jet source pivots.

At (p=101):

```text
(s,n)=(4,1): det 94,  block ranks A/B/C/D = 1/0/0/1
(s,n)=(4,2): det 24,  block ranks                 = 2/1/1/0
(s,n)=(4,3): det 98,  block ranks                 = 2/2/2/2
(s,n)=(4,4): closed Ferrers coordinate minor singular
```

For ((s,n)=(4,4)), replacing the singular closed-Ferrers row coordinates
by actual quotient pivots gives a nonzero determinant at both (p=101) and
(p=1,000,003):

```text
p=101:       det 11,      block ranks A/B/C/D = 4/2/2/0
p=1,000,003: det 416014,  block ranks          = 4/2/2/0
```

Thus the failure is structural, not a bad prime.  It confirms that the
correct all-order object is a coupled relative minor in the actual quotient;
neither a fixed Ferrers coordinate minor nor a strict triangle/half block
factorization can be the general theorem.  The full determinant remains
nonzero in these tests, so the obstruction is to the proposed coordinates,
not to the relative nondegeneracy itself.

The audit is now reproducible with

```text
python tools/check-corrected-wi-relative-blocks.py \
  --pages 4 --primes 101 --allow-pivot-fallback
```

The same run completes all distances (n=1,2,3,4) on page four; the
closed-Ferrers coordinates work for (n<4), while (n=4) automatically
switches to the actual quotient pivot chart.

An independent run at `p=1,000,003` gives determinants

```text
n=1: 956137,  n=2: 127778,  n=3: 991971,  n=4: 416014.
```

All four are nonzero, and the same coordinate switch occurs only at (n=4).

The same coupled audit now reaches page (s=5) at (p=101).  The complete
distance sequence is

```text
n=1: det 42,  n=2: det 25,  n=3: det 50,
n=4: det 40,  n=5: det 54.
```

The (n=4) and (n=5) cases require actual quotient pivots (the prescribed
closed-Ferrers coordinates are singular or missing), but the resulting
relative minors are full rank.  Their block ranks are respectively
((4,2,2,0)) and ((5,3,3,1)), again showing that the coupled Schur term is
essential.

The hardest page-five case was independently recomputed at
`p=1,000,003`: for (n=5) the actual-pivot relative determinant is
`462799`, with the same block ranks ((5,3,3,1)) and the same coordinate
fallback.  Thus the page-five nonvanishing is also not a small-prime artifact.
