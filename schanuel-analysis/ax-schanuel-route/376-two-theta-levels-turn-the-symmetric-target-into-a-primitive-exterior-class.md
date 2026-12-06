# Two theta levels turn the symmetric target into a primitive exterior class

## The multiplicity problem in one level

Note 375 places the target in

\[
\operatorname{Sym}^2\langle A,B\rangle,
\qquad
q=2A^2-AB=\log2\log3.
\]

An alternating determinant on one copy of the logarithm space kills the
repeated direction \(A^2\). This is exactly the obstacle that the
multilevel theta construction in the GRH argument is designed to avoid:
different stages carry distinct labels even when their underlying
direction is the same.

## Integral two-level polarization

Let

\[
V=\mathbb Z a\oplus\mathbb Z b,\qquad
U=\mathbb Z e_0\oplus\mathbb Z e_1,
\]

and write \(a_i=a\otimes e_i\), \(b_i=b\otimes e_i\). The symmetric
bilinear rule

\[
\Phi(vw)=v_0\wedge w_1+w_0\wedge v_1
\]

induces an integral map

\[
\Phi:\operatorname{Sym}^2V\longrightarrow
\bigwedge\nolimits^2(V\otimes U).
\]

On the polynomial basis \(a^2,ab,b^2\),

\[
\begin{aligned}
\Phi(a^2)&=2a_0\wedge a_1,\\
\Phi(ab)&=a_0\wedge b_1+b_0\wedge a_1,\\
\Phi(b^2)&=2b_0\wedge b_1.
\end{aligned}
\]

Its determinantal divisors are

\[
\Delta_1=1,\qquad \Delta_2=2,\qquad \Delta_3=4,
\]

so its Smith factors are

\[
(1,2,2).
\]

Thus the universal integral map has a small 2-primary defect, as expected
from polarization, but is injective.

## The target avoids the 2-primary defect

For the target vector \(q=2a^2-ab\),

\[
\boxed{
\Phi(q)=
4a_0\wedge a_1-a_0\wedge b_1-b_0\wedge a_1.
}
\]

The coefficients have gcd one. Therefore \(\Phi(q)\) is a primitive
exterior class even though the full polarization map has Smith factors
\((1,2,2)\).

This is stronger than merely saying that stage labels distinguish two
copies. It proves that the exact logarithm-product coordinate can be placed
in an integral alternating determinant without introducing any finite
cofactor or denominator for this vector.

The Smith calculation and primitivity are checked in
check-two-level-symmetric-exterior.py.

**THEOREM.** Two labelled levels convert the exact symmetric
logarithm-product vector into a nonzero primitive exterior class. The
repeated \(A\)-direction no longer vanishes under alternation because its
two occurrences belong to distinct levels.

## What this imports from the GRH mechanism

The GRH multilevel theta chain does not claim that one analytic zero gains
ordinary multiplicity at every stage. It uses distinct integral carriers,
proves local divisibility on each stage, preserves nonvanishing by
injectivity/Gram determinants, and returns all levels to one common period
lattice through an exact seesaw/intertwining identity.

The calculation above supplies the previously missing algebraic
nonvanishing interface for our target:

\[
\text{symmetric Kummer word}
\longrightarrow
\text{two-level exterior seed}.
\]

It also explains why the direct \(K_2\) route failed. \(K_2\) alternates
the two logarithm letters inside one level, while \(\Phi\) alternates the
level labels and retains symmetry in the logarithm letters.

## Remaining arithmetic interface

Stage labels alone are not theta lifts. A usable chain must still provide:

1. distinct integral carriers \(M_k\) containing the two-level exterior
   seed;
2. actual integral maps \(K_k:M_k\to M_{k+1}\) preserving its Kummer
   endpoint labels;
3. independent finite-place gains after saturation, ideally the
   Eisenstein cofactors \(N_k\) of Note 374;
4. an exact prefix intertwiner charging each exchange price once;
5. a common high-rank period lattice whose archimedean Gram determinant
   contains the same \(\Phi(q)\);
6. exact cancellation of the Bernoulli factorial main term.

**LIVE TARGET.** Realize \(\Phi\) as the bottom two stages of an
Eisenstein/theta tower and prove that the odd Bernoulli quotient at each
weight acts on a distinct successive quotient. This is now a typed
multilevel problem rather than the impossible one-level \(K_2\) projection.
