# Lean certifies the ORC algebraic core, not no-backflow

## Certified statements

`lean_checks/ORCCoreCheck.lean` compiles against the local Mathlib project.
It proves two statements.

First, in an arbitrary commutative ring, if

\[
Q=1-FA,\qquad Q_0=1-F,
\]

then

\[
\widehat Q=Q-Q_0=-F(A-1).
\]

No exponential function or formal power series is used in this certificate;
`F` and `A` are abstract ring elements.

Second, for every natural number `H`, if an `H x H` matrix over a commutative
ring is upper triangular and every diagonal entry is `d`, then

\[
\det M=d^H.
\]

This uses Mathlib's all-size theorem
`Matrix.det_of_isUpperTriangular`.  A field-valued specialization records the
ORC normalization directly:

\[
M_{ii}=r/2\quad\Longrightarrow\quad \det M=(r/2)^H.
\]

Thus finite certificates for only `H=1,2,3` are unnecessary.

## Exact boundary

The Lean file assumes, rather than proves, that the actual odd-residual
transition matrix is upper triangular and has diagonal `r/2`.  It therefore
does **not** yet formalize:

- the coefficients of `A(y)=(exp(y)-1)/y`;
- the Stirling-number coefficient formula;
- the passage from odd residuals to the corrected-Q basis;
- JNB, radial transport, or no-backflow in the old-row quotient;
- nonvanishing of the full Schanuel-route determinant.

Consequently this is an all-order certificate for the elementary algebraic
implication, not an all-order proof of ORC in the actual Hermite matrix.

## Reproduction

From `lean_checks` run:

```text
lake env lean ORCCoreCheck.lean
```

The command exits successfully with no diagnostics.
