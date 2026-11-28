# Status audit for `log(2) log(3)`

## 0. Result

The irrationality of

```text
log(2) log(3)
```

is not a known consequence of the six exponentials theorem.  The 2024--2026
literature reviewed here still records this particular irrationality problem
as open.  Calegari--Dimitrov--Tang prove irrationality for a substantial but
different family of products of logarithms near one and explicitly state
that their method does not handle `log(2)log(3)`.

This matters to the Schanuel program: algebraic independence of
`log(2),log(3)` would imply that their product is transcendental, so even the
product-irrationality statement is a genuine weaker open checkpoint, not an
available input.

## 1. Why six exponentials does not prove it

Put

```text
a=log(2),  b=log(3).
```

The numbers `a,b` are linearly independent over `Q`, and `1,a,b` are also
linearly independent over `Q`.  Applying six exponentials to rows `(a,b)`
and columns `(1,a,b)` shows that at least one of

```text
exp(a^2), exp(ab), exp(b^2)
```

is transcendental, since the other two entries in the first column are the
algebraic numbers 2 and 3.

Now assume for the purpose of testing the argument that `ab=r` is a nonzero
rational number.  Lindemann--Weierstrass already implies that `exp(r)` is
transcendental.  Therefore `exp(ab)` satisfies the conclusion of the six
exponentials theorem.  There is no contradiction, and the assumption
`ab in Q` is not eliminated.

The same logical issue persists if one merely proves that one among several
exponentials is transcendental without controlling which one.

## 2. Distinct known statement

The quotient `log(2)/log(3)` is irrational by unique factorization, and in
fact transcendental by Gelfond--Schneider.  This does not imply that the
product is irrational.  Confusing quotient and product results is precisely
the error avoided by this audit.

## 3. Current nearby progress

Calegari--Dimitrov--Tang prove that

```text
log(1+1/m) log(1+1/n)
```

is irrational when `m,n` satisfy their strong closeness hypothesis.  Their
paper explicitly contrasts this with the unresolved `log(2)log(3)` case.
Later arithmetic-holonomy computations enlarge other nearby families, but
do not supply the `(2,3)` product.

## 4. Machine-readable status

```text
LOG2_OVER_LOG3_IRRATIONAL: TRUE
LOG2_OVER_LOG3_TRANSCENDENTAL: TRUE
SIX_EXPONENTIALS_APPLIES_TO_ROWS_LOG2_LOG3: TRUE
RATIONAL_PRODUCT_MAKES_EXP_PRODUCT_TRANSCENDENTAL: TRUE
SIX_EXPONENTIALS_CONTRADICTION_FROM_RATIONAL_PRODUCT: FALSE
LOG2_TIMES_LOG3_IRRATIONALITY_KNOWN: FALSE
LOG2_TIMES_LOG3_IRRATIONALITY_AVAILABLE_AS_INPUT: FALSE
SCHANUEL_PROVED: FALSE
```

## 5. Sources

- M. Waldschmidt, *The Legacy of Srinivasa Ramanujan*, for the matrix and
  exponential forms of the six exponentials theorem and logarithmic
  independence background:
  https://webusers.imj-prg.fr/~michel.waldschmidt/articles/pdf/LegacyRamanujan2013Text.pdf
- F. Calegari, V. Dimitrov and Y. Tang, *The Linear Independence of
  `1`, `zeta(2)`, and `L(2,chi_{-3})`*, Section 14, which explicitly records
  `log(2)log(3)` as unresolved and proves a different nearby-product theorem:
  https://www.math.uchicago.edu/~fcale/papers/L2chi.pdf

## 6. Reproduction

Run

```text
python computations/check_t4_log2_log3_six_exponentials_logic.py
```

The checker verifies the multiplicative-independence inputs and the logical
compatibility of a rational product with the theorem's conclusion.
