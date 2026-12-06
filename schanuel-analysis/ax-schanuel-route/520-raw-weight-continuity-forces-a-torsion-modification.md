# Raw weight continuity forces a torsion modification

## Status

`EXACT AUDIT / NO-GO LEMMA / TARGET`.  At `Q=7,p=59`, sheets `12`, the
fixed-fibre divided Hasse--Bockstein construction is legitimate and its
rank-one residual block is exact.  Its current weight-dependent recurrence
coordinates, however, do not form an integral analytic matrix on either
Teichmuller disc.  The failure is stronger than a missing choice of analytic
basis: it rules out every left/right gauge over the integral Tate/Iwasawa
weight algebra.  Consequently Target 3.1 cannot be completed by an
invertible analytic change of the present raw lattice.  One must either
recompute directly in an Eisenstein--Iwasawa/Katz--Mahler lattice or insert
an explicitly controlled noninvertible elementary modification and retain
its torsion cone.

## 1. The fixed multiplier is well normalized

Let `L_i` be the low row and `E_i` the corresponding high row.  For the
fixed fibre the Hasse multiplier is

\[
 H^3=(-4)^3=-64\pmod {59},
\]

and the divided row is

\[
 b_i(m)=\frac{E_i-mL_i}{59}.                               \tag{1.1}
\]

Any other fixed integral lift is `m'=m+59u`.  Then

