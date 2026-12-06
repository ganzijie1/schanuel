# Note 1897. Fixed toric quotients preserve the natural height wall

## 1. The shortest honest closing chains

The present dependency graph has two logically different entrances.

Before an algebraic projective direction is known, the classical chain is

\[
 \text{minimal counterexample}
 \dashrightarrow G3\dashrightarrow G4
 \dashrightarrow G6/\mathrm{ACE}
 \longrightarrow\text{anchored contradiction}.                   \tag{1.1}
\]

Here (G3) is a fixed controlled (\overline{\mathbf Q})-envelope for
accumulating rational scalars, (G4) is algebraicity of the projective
direction, and (G6) is existence of a nonzero algebraic-valued exponential
character.  The first three arrows remain open.  The weaker OTCRC target of
Notes 1759 and 1762 would bypass (G4-G6), but its missing premise is already
one fixed exact toric cut on an accumulating radial set.

After (G4), write (a=\lambda\alpha),
(b=e^{\lambda\alpha}), and (B=\operatorname {Loc}(b)).  The shortest
height chain is

\[
 \begin{array}{c}
 \text{efficient exact Chow packet}\cr
 \Delta_r=O(\deg B_r),\quad
 \sum H_{r,j}/\delta_{r,j}=o(r)
 \end{array}
 \Longrightarrow h(B_r)=o(r\deg B_r)
 \Longrightarrow \widehat h(B)=0
 \Longrightarrow B\text{ torsion coset}
 \Longrightarrow \mathrm{ACE}\Longleftrightarrow\mathrm{TFDC}.   \tag{1.2}
\]

The first implication is Note 1866, the middle implications are Note 1864,
and the last equivalence is Note 1861.  Note 1871 is only an ACE pressure
test.  Note 1872 is the genuine no-ACE prototype: exactification and optimal
component isolation are available, but every efficient exact equation has
normalized height (\Omega(r)).

Thus the quartic loss of Notes 1876, 1879 and 1884 is not an assumption in
(1.2).  It is the cost of one particular attempt to derive the first arrow:
recovering all quotient coordinates from a polynomial shift-orbit frame.
A different construction could bypass that quartic matrix, but it would
still have to contradict the intrinsic positive height in Note 1864.

## 2. Fixed toric quotient theorem

Let (B\subset\mathbf G_m^n) be irreducible and let

\[
 \phi_A:\mathbf G_m^n\longrightarrow\mathbf G_m^m,qquad
 y\longmapsto(y^{A_1},\ldots,y^{A_m})                         \tag{2.1}
\]

be a surjective torus homomorphism, so the integer matrix (A) has row rank
(m).  Put (C=\overline{\phi_A(B)}).  Power maps commute exactly:

\[
 \phi_A([r]y)=[r]\phi_A(y),\qquad
 \phi_A([r]B)=[r]C.                                           \tag{2.2}
\]

### Theorem 2.1

Assume that (B) contains the selected point (b) and that ACE fails at
(b).  Then exactly the following alternatives remain for a fixed toric
quotient.

1. If (C\subsetneq\mathbf G_m^m), then (C) is not a torsion coset and
   
   \[
   \frac{h([r]C)}{r\deg([r]C)}\longrightarrow
   \frac{\widehat h(C)}{\deg C}>0.                            \tag{2.3}
   \]

2. If (C=\mathbf G_m^m), the quotient supplies no nonzero equation and
   hence no Chow cut to pull back.

Indeed, if a proper (C) were a torsion coset, some nonzero character
(u\in\mathbf Z^m) would be constant at a root of unity on (C).  Pullback
gives

\[
 y^{A^tu}=\zeta\quad\text{on }B.                              \tag{2.4}
\]

Full row rank makes (A^t u\ne0), so (b^{A^tu}=\zeta) is ACE, a
contradiction.  Therefore a proper image is non-torsion.  Toric Bogomolov
and the Tate-limit height formula then give (2.3).

This is the quotient version of Note 1864: a fixed toric projection can
change the positive constant and the degree exponent, but not the linear
(r)-slope of normalized height.

## 3. Consequence for geometric Chow packets

Suppose a proposed packet is obtained from finitely many fixed toric
quotients (\phi_{A_j}), by taking equations of
(C_{j,r}=[r]C_j) and pulling them back to (B_r=[r]B).
Under no ACE, every quotient falls into one of two classes:

* a full-torus image, which contributes no equation;
* a proper non-torsion image, whose efficient exact equations retain
  normalized height (\Omega(r)).

For the second assertion, if a codimension-one image is cut by a
near-optimal-degree equation (G_{j,r}), the factor-height argument of
Note 1872 gives

\[
                 h(G_{j,r})/\deg G_{j,r}=\Omega(r).           \tag{3.1}
\]

In higher codimension, any efficient complete-intersection presentation
with total degree (O(\deg C_{j,r})) cannot have normalized equation-height
sum (o(r)), since arithmetic Bezout would contradict (2.3).  Pullback by
the fixed monomial map only multiplies degrees by constants depending on
(A_j); it does not turn the linear slope into little-(o(r)).

Hence a finite fixed toric-quotient packet cannot satisfy Note 1866 under
no ACE.  If it does produce a proper torsion image, it has already proved
ACE through (2.4).

The same conclusion holds for any bounded family of integer matrices:
there are only finitely many matrices of fixed shape with entries bounded
by (H), so an infinite sequence contains a fixed matrix subsequence.

## 4. What geometry can still do

The theorem does not rule out every geometric idea.  It identifies the
minimum way a genuine alternative must leave the audited category:

1. use (r)-dependent toric maps of unbounded combinatorial complexity;
2. use a non-toric correspondence carrying new standard-exponential
   arithmetic information;
3. construct a positive-capacity/all-place smallness packet rather than
   a one-point orbit inverse; or
4. prove ACE/TFDC directly by forcing one subgroup direction to repeat.

The first option must include its growing map degree and coefficient height
in the Chow ledger.  It is not automatically quartic, but it is no longer a
bounded-complexity geometric bypass.  The second and third are precisely
where standard exponentiation, absent from the free algebraic models, would
have to enter.

Ordinary normalization, resolution, fixed isogenies, fixed monomial
projections, and products of finitely many such quotients are therefore
height-neutral reorganizations.  They may simplify exactification, but they
cannot supply the strict (o(r)) slope.

## 5. Audit verdict

The current shortest closure after algebraic direction is still (1.2).
There is no separate geometric theorem missing between Target B and ACE.
The only missing step is the construction of an efficient exact packet with
an all-place little-(o(r)) height bound.

The strongest proved narrowing is:

\[
 \boxed{
 \text{fixed toric geometry}
 \Longrightarrow
 \text{ACE already, or no cut, or the same positive height wall}.}
                                                                    \tag{5.1}
\]

Thus fixed geometric quotients cannot bypass either the intrinsic
Note-1864 height opposition or the quartic cost of the currently known
orbit-frame exactification.  A successful replacement must be arithmetically
new, not merely a different fixed toric presentation.

Run

    python tools/check-note1897-fixed-toric-quotient-height-wall.py

