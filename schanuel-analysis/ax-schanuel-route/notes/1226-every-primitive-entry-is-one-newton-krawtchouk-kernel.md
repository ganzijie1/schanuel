# Every primitive entry is one Newton--Krawtchouk kernel

The factorial and Pascal factors in the primitive wedge are not independent.
In Ferrers coordinates they combine into one standard binomial-interpolation
kernel.  This supplies the algebraic mechanism behind the face
triangularity of Note 1225.

## 1. Universal form

Write a row as

\[
 (\varepsilon,\eta,\rho,y),\qquad
 t=2\rho+\varepsilon,\qquad
 r=t+\eta+2y,
\]

and a column as `(delta,beta,P,X)`.  Recall

\[
 L=\min(2s+1+\rho,\,3s-2-\eta-2y).
\]

For `beta=0`, put

\[
\begin{aligned}
 c_0&=s+4+2\rho+\varepsilon+\eta+2y+X-\delta,\\
 A_0&=2s+1-\delta,\\
 k_0&=2s-6+\delta-2X-2\rho-\varepsilon-2\eta-4y.
\end{aligned}                                           \tag{1}
\]

For `beta=1`, put

\[
\begin{aligned}
 c_1&=s+2+2\rho+\varepsilon+\eta+2y-2X-\delta,\\
 A_1&=2s-1-2X-\delta,\\
 k_1&=2s-4+2X+\delta-2\rho-\varepsilon-2\eta-4y.
\end{aligned}                                           \tag{2}
\]

Then every primitive entry of Note 1218 is exactly

\[
 \boxed{
 U_{(\varepsilon,\eta,\rho,y),(\delta,\beta,P,X)}
 ={L!\over c_\beta!}{c_\beta\choose P}
 {A_\beta-2P\choose k_\beta}.}                       \tag{3}
\]

Here the right side is defined to be zero when `c_beta<P`; this is exactly
the old negative-factorial convention.  On the active support
`c_beta>=P`, all displayed factorials are ordinary nonnegative factorials.

Indeed the old factorial index is simply

\[
                         n=c_\beta-P,                 \tag{4}
\]

so

\[
 {L!\over P!n!}={L!\over c_\beta!}{c_\beta\choose P}. \tag{5}
\]

All dependence on the Ferrers depth `P` is now visible in the two binomial
factors of (3).

## 2. The finite-difference factor

For a formal variable `z`, the elementary identity

\[
 \sum_{h=0}^{q}(-1)^{q-h}{q\choose h}(1+z)^{A-2h}
 =z^q(z+2)^q(1+z)^{A-2q}                            \tag{6}
\]

follows immediately by the binomial theorem:

\[
 (1+z)^{A-2q}\big((1+z)^2-1\big)^q.
\]

Taking the coefficient of `z^k` gives

\[
 \sum_{h=0}^{q}(-1)^{q-h}{q\choose h}
 {A-2h\choose k}
 =[z^k]z^q(z+2)^q(1+z)^{A-2q}.                     \tag{7}
\]

Thus every Newton difference in the depth variable creates a zero of order
`q` at each of the two rational-curve endpoints `z=0,-2`.  This is the
precise two-endpoint source of the opposite triangular supports in Note
1225.  It also explains why the stable face is governed by pairs rather
than single scalar rows.

## 3. Relation with composition determinants

Formula (3) is a product of two binomial coefficients, of the same broad
type as the composition determinants evaluated by Brunat--Krattenthaler--
Lascoux--Montes.  Their proofs use multivariate Chu--Vandermonde
factorization.  Our matrix has an additional flagged truncation and the
piecewise row factor `L`, so their determinant theorem does not apply by a
literal substitution.  The applicable part is the proof mechanism: (6)--
(7) is the one-variable Chu--Vandermonde step needed for the flagged face
elimination.

## 4. Remaining splice

To prove Note 1225 at all orders, it remains to insert the four boundary
flags into (7):

1. use the row factor `L!/c!` to normalize the Newton differences;
2. stop the difference chain at the Ferrers bound `P+X<=s-3`;
3. evaluate the two endpoint coefficients selected by the pivot rows;
4. check that these evaluations give (2)--(3) and (5)--(8) of Note 1225.

This is now a finite coefficient-extraction calculation.  No unspecified
Popov basis, determinant guess, or analytic nonvanishing remains inside
the primitive wedge subproblem.

The identity (3) is independently checked against every entry of the
original primitive matrix by

```text
python tools/check-primitive-wedge-newton-kernel.py 3 4 5 6 7 8 9 10
```

`lean_checks/PrimitiveWedgeNewtonFactorCheck.lean` independently proves
over every commutative ring that

\[
 ((1+z)^2-1)^q=z^q(z+2)^q,
\]

the algebraic endpoint factor used in (6).
