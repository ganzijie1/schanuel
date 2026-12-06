# Note 1898. The degenerate Riordan tail has an exact linear largest Smith factor

## 1. Audit of Notes 1867--1887

The end of the present Schanuel route separates into three logically
different ledgers.

### All-order theorems

* Note 1867 solves the denominator of the degenerate three-layer system.
* Notes 1871, 1872, 1876, 1879, 1882, 1884, and 1887 prove height/place or
  capacity no-go statements for the proposed one-point algebraization
  routes.  Their positive conclusions remain explicitly conditional on a
  new algebraization or positive-capacity packet.
* Note 1878 proves the formal Ferrers boundary unit, but not strict passage
  through the finite jet window.
* Note 1881 proves that the naive strict-boundary statement is false.
* Note 1886 proves the exact Riordan factorization and every degenerate
  Ferrers-minor lower bound.

### Exact reductions with an unproved arithmetic endpoint

* Notes 1868--1870 reduce the actual determinant and Smith problem to the
  Hermite residual tail.  Their displayed all-order determinant/Smith
  patterns are finite evidence.
* Notes 1873--1875 reduce the desired actual Smith bound to Pascal LDU,
  bordered minors, and mixed tau coefficient congruences.
* Notes 1877, 1880, and 1883 identify the same congruences as imbalanced
  three-node tau/Pluecker packets.  Note 1877 proves the excess-one Hurwitz
  packet; excess at least two remains open.
* Note 1885 gives an exact labelled flagged-Schur orbit sum, but the needed
  stabilizer-stratified cancellation has not been constructed.

The smallest common arithmetic endpoint is therefore the Hurwitz/Ferrers
homotopy statement

\[
 {m!P_{D,k,m}\over2^{k(D-1)}}\in\mathbb Z
\]

and its bordered-minor analogue.  It is proved for \(m=0,1\), experimentally
true in the audited range, and open for \(m\ge2\).  Positive capacity does
not replace this statement: Note 1887 requires an independent analytic
packet which has not been constructed.

The result below does not claim that missing homotopy theorem.  It closes a
strictly prior arithmetic question left implicit by Note 1886: the exact
largest Smith factor of the solved degenerate Riordan tail.

## 2. Reduction to one binomial Toeplitz matrix

Let \(T_D^{(0)}\) be Note 1886's degenerate Hermite residual tail.  That note
proves

\[
 T_D^{(0)}=2^{D-1}L_DU_D,                               \tag{2.1}
\]

where \(L_D\in\operatorname {GL}_D(\mathbb Z)\), and \(U_D\) is the upper
Toeplitz finite section with symbol

\[
 ((1-z)(1-z/2))^D.
\]

Multiplication by \((1-z)^D\) modulo \(z^D\) is another integral upper
unitriangular matrix.  It commutes with multiplication by
\((1-z/2)^D\).  Hence, over \(\mathbb Z_2\), \(T_D^{(0)}\) is equivalent to

\[
 V_D=2^{D-1}(I-Z/2)^D,                                 \tag{2.2}
\]

where \(Z\) is the nilpotent upper shift.  In particular

\[
 (V_D^{-1})_{i,i+d}
 =2^{-(D-1+d)}{D+d-1\choose d},qquad0\le d<D.          \tag{2.3}
\]

## 3. Exact largest invariant factor

For a nonsingular integral matrix over (mathbb Z_2), the exponent of its
largest Smith factor is the least \(q\) for which \(2^qV_D^{-1}\) is
integral.  Formula (2.3) gives

\[
 q_D^{(0)}=\max_{0\le d<D}\left\{
 D-1+d-v_2{D+d-1\choose d}\right\}.                    \tag{3.1}
\]

For \(d\le D-1\),

\[
 v_2((D-1)!)+v_2{D+d-1\choose d}
 =v_2\left({(D+d-1)!\over d!}\right).                 \tag{3.2}
\]

The product on the right contains the consecutive subproduct
\((d+1)(d+2)\cdots(2d)\).  Its valuation is exactly

\[
 v_2((2d)!)-v_2(d!)=d,                                 \tag{3.3}
\]

so every term in (3.1) is at most
\(D-1+v_2((D-1)!)\).  At \(d=D-1\), Legendre's formula gives

\[
 v_2{2D-2\choose D-1}=s_2(D-1),
\]

and equality follows.  Therefore

\[
 \boxed{q_D^{(0)}=D-1+v_2((D-1)!)\le2D-2.}             \tag{3.4}
\]

This is an all-order theorem.  It proves for the degenerate Riordan tail
the exact formula observed for the actual tail in Note 1870, but it does
not identify their Smith forms through the non-strict homotopy.

## 4. The first invariant and total determinant

The entries of (2.2) on the \(d\)-th superdiagonal are

\[
 (-1)^d2^{D-1-d}{D\choose d}.                          \tag{4.1}
\]

Writing \(h=D-d\), the identity

\[
 {D\choose d}={D\over h}{D-1\choose d}
\]

and the elementary inequality \(h-1\ge v_2(h)\) show that every entry is
divisible by \(2^{v_2(D)}\).  Equality occurs at \(d=D-1\).  Thus the first
Smith factor is exactly

\[
 \boxed{2^{v_2(D)}.}                                   \tag{4.2}
\]

Finally, the unit triangular factors in (2.1) give

\[
 \boxed{v_2(\det T_D^{(0)})=D(D-1).}                   \tag{4.3}
\]

Equations (3.4), (4.2), and (4.3) give exact lower endpoint, upper endpoint,
and total mass of the degenerate Smith polygon.  The internal invariant
factors need not be guessed in order to obtain the sharp linear inverse
denominator.

## 5. Consequence for the remaining route

There is now no unresolved inverse-denominator problem at the degenerate
endpoint: its largest exponent is exactly (3.4), and every Ferrers minor
already satisfies Note 1886's bound.  The first genuinely missing
arithmetic proposition is transport through the actual mixed-tau homotopy,
not another degenerate Smith computation.  Concretely, the next target is
the excess-two Hurwitz packet, preferably simultaneously for the bordered
minors; proving only its leading determinant specialization would still
leave PL2 and PL3 open.

The checker `tools/check-note1898-degenerate-riordan-smith-extremes.py`
audits the Toeplitz inverse formula, both extreme Smith factors, the
determinant, and exact Smith forms in finite ranks.
