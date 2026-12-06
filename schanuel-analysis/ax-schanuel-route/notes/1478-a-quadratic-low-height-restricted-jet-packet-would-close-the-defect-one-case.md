# A quadratic low-height restricted-jet packet would close the defect-one case

## 1. Purpose

Assume that a minimal counterexample to Schanuel has produced a smooth
algebraic locus

\[
 V\subset G=\mathbf G_a^n\times\mathbf G_m^n,
 \qquad d=\dim V=n-1,
\]

through the exponential point \(p=(z,e^z)\), with
\(T_V\cap\mathcal D=0\) for the commuting exponential distribution

\[
 \mathcal D=\left\langle
 \delta_i=\partial_{x_i}+y_i\partial_{y_i}:1\le i\le n
 \right\rangle .
\]

Notes 1469--1472 show that the restricted differential-power tower has
all-order formal lifts and, in one split two-variable model, contains
degree-\(D\) elements of contact

\[
 T_D=\left\lfloor{(D+2)^2\over4}\right\rfloor
 \qquad(1\le D\le8).
\]

This note records the exact uniform statement that would turn that finite
phenomenon into a contradiction.  It is a conditional closure theorem, not
a proof that its hypotheses hold.

## 2. The quadratic packet hypothesis

Fix a projective compactification of \(V\) and rational tangent derivations
\(\partial_1,\ldots,\partial_d\) which are independent at \(p\).  Suppose
there are constants

\[
 c_T,c_S,c_D,c_H,c_E>0
\]

and, for every sufficiently large integer \(D\), a finite family of scalar
sections \(\mathcal F_D\) on \(V\) with the following properties.

1. **Quadratic restricted contact.**  The sections are components of the
   first nonzero divided restricted jet of auxiliary polynomials
   \(F\in J_{T_D}\), where
   \[
      T_D\ge c_TD^2.
   \]

2. **Linear degree and quadratic height.**  In one fixed integral model,
   every \(f\in\mathcal F_D\) has
   \[
      \deg f\le D_M:=c_DD,
      \qquad h(f)\le H_D:=c_HD^2.
   \]
   The height includes the primitive coefficient vector, the normalized
   next-jet denominator, frame clearing, and compactification costs.  No
   factorial cost is omitted.

3. **Whole tangent packet smallness.**  With
   \(S_D=\lfloor c_SD\rfloor\le D_M\), one has
   \[
      \max_{f\in\mathcal F_D,\ |\beta|\le S_D}
      \log|\partial^\beta f(p)|
      \le -V_D,
      \qquad
      V_D\ge c_ED^2\log D.
   \]

4. **Massold non-common-zero condition.**  There is no common zero \(x\)
   of all sections in \(\mathcal F_D\) in the algebraic-distance
   neighbourhood required by Massold's Theorem 1.2, namely the
   neighbourhood at scale \(V_{D-1}/S_{D-1}\) around \(p\).

The fourth item is deliberately stated separately.  Nonvanishing of one
component at \(p\) does not imply it: a section of size \(e^{-V_D}\) may
have a zero much closer than the larger Massold scale \(e^{-V_D/S_D}\).
One needs a base-point-free packet or a quantitative resultant estimate.

## 3. Conditional closure theorem

**Theorem.**  The quadratic packet hypothesis is incompatible with a
defect-one locus \(\dim V=d=n-1\).

**Proof.**  Use Massold's Theorem 1.2 with target integer \(s=d\).  The
degree constraint is legal because \(S_D\le D_M\).  The decisive quotient
is

\[
 {S_D^dV_D\over D_M^d(D_M+H_D)}.
\]

The hypotheses give

\[
 {S_D^dV_D\over D_M^d(D_M+H_D)}
 \ge
 { (c_SD+O(1))^d\,c_ED^2\log D
  \over
   (c_DD)^d(c_DD+c_HD^2)}
 = {c_S^dc_E\over c_D^dc_H}\log D+O(1).
\]

It therefore tends to \(+\infty\).  After passing to a subsequence, the
minor monotonicity requirements on \(D_M/S_D\), \(H_D/S_D\), and
\(V_D/S_D\) are automatic (or can be enforced by monotone envelopes
without changing the displayed orders).  The height, smallness, and
non-common-zero assumptions are precisely the remaining hypotheses of
Massold's theorem.  Its conclusion is

\[
                 \operatorname {trdeg}_{\overline{\mathbf Q}}p
                 \ge d+1=n.
\]

But \(p\) is generic on \(V\), so the left side equals \(\dim V=d=n-1\),
a contradiction.  \(\square\)

The theorem uses the non-regular criterion.  Massold's regular criterion
requires \(D_M/S_D\to\infty\); taking \(S_D\asymp D_M\), as above, is
legal in Theorem 1.2 and preserves the full multiplicity factor.

