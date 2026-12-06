# Note 1595. High-rank Artin--Hasse cancellation either loses the anchor or only hides a lattice slope

## 1. Verdict

Note 1591 isolates the first Artin--Hasse comparison term

\[
                 \ell_p(U)=U+{U^p\over p}+O(U^{p^2}).         \tag{1.1}
\]

Could several copies cancel \(U^p/p\), leaving only the summable next cost
\(2\log p/p^2\)?  At the level of one formal coefficient the answer can be
yes.  At the level required for algebraization, every standard construction
falls into one of three classes.

1. A full-rank integral coordinate change cannot cancel the Frobenius
   vector \(U^{[p]}/p\).  At least one anchored coordinate retains it.
2. A scalar value combination can cancel its p-th moment, but for rational
   integral Ferrers nodes and weights its linear moment then becomes
   divisible by \(p\).  Restoring a primitive standard-exponential tangent
   divides by \(p\) and returns a nonsummable cost.
3. A determinant may cancel the sum of slopes while opposite elementary
   divisors remain.  Bost size is a lattice/operator condition, not merely
   a determinant condition.

Hermite derivatives do remove \(1/p\), but only because differentiation
forgets the coordinate primitive.  Integrating back returns \(U^p/p\).
The multilevel theta identity behaves identically:

\[
                    {E_p(U)^p\over E_p(U^p)}=e^{pU}.           \tag{1.2}
\]

It is integral and anchored at one, but its additive tangent is \(p\), not
a unit.  Thus the standard high-rank, exterior-power, Ferrers--Hermite, and
theta operations do not improve the adelic exponent while retaining a
primitive copy of the ordinary exponential germ.

## 2. Full-rank cancellation is impossible

Apply \(\ell_p\) componentwise to \(U=(U_1,\ldots,U_r)\).  Its comparison
map is

\[
             X=U+{U^{[p]}\over p}+O(U^{[p^2]}),
 \qquad U^{[p]}=(U_1^p,\ldots,U_r^p).                         \tag{2.1}
\]

Let \(B\in\operatorname {GL}_r(\mathbb Z_p)\), and allow any further
integral nonlinear coordinate correction.  The degree-p denominator of
\(BX\) is

\[
                           {B U^{[p]}\over p}.                 \tag{2.2}
\]

The monomials \(U_j^p\) are distinct.  For (2.2) to be integral, every
entry of every column of \(B\) would have to be divisible by \(p\),
contradicting \(B\bmod p\in\operatorname {GL}_r(\mathbb F_p)\).  An
integral degree-p correction cannot cancel a coefficient of valuation
\(-1\).

Hence no full-rank integral frame, exterior-power basis, or invertible
Ferrers transport removes the first transition from all coordinates.  It
can only move the bad elementary divisor to another coordinate.

More generally, suppose an anchored exponential line is a primitive direct
summand, with integral inclusion and retraction of bounded norm.  Restricting
the comparison to that summand recovers (1.1), so the ambient operator norm
is at least the norm on the anchored line.  A higher-rank cancellation can
beat Note 1591 only by making this inclusion or retraction nonintegral, or
by mixing the line in a p-dependent way.  Either choice is precisely a new
descent cost or a loss of the fixed anchor.

## 3. The Frobenius moment obstruction for value interpolation

Take rational integral nodes \(\lambda_j\) and weights \(w_j\), and form

\[
 F_p(T)=\sum_jw_j\ell_p(\lambda_jT).
\]

Its linear and first transition moments are

\[
 L_1=\sum_jw_j\lambda_j,
 \qquad [T^p]F_p={1\over p}L_p,
 \qquad L_p=\sum_jw_j\lambda_j^p.                            \tag{3.1}
\]

Fermat gives

\[
                         L_p\equiv L_1\pmod p.                \tag{3.2}
\]

Therefore exact cancellation \(L_p=0\) forces \(p\mid L_1\).  The combined
leaf still has constant term one after exponentiation, but its additive
tangent is not primitive.  Normalizing it to the standard tangent costs at
least one factor of \(p^{-1}\).

The smallest explicit example uses nodes \(1,2\) and weights
\((2^p,-1)\):

\[
 2^p\ell_p(T)-\ell_p(2T)
 =(2^p-2)T+0\,T^p+O(T^{p^2}),                                \tag{3.3}
\]

but \(p\mid2^p-2\).  Before tangent normalization the next Artin--Hasse
level would indeed have a summable \(p^{-2}\) scale.  The missing unit
tangent already costs \(p\), so this formal gain is unusable.

