# The terminal diagonal is a Leibniz--Hasse coefficient

The three factors in Note 1214 collapse to one standard negative-binomial
coefficient.  This isolates the precise algebraic identity behind the
terminal diagonal and separates it from the still-open Popov-filtration
identification.

## 1. Reindex the diagonal

Put

\[
 D=2s+1,\qquad j=\ell+1,\qquad m=p+j.                \tag{1}
\]

Then

\[
 D(D+1)^{\overline\ell}=D^{\overline j},
 \qquad {p+\ell+1\choose\ell+1}={m\choose j}.        \tag{2}
\]

Consequently the audited coefficient of Note 1214 is exactly

\[
 \boxed{c_{m,j}=(-1)^{j-1}{m\choose j}D^{\overline j}.} \tag{3}
\]

This is a useful normalization: the source distance is `j`, while `m` is
the current paired spine index.

## 2. Negative-binomial and Hasse form

The formal power-series identity

\[
 (1+x)^{-D}=\sum_{j\ge0}(-1)^j
 {D+j-1\choose j}x^j                              \tag{4}
\]

gives

\[
 j![x^j](1+x)^{-D}=(-1)^jD^{\overline j}.           \tag{5}
\]

Therefore

\[
 \boxed{c_{m,j}=-{m\choose j}\,j![x^j](1+x)^{-D}.} \tag{6}
\]

Thus (3) is the negative of the `j`-th Leibniz term obtained when an
`m`-th derivative is distributed between a factor `(1+x)^(-D)` and the
remaining paired-spine factor.  The binomial factor is forced by Leibniz,
not an empirical stars-and-bars correction.

## 3. Finite Toeplitz identity

For any truncation order `N`, let `T_D` be the lower triangular Toeplitz
matrix for multiplication by `(1+x)^D` on
`Q[x]/(x^(N+1))`.  Its diagonal is one, and (4) gives the exact inverse

\[
 (T_D^{-1})_{r,q}=(-1)^{r-q}
 {D+r-q-1\choose r-q}\quad(q\le r).                \tag{7}
\]

Indeed the `(r,q)` entry of `T_DT_D^(-1)` is the coefficient of
`x^(r-q)` in `(1+x)^D(1+x)^(-D)=1`.  After Hasse scaling by
`(r-q)!`, its `j`-th subdiagonal is `(-1)^jD^(overline j)`.
Multiplying by the Leibniz incidence coefficient `binom(m,j)` and moving
the `j=0` term to the other side gives (3).

This proves the finite Toeplitz/Leibniz identity at every order.

## 4. Exact remaining bridge

What is **not yet proved** is that the associated graded of the actual
slope-Popov elimination is precisely the Hasse-scaled Toeplitz operator
in (7), with paired-spine index `m`.  The required bridge is now a sharply
stated equality of two finite matrices:

1. start from the explicit wedge entries `E_(r,t)(u,a)` of Note 1215;
2. filter by `m=j+p` and pass to the paired associated graded;
3. show its row operation is `T_D^(-1)` and its column incidence matrix is
   the Leibniz matrix `binom(m,j)`.

Once this bridge is established, (7) proves all zero-below-diagonal
statements and (3) proves every paired diagonal is nonzero.  No conjectural
determinant evaluation remains inside the terminal window.

**Wedge-side update.**  Notes 1232--1234 establish the proposed
Pascal/Toeplitz description for the canonical high-tail wedge.  Its
diagonal chain is `binom(2s+1+p,q)`, and its next-column inverse is
multiplication by `(1+x)^(-(2s+1))`; restoring rational column factorials
supplies the Leibniz incidence factor.  The remaining bridge is now only
the identification of the lower actual slope-Popov rows with the same
filtered solution.  The determinant and associated-graded calculation
inside the wedge are complete.

## 5. Machine checks

`lean_checks/InteriorLoweringDiagonalCheck.lean` now proves (2) at the
natural-number level and identifies the positive magnitude in Note 1214
with `binom(m,j) D^(overline j)`.  The existing nonvanishing theorem then
applies immediately.

The raw wedge formula feeding this identity is independently audited by

```text
python tools/check-interior-high-tail-binomial-wedge.py 2 3 4 5 6 7
```

This comparison uses the defining polynomial-column generator, not the
closed formula itself.