## 4. The finite Smith data looked favorable, but the all-degree audit is negative

In Note 1472 the split model at \(D=8\) has \(T=25\), primitive coefficient
log-height \(34.71\), and normalized next-jet content

\[
 {25\over8016470462}.
\]

Thus the logarithmic denominator cost is about \(19.58\), whereas the raw
factorial cost would be \(\log(25!)\approx58.00\).  By itself this finite row
looked compatible with quadratic remaining cost.  Notes 1476 and 1479 now
show that this interpretation does not persist asymptotically.  The ordinary
balanced block and the explicit even terminal transfer have raw content
supported only at primes at most \(D\).  Every prime \(D<p\le T_D\) in the
Hasse factorial survives, and therefore

\[
 h(\xi_{T_D}(F_D))=\Theta(D^2\log D)
\]

for these canonical packets.  The lesson from the finite table remains that
one must measure the *remaining* primitive cost, but that measurement is now
a proved obstruction rather than positive evidence.

If the all-degree estimates were

\[
 T_D\asymp D^2,
 \qquad h(F_D)+h(\xi_{T_D}(F_D))=O(D^2),
\]

then normal Cauchy amplification at radius comparable with \(T_D/D\)
would give

\[
 W_D=T_D\log(T_D/D)+O(T_D)=\Theta(D^2\log D),
\]

while tangent differentiation through order \(S_D=O(D)\) costs only
\(O(D\log D)\) in a fixed rational frame.  This is exactly the strict
logarithmic margin used in Section 3.

## 5. The revised remaining theorems

The conditional closure separates the remaining work into three statements.

### 5.1 Universal logarithmic Hermite--Pade theorem — completed

For the split model, one now has for every \(D\)

\[
 \max\{T:J_T\cap\mathcal P_D\ne0\}
 =\left\lfloor{(D+2)^2\over4}\right\rfloor,
\]

together with an explicit description of the terminal kernel.  Notes 1477
and 1479 give the matching lower bounds in odd and even degree.  Note 1480
proves the all-degree Ferrers regularity upper wall, so equality follows.
It also gives terminal multiplicity one in even degree and at most two in
odd degree; Note 1482 constructs a second independent four-block transfer,
giving multiplicity two for every odd \(D\ge3\) (and the exceptional value
one at \(D=1\)).  Thus neither the contact order nor the terminal rational
dimension remains a gap.

### 5.2 Primitive height theorem

The former target was to prove, for a saturated integral terminal kernel,

\[
 h(F_D)+h(\text{first divided jet of }F_D)=O(D^2).
\]

An \(O(D^2\log D)\) estimate is only critical and does not imply the
quotient in Section 3 diverges.  This target is now known to fail for the
ordinary central block and for the explicit even terminal transfer: their
normalized jet height is exactly of order \(D^2\log D\).  Hence the live
replacement is one of the following genuinely stronger statements:

1. a subterminal kernel of rank growing with \(D\) has a middle Smith
   quotient whose normalized height is \(O(D^2)\); or
2. an arithmetic multilevel/theta lift introduces content at primes
   \(D<p\le T_D\) while retaining coefficient height \(O(D^2)\).

Note 1481 tests the first alternative on all 35 cutoffs
\(D=4,\ldots,8\), \(T=\tau_D-r\), \(0\le r\le\min(D,6)\).  Every raw
Smith invariant is \(D\)-smooth, every normalized \(p>D\) slope is
nonpositive, and every complete exterior slope is negative.  Note 1483
upgrades this finite evidence to an all-degree theorem: a central-out Newton
basis is monic and degree-nonincreasing over \(\mathbf Z[1/D!]\), so every
total-degree cutoff of the dual Ferrers module is a free direct summand.
Consequently its rank is unchanged modulo every prime \(p>D\).  Thus no
terminal or subterminal cutoff of this restricted logarithmic toy can supply
the required positive large-prime Smith slope.

Note 1484 supplies the first genuinely positive large-prime experiment for
the second alternative.  The Cartier--Frobenius difference

\[
 \Theta_p=C_{p,p}\Phi_p^*-I
\]

has nonzero Smith invariants of exact valuation \(3\) in all tested windows
\(D=2,3,4\), \(p=5,7,11\).  This is new \(p>D\) content, not a change of
basis in the old Ferrers matrix.  The one-channel construction nevertheless
fails the packet ledger: retaining the identity channel gives a unimodular
graph coupling, while discarding it lowers contact from \(T\) to
\(\lceil T/p\rceil=O(D)\).

