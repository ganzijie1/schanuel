# The p=41 vertical residual and its bordered Fitting ideal

## Status

`EXACT FINITE LINEAR-ALGEBRA CERTIFICATE` for `Q=5`, `K=48`, vertical
sheets `02`, and `p=41`.  The unbordered first Bockstein matrix has one
residual factor; primitive one-sided borders restore a unit maximal minor.

## 1. The correct first Bockstein matrix

Here `t_p=20`, but a period shift increases derivative order by

\[
 6t_p=120=3(p-1).
\]

Thus `D^p=a_pD` with `a_p=2` gives multiplier `a_p^3=8`, not `a_p`.
For rows `R_0,...,R_23` of the `K=48` coefficient matrix, put

\[
 B_{c,0}=R_c\quad(0\leq c<20),\qquad
 B_{c,1}=\frac{R_{c+20}-8R_c}{41}\quad(0\leq c<4).               \tag{1.1}
\]

The resulting `24 by 24` matrix `B` has

\[
 \operatorname{rank}_{\mathbf F_{41}}B=23,
 \qquad \operatorname{Smith}_{41}(B)=(0^{23},1).                 \tag{1.2}
\]

This is the `delta_41=1` residual found in Round20 after removal of the
Kummer volume.

## 2. Exact kernels and the cross-class relation

Normalized so that the last coordinate is one, a left kernel vector is

```text
l = (16,26,37,28,24,7,35,38,23,20,26,7,8,23,2,1,3,32,11,3,
     34,18,38,1).
```

The first twenty entries multiply `B_(c,0)`; the last four multiply
`B_(0,1),...,B_(3,1)`.  Hence the unique cross-block relation is

\[
 \sum_{c=0}^{19}l_cB_{c,0}
 +34B_{0,1}+18B_{1,1}+38B_{2,1}+B_{3,1}=0\pmod {41}.             \tag{2.1}
\]

A normalized right kernel vector, in the coefficient basis
`1,X,...,X^23`, is

```text
r = (27,28,36,19,18,34,0,27,1,35,10,7,40,27,21,38,20,17,14,24,
     29,30,2,1).
```

Thus the missing evaluation direction is the explicit degree-23 polynomial
with these coefficients.  Its only zero coordinate is the coefficient of
`X^6`; this explains the one exceptional replacement minor below.

## 3. Character and Bernoulli test

The element `2` has order twenty modulo 41.  The exact `C_20` Fourier
transform of the `h=0` part of `l` is

```text
(1,5,6,3,1,37,27,38,18,18,0,10,17,13,20,12,8,24,35,27).
```

Its support contains 19 of the 20 characters; only character 10,
`c -> (-1)^c`, is absent.  In particular the relation is not a single
Dirichlet character and cannot be a short sum of character eigensequences:
its canonical Fourier expansion needs nineteen components.

At the fixed elliptic point `lambda=-1/2`, this rules out a reduction to one
classical generalized-Bernoulli moment.  Fourier inversion always permits a
tautological expression using nineteen character moments, and the
Katz-measure formulation of Note 487 may package that full mixture.  The
finite calculation does not rule out such a full elliptic/Bernoulli identity;
it rules out the useful single-character or bounded-character explanation.

## 4. Bordered maximal minors

Adjoin the primitive cokernel representative `F=l` as a column.  Index the
25 maximal minors by the deleted column, with index 24 denoting the new
column.  Their `41`-adic valuations are

```text
(0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1).
```

Thus 23 minors are units and the maximal-minor Fitting ideal is the unit
ideal.  The exceptional original column is `X^6`, matching `r_6=0`; deleting
the new column recovers `det B`, of valuation one.

Dually, adjoin `r^T` as a row.  The 25 maximal-minor valuations are

```text
(0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1).
```

Every replacement-row minor is a unit.  The cross-symbol pairings for these
particular primitive borders are

\[
 l^Tl=9,\qquad r^Tr=30\pmod {41}.                                \tag{4.1}
\]

The double border

\[
 \begin{pmatrix}B&l\\r^T&0\end{pmatrix}
\]

has Smith profile `(0^25)`.  It restores the missing pivot completely.

More generally, a column `F` retains the residual only if

\[
 l^TF=0\pmod {41},                                                \tag{4.2}
\]

and a row `G` retains it only if `Gr=0 mod 41`.  A generic primitive border
therefore destroys the extra Fitting factor.  Any proposed exponential-
residual coupling must prove the non-generic cross-symbol vanishing (4.2),
not merely append an independent residual coordinate.

## 5. Reproduction

Run:

```powershell
python ax-schanuel-route\check-q5-p41-residual-kernel-border.py
```

The checker constructs the division packets and derivative rows exactly,
forms (1.1), verifies both kernels and the 19-character Fourier support, and
computes every maximal minor through exact truncated-DVR Smith elimination.