\[
 b_i(m')=b_i(m)-uL_i.                                     \tag{1.2}
\]

Thus changing the lift acts on the full comparison matrix by a lower block
unitriangular row operation

\[
 \begin{pmatrix}I&0\\-uI&I\end{pmatrix},                 \tag{1.3}
\]

with determinant one.  The row lattice, determinant, Smith profile, and
primitive fixed-fibre residual line are independent of this choice.  The
checker verifies (1.2) entrywise for `u=7`; the formula proves it for every
`u`.  The multiplier `-64` is therefore not the normalization defect.

## 2. A necessary congruence for analytic matrices

On the closed unit disc put `Lambda=Z_59<s>`, the integral Tate algebra.
Equivalently one may use the Iwasawa algebra `Z_59[[T]]` with arithmetic
parameter `T=(1+59)^s-1`.  If `A(s)` is an integral analytic scalar,
then

\[
 A(s+59)\equiv A(s)\pmod {59}.                             \tag{2.1}
\]

This follows termwise in the local or Iwasawa coordinate (equivalently,
because reduction modulo 59 factors through the residue of `s`).  The
statement applies entrywise to matrices.

There is a useful gauge-invariant strengthening.

### Lemma 2.1 (analytic unit gauges preserve continuity)

Suppose

\[
 B_{\rm raw}(s)=U(s)A(s)V(s)                              \tag{2.2}
\]

at integral weights, where `A` has entries in `Lambda` and
`U,V in GL_n(Lambda)`.  Then

\[
 B_{\rm raw}(s+59)\equiv B_{\rm raw}(s)\pmod {59}.         \tag{2.3}
\]

Indeed (2.1) applies separately to `U,A,V`; multiplication preserves the
congruence.  The same conclusion holds if a fixed analytic unit scalar is
also inserted.  Hence violation of (2.3) excludes every analytic invertible
left/right gauge, not merely the identity gauge.

## 3. Exact failure for the two `Q=7` discs

Use the raw derivative-polynomial packet basis and the legal multiplier
`-64`.  Direct exact arithmetic gives

\[
\begin{array}{c|c|c}
K_0&\#\{(i,j):B_{ij}(0)\ne B_{ij}(59)\bmod59\}
&F(0),F(59)\\ \hline
4&1223&(54,23)\\
32&1226&(30,39),
\end{array}                                                 \tag{3.1}
\]

where there are 2304 entries and `F=det(B)/59 mod 59`.  By Lemma 2.1,
neither assignment is the specialization of an integral analytic matrix,
even after arbitrary analytic unit row and column gauges.  In particular,
the raw entries are not `Z_59`-analytic functions of `s` in these fixed
coordinates.

This does not contradict the abstract Katz--Mahler interpolation described
in Note 495.  It says that the recurrence packet lattice used by the checker
is not related to that analytic lattice by an invertible integral analytic
map.

## 4. Why the finite-field derivative is not an analytic derivative

The degree-`<59` representative of the sampled function has derivatives
`11` and `39` at the observed roots.  This is data about a function on
`F_59`, not about a chosen lift to `Z_59[[s]]`.  The polynomial

\[
 X^{59}-X                                                   \tag{4.1}
\]

vanishes at every sample but has derivative `-1` modulo 59.  Therefore no
finite scan of one complete residue system determines the analytic
derivative without a degree bound or a Mahler-coefficient estimate.

A direct same-residue computation is also diagnostic but not curative:

\[
\begin{array}{c|c|c|c|c}
K_0&s_0&G=\det B(s_0)/59^2&H_{\rm raw}&-G/H_{\rm raw}\\ \hline
4&55&7&31&15\\
32&52&55&34&14.
\end{array}                                                 \tag{4.2}
\]

Here `H_raw` uses the values at `s_0` and `s_0+59`.  Since the matrix
assignment already fails (2.3), the formal digits 15 and 14 are no more
canonical than the former interpolation digits 53 and 47.  None of these
four numbers is a certified Katz-disc Hensel digit.

## 5. The primitive line is only fibrewise at present

At each exceptional fixed fibre, saturation leaves a single nonunit Smith
block.  Its kernel/cokernel framing is therefore a genuine primitive
rank-one residual line at that fibre.  Lemma 2.1 prevents transporting this
line over the weight disc by invertible analytic gauges of the current raw
matrices.

An invertible gauge could not have changed the integral lattice or created
torsion in its cokernel.  The observed discontinuity indicates that the
comparison with a Katz lattice, if it exists, must change the lattice.  The
minimal algebraic possibilities are:

1. construct the matrix anew from bounded Katz measures or an
   Eisenstein--Iwasawa module, so analyticity is built in; or
2. give noninvertible maps between the raw and analytic lattices whose
   cokernels are controlled `59`-power torsion, and retain their mapping
   cones as part of the comparison object.

The second option is an elementary modification, not a gauge.  Its torsion
cone may contribute to the same Fitting ideal and Bockstein filtration as
the proposed primitive line, so it cannot be discarded after comparing
determinants.

## 6. Minimal missing proposition for Target 3.1

It is enough, but necessary, to prove one of the following equivalent forms
of new input.

### Target 6.1 (direct analytic reconstruction)

Over the integral Tate/Iwasawa weight algebra, construct finite projective source and target
Eisenstein--Iwasawa lattices and a perfect Hasse--Bockstein comparison
complex `C_Katz` such that:

1. every entry is a bounded Katz moment, hence satisfies the full Kummer
   congruences, not only agreement at 59 samples;
2. its specializations recover the intended packet evaluations after a
   declared integral comparison;
3. its residual cokernel has a saturated primitive rank-one subquotient
   near the relevant Fitting divisor; and
4. base change preserves the divided comparison filtration and the first
   Fitting ideal.

### Target 6.2 (torsion-cone comparison)

Alternatively, construct a diagram from `C_Katz` to the raw specialization
complexes whose vertical maps are explicit elementary modifications.  Prove
uniform bounds and exact support for their torsion cones, and prove that the
primitive residual line is not created, killed, or rescaled by those cones.
Only after removing the cone contribution may the normalized determinant be
differentiated on the weight disc.

Either target must also produce a unit complementary minor over `Lambda`.
Then the residual determinant and its derivative are defined in one local
ring, and Hensel's lemma becomes legal.  The current finite Smith scans,
even together with the fixed-fibre framing, do not prove this proposition.

## 7. Verdict

The `Q=7,p=59` computation has a sound fixed-fibre divided-Bockstein
normalization and a real primitive residual block.  It has no analytic
weight-disc comparison complex in the current coordinates.  The exact
continuity counterexample rules out repairing this by any analytic
invertible left/right gauge.  The next calculation should therefore start
inside the Katz/Eisenstein--Iwasawa lattice or explicitly compute the
torsion cone of a noninvertible lattice modification.  Until then Target
3.1 remains open and no fixed-prime Hensel branch is established.
