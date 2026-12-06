# Note 1871. The log-product curve solves exactification but fails the height slope

## 1. Scope and the smallest defect-one test

Assume, only for this pressure test, that

\[
 \alpha=(\log 2)(\log 3)\in\overline{\mathbf Q}^{*},\qquad
 K=\mathbf Q(\alpha).
\]

For every positive integer \(r\), let

\[
 \mathcal B_r:\quad X_1X_2=r^2\alpha,\qquad
 Y_1=2^r,\qquad Y_2=3^r
 \subset \mathbf A^2_X\times\mathbf G_m^2.                 \tag{1.1}
\]

It contains the actual standard-exponential point

\[
 p_r=(r\log2,r\log3,2^r,3^r).                               \tag{1.2}
\]

The variety \(\mathcal B_r\) is an irreducible curve in a four-dimensional
ambient space, hence has codimension three and defect
\(\dim\mathcal B_r=2-1\).  This is a specialization of the linear-algebraic
Global Hermite--Chow packet of Note 1866 to a full mixed relation locus.

There is an essential scope boundary.  Here \((2,3)\) is already algebraic,
so ACE holds trivially and the toric closure used in Notes 1864--1866 is a
point.  The curve \(\mathcal B_r\) is not that toric \([r]B\).  The results
below are a strict pressure test for exactifying and cutting out this mixed
curve; they do not show that the main no-ACE toric branch is impossible.

## 2. Exact truncated quotient dimension

Let \(V_D\) be the polynomials of total degree at most \(D\) in
\(X_1,X_2,Y_1,Y_2\), and put

\[
 Q_{r,D}=V_D/(I(\mathcal B_r)\cap V_D).                       \tag{2.1}
\]

Writing \(x=X_1\) and \(c_r=r^2\alpha\), one has

\[
 K[\mathcal B_r]\simeq K[X_1,X_2]/(X_1X_2-c_r)
 \simeq K[x,x^{-1}],\qquad X_2=c_rx^{-1}.                    \tag{2.2}
\]

Every monomial of ambient total degree at most \(D\) reduces uniquely to a
linear combination of

\[
 1,X_1,\ldots,X_1^D,X_2,\ldots,X_2^D.                        \tag{2.3}
\]

These Laurent monomials have distinct exponents.  Therefore

\[
                         \boxed{\dim_KQ_{r,D}=2D+1}.          \tag{2.4}
\]

The minimal dual frame needs exactly \(2D+1\) scalar coordinates for one
candidate equation; coefficient extraction in (2.3) attains the bound.  If
one retains only the toric point \((2^r,3^r)\), its quotient has dimension
one.  The other \(2D\) coordinates are precisely the logarithmic directions
needed to see the product relation.

## 3. Optimal intersection, wrong height slope

In \(\mathbf P^2_X\times(\mathbf P^1)^2_Y\), the closure is cut out by

\[
 X_1X_2-r^2\alpha X_0^2,\qquad
 Y_1-2^rY_0,\qquad Z_1-3^rZ_0.                               \tag{3.1}
\]

This regular sequence has degrees \((2,1,1)\), so

\[
 c=3,\qquad \Delta_r=2=\deg\mathcal B_r.                    \tag{3.2}
\]

Thus component isolation is optimal.  Its normalized equation-height sum is

\[
 \frac{h(r^2\alpha)}2+r\log2+r\log3
 =r\log6+\log r+O_\alpha(1),                                \tag{3.3}
\]

not \(o(r)\).

This cannot be repaired by another bounded-intersection-degree presentation
of this same mixed curve.  Intersecting \(\mathcal B_r\) with \(X_1=X_0\)
gives

\[
 q_r=(1,r^2\alpha,2^r,3^r),\qquad
 h(q_r)=r\log6+O_\alpha(\log r).                             \tag{3.4}
\]

Arithmetic Bezout for this slice and then for any complete intersection in
which \(\mathcal B_r\) is isolated gives