Zero-sum weights at identical nodes are still worse: they cancel the entire
germ, including the anchor direction, and produce a zero row or zero
determinant.  Allowing p-dependent rational weights can normalize (3.3),
but their denominators contain the same p-factor and the local comparison
norm records it.

Equation (3.2) applies directly to value-only Ferrers interpolation with
integer nodes.  Over a fixed number field it becomes a Frobenius-twisted
statement; a construction that uses non-Frobenius-fixed weights must also
descend that twist.  Without such a descent it is a place-dependent row,
not one global anchored section.

There is also a characteristic-zero obstruction to **exact** all-prime
cancellation.  Fix algebraic nodes and weights and put
\(S_k=\sum_jw_j\lambda_j^k\).  Terms with \(\lambda_j=0\) contribute
nothing for \(k\ge1\) and may first be deleted; equal nonzero nodes may be
combined.  The resulting sequence has a recurrence with nonzero constant
term and therefore extends to all \(k\in\mathbb Z\).

By Skolem--Mahler--Lech, its zero set is, up to a finite set, a finite union
of arithmetic progressions.  Because the recurrence is invertible, a
subsequence on one residue class that is eventually zero is zero on the
whole two-sided residue class: its roots are the nonzero numbers
\(\lambda_j^m\), so its recurrence also has nonzero constant term.  If
\(S_p=0\) as an algebraic number for almost every rational prime, let
\(M\) be a common multiple of the progression moduli.  Dirichlet gives
infinitely many primes \(p\equiv1\pmod M\).  A zero progression containing
such a prime has residue \(1\) modulo its own modulus, and its two-sided
class contains \(k=1\).  Therefore

\[
          S_p=0\text{ for almost all }p\quad\Longrightarrow\quad S_1=0.
                                                                    \tag{3.4}
\]

Thus no fixed algebraic value packet can **exactly annihilate** the
characteristic-zero p-th moment for almost all prime exponents while
preserving a nonzero tangent.  The packet (3.3) escapes only by changing its
weight \(2^p\) with \(p\); its archimedean height is already \(p\log2\),
and it is not one fixed number-field row.

This must not be confused with the weaker local requirement
\(v_{\mathfrak p}(S_p)\ge1\).  For rational integer nodes and weights,
(3.2) shows that local integrality at almost every \(p\) forces the fixed
integer \(S_1\) to be divisible by almost every prime, hence \(S_1=0\).
The same argument works for Frobenius-fixed coefficients in the residue
field.  For general algebraic weights in varying residue fields,
\[
                     \sum_j\bar w_j\bar\lambda_j^p
\]
is Frobenius-twisted and is not generally the Frobenius of
\(\sum_j\bar w_j\bar\lambda_j\).  A no-go in that generality requires
additional Frobenius-equivariance, a full Galois packet, or a norm/trace
compatibility.  Without it, the present argument does not exclude a
number-field packet; such a packet would have to exploit precisely this
twist and still solve the anchor/descent problem.

## 4. Hermite derivatives cancel only after forgetting the primitive

A confluent Hermite functional can evade (3.2).  For example,

\[
                   \left.{d\over dU}U\right|_{0}=1,
 \qquad
                   \left.{d\over dU}U^p\right|_{0}=0.         \tag{4.1}
\]

Indeed

\[
 {d\over dU}\ell_p(U)
 =1+U^{p-1}+U^{p^2-1}+\cdots\in\mathbb Z_p[[U]].              \tag{4.2}
\]

This is the integral zero-curvature connection form from Note 1591.  But
the algebraization problem concerns a formal coordinate/leaf, not only its
differential.  The primitive of \(U^{p-1}\) is \(U^p/p\).  Thus Hermite
confluence, jet differentiation, and Cartier can make the differential
lattice integral while leaving the coordinate lattice nonintegral.

Any Ferrers--Hermite determinant using this escape must prove an integral
primitive compatible with the anchored value.  The one-variable primitive
already disproves such a claim for the standard row.  Adding more derivative
rows may create a nonzero jet determinant, but it does not provide the
missing formal-germ comparison.

## 5. Determinant cancellation does not control the lattice

The elementary matrix

\[
 C_p=\begin{pmatrix}1&p^{-1}\\0&1\end{pmatrix}                \tag{5.1}
\]

has determinant one.  Nevertheless its relative Smith slopes are
\((-1,+1)\): multiplying by \(p\) gives

