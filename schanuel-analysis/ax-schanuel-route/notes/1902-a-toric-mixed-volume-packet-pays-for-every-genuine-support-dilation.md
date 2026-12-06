# Note 1902. A toric mixed-volume packet pays for every genuine support dilation

## 1. Purpose

Note 1901 proves that an unbounded unimodular shear cannot help a reduced
irreducible hypersurface, and gives a higher-codimension counterexample to
any statement based only on expected codimension in the open torus.  The
counterexample is possible because its large supports are highly degenerate
at the compactification boundary.

This note records the exact theorem after that defect is excluded.  The
correct degree is a mixed intersection number of the *pulled-back* Newton
polytopes.  The correct normalized coefficient height is a mixed-volume
weight, not coefficient height divided by an arbitrary ordinary target
degree.

Under proper scheme-theoretic isolation and no boundary excess, every
genuine Minkowski support dilation pays the same multiplicative intersection
cost.  This yields a toric form of the packet hypothesis used in Note 1866.
It does not manufacture such a packet from standard exponentiation.

## 2. Mixed degrees and effective equation degrees

Fix an `n`-dimensional projective toric compactification `X_Delta` of
`T=G_m^n`, with ample divisor `H_Delta`.  Let `B_r` have dimension `d` and
codimension

\[
                              c=n-d.
\]

Let `F_(r,1),...,F_(r,c)` be Laurent equations after every toric quotient,
shear and pullback has been performed.  Write `P_(r,j)` for their Newton
polytopes in the original character lattice.  Translation of a polytope by
a lattice vector is immaterial: it only multiplies the equation by a
Laurent unit.

Use lattice-normalized mixed volume and put

\[
 D_r=n!V(P_{r,1},\ldots,P_{r,c},\Delta[d]),                 \tag{2.1}
\]

where `Delta[d]` means `d` copies of `Delta`.  For each equation put

\[
 D_{r,i}=n!V(P_{r,1},\ldots,\widehat{P_{r,i}},\ldots,
             P_{r,c},\Delta[d+1])                           \tag{2.2}
\]

and, when `D_(r,i)>0`, define its effective mixed degree

\[
                         \delta^{\rm mix}_{r,i}=D_r/D_{r,i}. \tag{2.3}
\]

If `P_(r,i)=delta_(r,i) Delta`, then

\[
 D_r=(\prod_i\delta_{r,i})\deg_\Delta(X_\Delta),
 \qquad
 \delta^{\rm mix}_{r,i}=\delta_{r,i}.                       \tag{2.4}
\]

Thus (2.3) is exactly the multivariate replacement for the denominator in
`H_(r,i)/delta_(r,i)`.  A support extension that enlarges an ordinary box
but changes `D_r` and `D_(r,i)` by the same factor does not dilute the
arithmetic weight.  This automatically discards degree growth in irrelevant
directions.

## 3. Strict no-boundary-excess packet theorem

### Theorem 3.1

Assume the following.

1. The closures of `F_(r,i)=0` define effective Cartier divisors on one
   fixed toric refinement of `X_Delta`.
2. They meet properly, their intersection is generically reduced along
   `B_r`, and the full scheme-theoretic intersection cycle is

   \[
                \prod_{i=1}^c\operatorname {div}(F_{r,i})
                =[\overline B_r].                            \tag{3.1}
   \]

   In particular there are no residual components in the torus and no
   excess components on the toric boundary.
3. The coefficient heights are `H_(r,i)`.  Let `R_r` denote the standard
   fixed-compactification arithmetic-intersection error (metric comparison,
   support cardinalities and the height of `X_Delta`).

Then

\[
                         \deg_\Delta B_r=D_r,                 \tag{3.2}
\]

and arithmetic intersection gives

\[
 \frac{h_\Delta(B_r)}{\deg_\Delta B_r}
 \le
 \sum_{i=1}^c H_{r,i}\frac{D_{r,i}}{D_r}
 +\frac{R_r}{D_r}
 =\sum_{i=1}^c\frac{H_{r,i}}{\delta^{\rm mix}_{r,i}}
 +\frac{R_r}{D_r}.                                          \tag{3.3}
\]

The same conclusion with `deg(B_r)<=D_r` holds if `B_r` is only one
generically reduced component; equality (3.2), which is needed for a sharp
efficient packet, uses the exact no-residual hypothesis (3.1).

The geometric identity (3.2) is the toric intersection formula.  Equation
(3.3) is arithmetic Bezout, with the `i`-th coefficient height multiplied
by the intersection number of all the other divisors and `d+1` copies of
the polarization.  In the simplex case (2.4), it is precisely

\[
 \frac{h(B_r)}{\deg B_r}
 \le\sum_i\frac{H_{r,i}}{\delta_{r,i}}+o(r),                 \tag{3.4}
\]

provided `R_r/D_r=o(r)`.  Hence Theorem 3.1 feeds directly into the packet
premise of Note 1866, with ordinary degrees replaced by effective mixed
degrees.

### Corollary 3.2: height opposition

Suppose `B_r=[r]B`, `B` is non-torsion, and the Tate-limit formula gives

\[
 \frac{h_\Delta(B_r)}{\deg_\Delta B_r}=\eta_Br+o(r),
 \qquad \eta_B>0.                                           \tag{3.5}
\]

Under Theorem 3.1 and `R_r/D_r=o(r)`, one necessarily has

