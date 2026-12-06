# Simple-zero Ax--Schanuel bridge: a triangular fixed-field norm template

This is the smallest template that contains the actual arithmetic objects in
the isolated-fibre bridge of Note 1148: a square algebraic system, its
logarithmic Jacobian, a fixed coefficient field, and a cleared determinant.
It is a bookkeeping certificate, not a proof of the bridge.

## 1. A triangular `m=2` simple-zero system

Take `K=Q(sqrt(2))` and define

\[
 P_1=X_1-\alpha,
 \qquad
 P_2=\left(1+{\sqrt2\over3}\right)X_2
      +{\sqrt2\over2}X_1-\beta,
\]

where `alpha,beta` lie in `K`.  At the chosen fibre `c=(alpha,c_2)` with
`P_2(c)=0`, the logarithmic Jacobian from Note 1148 is triangular:

\[
 J_P(c)=
 \begin{pmatrix}
 1&0\\[2pt]
 \sqrt2/2&1+\sqrt2/3
 \end{pmatrix},
 \qquad
 \Delta=\det J_P(c)=1+{\sqrt2\over3}.
\]

This is a genuine simple-zero determinant: `Delta != 0` in both embeddings.
Every coefficient has denominator dividing `D=6` (using the common safe
denominator for `sqrt(2)/2` and `sqrt(2)/3`), and the `2x2` determinant has
uniform exponent `M=2`.

Thus

\[
 I=6^2\Delta=36+12\sqrt2\in\mathcal O_K,
 \qquad
 N(I)=36^2-2\cdot12^2=1008.
\]

The product over both embeddings is

\[
 |N(\Delta)|={1008\over6^4}={7\over9}.
\]

The norm contradiction threshold for this packet is `6^{-4}=1/1296`.
Again the toy does not meet that analytic smallness threshold; it precisely
isolates what a genuine interpolation estimate must improve.

## 2. What is automatic in the triangular case

For a triangular `m x m` Jacobian with diagonal entries
`u_i=a_i/D^{e_i}` and off-diagonal entries in `K`,

\[
 \Delta=\prod_i u_i,
 \qquad
 M=\sum_i e_i,
 \qquad
 D^M\Delta\in\mathcal O_K
\]

after enlarging `D` once to clear the off-diagonal coefficients.  The norm
bookkeeping is then exact and no cancellation between Leibniz terms occurs.

## 3. What fails in general `m`

For a non-triangular interpolation matrix, the determinant is a sum of
`m!` Leibniz terms.  A coefficientwise denominator bound still gives the safe

\[
 M=\max_{\pi\in S_m}\sum_i e_{i,\pi(i)},
\]

but this does not give a useful lower bound after conjugation: distinct terms
may cancel in one or several embeddings.  The missing Ax--Schanuel input is a
uniform, fixed-field estimate for the complete conjugate product of the
nonzero determinant, with constants strict enough to beat `D^{-dM}` as the
interpolation order grows.

The finite stable-boundary minors address only nonvanishing of selected
leading coefficients.  They do not supply the branch packet, the uniform
field, or the all-conjugate analytic bound.

## 4. Reproducible check

Run

```text
python tools/check-ax-simple-zero-triangular-norm.py
```

The checker represents `a+b*sqrt(2)` exactly, computes `J`, its cleared
integral determinant, both embeddings, and the norm threshold.