\[
 h(q_r)\le
 \Delta_r\left(\sum_jH_{r,j}/\delta_{r,j}
 +O\!\left(\log r+1+\sum_j\log(\delta_{r,j}+1)\right)\right).\tag{3.5}
\]

If \(\Delta_r=O(\deg\mathcal B_r)=O(1)\), the positive integer degrees are
bounded, and hence

\[
 \boxed{\sum_jH_{r,j}/\delta_{r,j}=\Omega(r)}.               \tag{3.6}
\]

This lower bound concerns equations isolating \(\mathcal B_r\) only.  It is
not asserted for the distinct no-ACE toric varieties of Note 1864.

## 4. The only constant branch norms are monomials

The additive hyperbola has the canonical involution

\[
 \tau(x)=c_r/x,qquad \tau(X_1)=X_2.                         \tag{4.1}
\]

For nonzero \(R\in K[x,x^{-1}]\), its quadratic branch norm is

\[
 N_\tau(R)=R(x)R(c_r/x).                                    \tag{4.2}
\]

The units of the Laurent UFD are exactly \(ax^m\).  Hence

\[
 N_\tau(R)\in K^*
 \quad\Longleftrightarrow\quad
 R=ax^m\quad(a\in K^*,\ m\in\mathbf Z),                    \tag{4.3}
\]

and then \(N_\tau(R)=a^2c_r^m\).  A Hermite residual vanishing at
\(p_r\) cannot have a nonzero monomial remainder, because
\(r\log2\ne0\).  Therefore

\[
 \boxed{R(p_r)=0\Longrightarrow
 R=0\text{ in }K[\mathcal B_r]
 \text{ or }N_\tau(R)\notin\overline{\mathbf Q}.}            \tag{4.4}
\]

Even the monomial exception is not standard-exp compatible.  The involution
sends

\[
 (r\log2,r\log3,2^r,3^r)
 \longmapsto(r\log3,r\log2,2^r,3^r),                         \tag{4.5}
\]

but exponentiating the swapped additive pair gives \((3^r,2^r)\).  Thus
\(N_\tau(X_1)=r^2\alpha\) is a constant algebraic branch norm, but not an
exp-compatible norm of the kind required in Notes 1851, 1862, and 1866.

## 5. Consequence for the existing Hermite packet

The log-product radial matrix of Note 1598 restricts polynomials to

\[
 X_1=s,\quad X_2=\alpha/s,\quad Y_1=2,\quad Y_2=3.            \tag{5.1}
\]

Its Laurent-coefficient rows are the algebraic quotient coordinates in
(2.3), enlarged by radial derivatives.  If every zeroth-order coefficient
vanishes, the auxiliary polynomial is already in \(I(\mathcal B_1)\); no
norm or product formula is needed.  If not all vanish but the residual has
the selected Hermite zero, (4.4) says that the canonical two-branch norm is
nonconstant.  Norms of the individual algebraic coefficients exist, but
analytic smallness at \(s=\log2\) does not make those separate coefficients
small.

Thus the exact arity-two dichotomy is:

1. coefficientwise Ferrers conditions give exact ideal membership directly,
   while equations isolating this curve pay the linear height slope (3.6); or
2. a merely pointwise Hermite residual is not exact, and its canonical branch
   norm remains a nonconstant function on the hyperbola.

For this special algebraic endpoint, exactification and optimal component
isolation are not the limiting steps.  The obstruction is the linear toric
height already present in \((2^r,3^r)\).  This does not settle the main
no-ACE branch; it shows that proving \((\log2)(\log3)\) transcendental via
these mixed dilation curves requires a different arithmetic cancellation,
not a lower-height presentation of the same curve.

## 6. Reproducibility and status

Run

```text
python tools/check-note1871-logproduct-chow-packet.py
```

The checker verifies the \(2D+1\) normal-form count, codimension and
intersection-degree ledger, linear height slope, Laurent-unit norm criterion
on exact samples, and failure of branchwise exponential compatibility.  This
note does not prove the transcendence of \((\log2)(\log3)\), ACE, or
Schanuel's conjecture.