Note 1486 tests the balanced multi-residue continuation and proves its
structural obstruction.  With \(k\) residue outputs the retained filtered
density is at most \(k/p\) in one variable and \(k/p^2\) in two; keeping
quadratic contact therefore requires essentially all channels, whose full
packet has only slope one and whose Fourier determinant pays the missing
cyclotomic cost.  Cross-prime zero-channel composition also cannot close the
gap: polynomial degree permits at most \(D\) strict descents, whereas the
uniformly certified \(p^3\) content requires \(\Omega(D^2/\log D)\) such
steps already for \(D<p<2D\).  The live arithmetic target must therefore be
a genuinely global simultaneous-prime (for example modular or regulator)
object, rather than bounded-channel Cartier compression.

Notes 1488, 1490, 1493, and 1497 audit three global replacements.  The
big-Witt ghost determinant contains exactly \(N!\), but its archimedean
determinant expansion or normalized row denominators return the same
\(\log N!\).  Mazur--Eisenstein regulators remain diagonal on the divisor
spectrum, so their fixed-level gain is only linear while the Vandermonde
height is quadratic.  Ordered depth-two Eisenstein tensors have raw Smith
factors \((1,M,M,M^2)\), but source saturation removes them; the full \(M\)
survives only in the reversal-antisymmetric commutator.  The exact lattice
intersection
\[
 \mathbf ZQ\cap M\operatorname {Sym}^2L
 ={M\over\gcd(M,2)}\mathbf ZQ
\]
then proves that exterior, diagonal, Poisson/intersection, and perfect
trace-dual operations can transfer it to the symmetric logarithm-product
target only by paying the same factor as denominator or primitive height.

Note 1495 closes the elementary simultaneous-prime differential candidate
\(Q_p(D)=D^p-D\).  Homogenization at contact \(T\) erases its lower term;
retaining the first true difference costs a jet window of span \(p-1\),
whose band matrix is totally unimodular.  On a Jordan amplitude block,
\(Q_p(D)\equiv-N\pmod p\).  More strongly, for the actual contact lattice
\(K_T\), \(T\ge s+1\), its possible semisimple kernel is killed by the first
\(s+1\) Vandermonde contact rows, so every restricted Smith invariant is a
\(p\)-unit.  A viable global lift must therefore be born in the symmetric
target and couple nonseparably to the contact lattice; it cannot be a scalar
Witt/regulator coordinate change or a polynomial in the leaf derivative.

### 5.3 Geometric transport and base locus

Transport the split construction through the formal saturation of an
arbitrary minimal defect locus without changing linear degree or quadratic
height, and construct enough first-jet components to satisfy Massold's
non-common-zero condition.  Formal Frobenius coordinates alone do not
control their arithmetic transition matrices or their common zero scheme.

Note 1485 proves that the most direct transport is impossible: the common
rational constant field of
(delta_i=partial_{x_i}+y_ipartial_{y_i}) on the ambient function field
is exactly the ground field.  Hence there is no rational Frobenius flow box
on any open set.  Naively truncating the formal invariants through
(T_D\asymp D^2) and substituting into a degree-(D) packet gives only the
a priori degree bound (O(D^3)).  What remains is a compressed finite-order
arithmetic transport theorem, not an ordinary coordinate change.

Notes 1489 and 1491 close the natural curvature-flattening continuation.
Minimality, rotundity, freeness, finite stabilizer, and clean isolated
intersection do not force the excess-normal second fundamental form to
vanish.  Exact finite-order flattening of a curved model has optimal common
denominator \(g^{s+T-1}\), hence transported degree \(\Theta(D^2)\) when
\(s\asymp D\) and \(T\asymp D^2\); even ideal primitive height cannot repair
the resulting Massold quotient.

Note 1494 shows that the 2026 Binyamini--Salant sharp zero estimate does not
yet remove the base-locus hypothesis.  It is conditional on an arithmetic
D-property for one fixed trajectory, allows the selected parameter to lie
inside an exceptional disc, and does not exclude common zeros in the full
\(d\)-dimensional Massold neighbourhood.  At the required radius its best
available ideal scale is still cubic.  Thus the remaining geometric target
is a direct degree-filtered construction on the actual minimal locus,
together with a quantitative resultant/base-point-free theorem at the
selected point; neither formal flattening nor a one-trajectory zero estimate
supplies it.

These are now the exact gaps.  The conditional theorem in Section 3 remains
valid, but its low-height hypothesis is not supplied by the canonical
terminal Hermite--Pade vector.  A successful completion must first construct
the replacement packet in Section 5.2 and only then transport it through the
general minimal-defect locus.

## 6. Arithmetic checker

`tools/check-quadratic-packet-massold-margin.py` verifies symbolically that,
under the exponents in Section 2, the Massold quotient has logarithmic
growth, while replacing the quadratic height by the standard factorial
height \(\Theta(D^2\log D)\) leaves only a bounded quotient.