\[
 pC_p=\begin{pmatrix}p&1\\0&p\end{pmatrix},
\]

whose Smith valuations are \((0,2)\).  Thus one nonintegral direction is
hidden by an opposite positive direction.  Both \(C_p\) and its inverse
have operator norm \(p\).

This is the minimal counterexample to a determinant-only escape.  Trace-zero
or zero-sum constructions can make the first determinant coefficient
vanish, and top exterior powers can be integral, while lower exterior powers
or the original lattice retain the bad slope.  Bost's local size requires
an integral formal chart, equivalently control of every relevant elementary
divisor, not only covolume zero.

A determinant argument could still be useful if the proof target were
canonically only a determinant line, the anchored exponential incidence
descended faithfully and nontrivially to that line, and no control of the
remaining elementary divisors were needed.  The Smith example does not
exclude such a different theorem.  For Bost algebraization of the full
formal germ, however, the standard exponential is a primitive coordinate
direction, and projecting to it recovers the negative slope.

The formal determinant calculation makes the alternatives exact.  If the
first matrix transition is \(\exp(AU^p/p)\), then

\[
       \det\exp(AU^p/p)=\exp(\operatorname {tr}(A)U^p/p).     \tag{5.2}
\]

For \(\operatorname {tr}(A)=0\), the determinant does not retain a smaller
transition: it loses this matrix information identically.  For a general
\(\det(I+AU^p/p)\), suppose the first nonzero elementary symmetric
coefficient is the \(k\)-th.  Its first term is

\[
                           c_k{U^{kp}\over p^k}.               \tag{5.3}
\]

Even for a unit \(c_k\), the radius charge per degree remains

\[
                           {k\over kp}={1\over p}.             \tag{5.4}
\]

Finite-order determinant cancellation only postpones the transition; it
does not make the prime sum convergent.  Complete trace cancellation makes
the determinant blind and leaves the matrix elementary divisors to be
controlled separately.

## 6. Multilevel theta identity and the exact normalization loss

The Dieudonne--Dwork identity is

\[
                  E_p(U)^p/E_p(U^p)=e^{pU}.                    \tag{6.1}
\]

It cancels every higher p-typical logarithmic term, not merely the first:

\[
                     p\ell_p(U)-\ell_p(U^p)=pU.               \tag{6.2}
\]

This is the ideal multilevel theta cancellation.  It preserves constant
term one and gives an exact ordinary exponential, but of the additive
coordinate \(pU\).  Modulo \(p\) its tangent is zero.  Returning to the
standard coordinate \(U\) requires taking a p-th root on the multiplicative
side or dividing the additive coordinate by \(p\); neither is an integral
isomorphism at \(p\).

Iterating more theta levels replaces \(p\) by a higher p-power and worsens
the tangent defect.  Thus multilevel lifting transfers the denominator from
a high jet to the first tangent determinant; it does not create adelic
surplus.

## 7. Exact no-go and viable higher-rank target

**No-go in the stated scope.**  For standard componentwise Artin--Hasse
comparisons, integral full-rank changes of frame cannot remove
\(U^{[p]}/p\).  Value-only integer or Frobenius-fixed interpolation can
cancel a selected p-th moment integrally only at the price of a p-divisible
tangent; fixed algebraic packets cannot annihilate it exactly at almost all
prime exponents without killing the tangent.  General Frobenius-twisted
number-field weights are not ruled out by this moment argument alone.
Hermite differentiation loses the coordinate primitive.  Determinant
cancellation can hide opposite Smith slopes, and
the exact theta cancellation produces \(e^{pU}\), not a primitive copy of
\(e^U\).  None changes the divergent adelic bill while retaining a fixed,
integrally split standard exponential anchor.

A genuinely viable high-rank candidate would have to be a nonsplit
arithmetic extension \(\mathcal E\) for which:

1. the anchored exponential line is recovered as an integral subquotient,
   not merely after inverting \(p\);
2. every negative elementary divisor of the comparison, not just their
   sum, has summable total norm;
3. the extension class couples different Artin--Hasse levels so that its
   primitive exists integrally; and
4. the same extension descends from one fixed number-field object and has
   a nonzero anchored determinant.

This is strictly stronger than zero trace, determinant one, or a nonzero
Ferrers--Hermite minor.  The checker
tools/check-high-rank-artin-hasse-cancellation.py verifies the moment
obstruction and its minimal example, the hidden Smith slopes, the
derivative/integration return, the full-rank column obstruction, and the
multilevel identity through exact finite truncations.