\[
             \sum_i\frac{H_{r,i}}{\delta^{\rm mix}_{r,i}}
             \ge \eta_Br-o(r).                              \tag{3.6}
\]

Thus a no-boundary-excess exact packet cannot have mixed normalized height
`o(r)` unless the normalized canonical height of `B` is zero.  This is the
strict toric form of the Note 1864--1866 height gate.

## 4. Every genuine Minkowski dilation pays

The theorem above identifies the exact total budget.  A simple monotonicity
corollary turns genuine support dilation into a multiplicative bill.

Let `Q_(r,1),...,Q_(r,c)` be reference pulled-back Newton polytopes and put

\[
 D_r^0=n!V(Q_{r,1},\ldots,Q_{r,c},\Delta[d]).                \tag{4.1}
\]

Suppose, up to translations,

\[
                         P_{r,i}\supseteq E_{r,i}Q_{r,i},
 \qquad E_{r,i}\ge1.                                       \tag{4.2}
\]

Mixed-volume monotonicity and homogeneity give the rigorous lower bound

\[
                         D_r\ge
             \Bigl(\prod_iE_{r,i}\Bigr)D_r^0.               \tag{4.3}
\]

If the reference packet already has the natural scale

\[
                         D_r^0\ge a\deg_\Delta B_r           \tag{4.4}
\]

for a constant `a>0`, while the proposed packet is efficient,
`D_r<=A deg(B_r)`, then

\[
                         \prod_iE_{r,i}\le A/a.              \tag{4.5}
\]

Consequently no `E_(r,i)` can tend to infinity.  A proposed dilution
`H_(r,i)/E_(r,i)` has to pay the same product of `E_(r,i)` in intersection
degree.  If several equations share the load, the geometric-mean factor
`E_r=(prod E_(r,i))^(1/c)` is bounded as well.

This is the desired uniform post-cancellation amplification theorem in the
category where amplification means actual Minkowski containment of the
pulled-back supports.  It is independent of the norm of the shear matrix.

## 5. Why the hypotheses are sharp

### 5.1 Target degree is not pulled-back degree

For the shear example of Note 1901,

\[
 g_Q=z_1+z_2^{Q+1}-z_2^Q,
 \qquad (z_1,z_2)=(xy^Q,y),                                 \tag{5.1}
\]

the target Newton triangle has ordinary degree `Q+1`.  After pullback its
exponents are `(1,Q),(0,Q+1),(0,Q)`; translation by `(0,-Q)` gives

\[
                         \operatorname {Newt}(g_Q\circ\phi)
                         =\operatorname {conv}(0,e_1,e_2).   \tag{5.2}
\]

Hence its actual mixed amplification is one.  No matrix-norm theorem can
replace (4.2).

### 5.2 Open-torus expected codimension is insufficient

The determinant-minus-one generator change in Note 1901 cuts the same
codimension-two scheme in the torus while its degrees grow like `Q`.  It
violates (3.1) after compactification: high-degree initial forms have common
boundary/base-locus excess.  Its large Bezout product is exactly the budget
which (3.2) refuses to identify with the degree of the isolated point.

### 5.3 Arbitrary anisotropic growth

Without the containment hypothesis (4.2), mixed volume still gives the
exact budget (2.1), but there need not be a scalar `E_(r,i)` attached to each
polytope.  Thin anisotropic additions can be invisible to some mixed
directions.  The invariant statement is then (3.3), using
`delta^(mix)_(r,i)=D_r/D_(r,i)`.  A stronger scalar conclusion requires a
uniform convex-geometric width or inradius hypothesis; it is not a
consequence of nondegeneracy alone.

## 6. Exact remaining standard-exponential input

Theorem 3.1 is a closure theorem, not an entrance theorem.  Once a fixed
algebraic `B` is available, it says that an exact packet satisfying

\[
 \sum_i H_{r,i}/\delta^{\rm mix}_{r,i}=o(r),
 \qquad R_r/D_r=o(r),                                       \tag{6.1}
\]

forces normalized canonical height zero and hence the torsion-coset/ACE
conclusion used in Notes 1864--1866.

What remains missing is standard-exponential arithmetic that supplies such
a packet (or directly supplies ACE):

1. before the height route starts, algebraicity of the fixed projective
   direction/envelope (the G4 entrance in Note 1897);
2. after that entrance, exact equations for `[r]B` whose coefficients are
   simultaneously small at every archimedean conjugate and finite place as
   in (6.1), with controlled toric intersection error;
3. exact component isolation and boundary nondegeneracy, rather than only
   vanishing at the selected standard-exponential point.

Pure toric geometry provides none of these arithmetic inputs.  It proves
that unbounded shear cannot create them for free: transported support has
effective amplification one, while genuine pulled-back dilation pays the
mixed-intersection bill (4.3).

## 7. Verdict

Under strict proper isolation and no boundary excess, the mixed-volume
packet theorem is exact:

\[
 \boxed{
 \deg B_r=n!V(P_{r,1},\ldots,P_{r,c},\Delta[d]),\qquad
 \frac{h(B_r)}{\deg B_r}
 \le\sum_i\frac{H_{r,i}}{\delta^{\rm mix}_{r,i}}+o(r).}
\]

Any true Minkowski dilation of the pulled-back supports multiplies the same
intersection budget.  The only unresolved escape is not geometric degree
bookkeeping; it is the missing all-place standard-exponential construction
of an exact, boundary-clean, mixed-normalized-height `o(r)` packet.

Run

    python tools/check-note1902-toric-mixed-volume-packet.py

