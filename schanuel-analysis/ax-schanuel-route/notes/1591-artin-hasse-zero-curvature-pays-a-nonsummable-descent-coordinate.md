# Note 1591. Artin--Hasse zero curvature pays a nonsummable descent coordinate

## 1. Result

Note 1588 proves that the ordinary exponential connection

\[
                         \nabla=d-dx                              \tag{1.1}
\]

has nonzero p-curvature at every prime.  Artin--Hasse and Dwork theory seem
to offer a way around this: at each fixed \(p\) they provide integral
splitting functions and hence formally trivial, zero-curvature models.

The local statement is true, but its descent back to the ordinary
exponential graph has an exact price.

* The Artin--Hasse unit \(E_p(U)\) trivializes an integral formal
  connection.  The comparison with (1.1) is
  \(x=\ell_p(U)\), whose first nonintegral coefficient is \(1/p\) in
  degree \(p\).  Its optimal scalar radius cost is \(\log p/p\).
* The elementary Dwork splitting function becomes, after tangent
  normalization, \(\exp(t+t^p/p)\).  It has the same first discrepancy.
  In its integral coordinate it instead requires
  \(\pi_p^{p-1}=-p\), a totally ramified, prime-dependent period.
* Both functions have constant term one, so they preserve the local
  \(c=1\) anchor exactly.  What fails is not the local anchor but a
  summable, single-number-field comparison back to ordinary \(\exp\).

Thus the standard splittings do define local zero-curvature replacements,
but they do not furnish the adelic object required by Bost algebraization.
Their comparison losses satisfy

\[
                         \sum_p {\log p\over p}=\infty.         \tag{1.2}
\]

This strengthens Note 1475 by separating the zero-curvature model from its
descent morphism and proving that no fixed number field contains the Dwork
periods at infinitely many primes.

## 2. Exact Artin--Hasse jet comparison

Put

\[
 \ell_p(U)=\sum_{r\ge0}{U^{p^r}\over p^r},
 \qquad E_p(U)=\exp(\ell_p(U))\in1+U\mathbb Z_p[[U]].           \tag{2.1}
\]

Since \(\ell_p(U)=U+O(U^p)\),

\[
 [U^n]E_p(U)={1\over n!}\quad(0\le n<p),
 \qquad
 [U^p]\bigl(E_p(U)-e^U\bigr)={1\over p}.                     \tag{2.2}
\]

The coefficient \([U^p]E_p=1/p!+1/p\) is nevertheless p-integral by
Wilson cancellation.  Thus the first \(p-1\) jets agree with the ordinary
exponential, and the first changed jet is exactly the one at which the
ordinary connection's p-curvature appears.

Logarithmic differentiation gives

\[
 d\log E_p(U)=g_p(U)dU,
 \qquad g_p(U)=\sum_{r\ge0}U^{p^r-1}\in\mathbb Z_p[[U]].       \tag{2.3}
\]

Therefore

\[
                         \nabla_p^{\rm AH}=d-g_p(U)dU          \tag{2.4}
\]

is integrally gauge-equivalent to the trivial connection by the unit
\(E_p(U)\).  Its reduction has zero p-curvature.  There is no contradiction
with Note 1588: the comparison map to the ordinary graph is

\[
             x=\ell_p(U),\qquad y=E_p(U)=e^x,                 \tag{2.5}
\]

and \(\ell_p\notin\mathbb Z_p[[U]]\).  The connection form differentiates
away its denominators, but the map of formal arithmetic schemes does not.

The inverse comparison begins

\[
                         U=x-{x^p\over p}+O(x^{p+1}).          \tag{2.6}
\]

Hence neither direction is integral with unit tangent.

## 3. The exact local-size bill

Rescale \(U=\lambda V\).  Integrality of
\(\ell_p(\lambda V)\) requires

\[
                   p^r v_p(\lambda)\ge r\quad(r\ge1).
\]

Since \(\max_{r\ge1}r/p^r=1/p\), the optimal scalar charge is

\[
                   v_p(\lambda)\ge {1\over p},
 \qquad \log R_p^{-1}\ge {\log p\over p}.                     \tag{3.1}
\]

This is not summable over the primes.  Consequently the local integral
zero-curvature gauges do not prove the Bombieri/Bost product-of-sizes
condition.  They are compatible with the same global exponential germ only
as place-dependent charts whose transition radii have divergent total
cost.

This distinction is important.  Bost's formal-germ criterion permits
different local parameters at different places, so prime dependence alone
is not a logical defect.  The defect is the divergence (1.2).  Conversely,
demanding one literal global coordinate is even stronger and impossible:
for \(p<q\), \(\ell_p\) has coefficient \(1/p\) in degree \(p\), whereas
\(\ell_q\) has coefficient zero there.

## 4. Dwork has the same normalized jet and an extra period

Choose

\[
                         \pi_p^{p-1}=-p
\]

and let

\[
                    \theta_p(Z)=\exp\bigl(\pi_p(Z-Z^p)\bigr). \tag{4.1}
\]

With the tangent-normalized coordinate \(t=\pi_pZ\),

\[
 \theta_p(t/\pi_p)
 =\exp\left(t-\pi_p^{1-p}t^p\right)
 =\exp\left(t+{t^p\over p}\right).                           \tag{4.2}
\]

Thus it agrees with \(e^t\) through degree \(p-1\), and

\[
 [t^p]\bigl(\theta_p(t/\pi_p)-e^t\bigr)={1\over p}.          \tag{4.3}
\]

In the \(Z\)-coordinate the splitting has good p-adic convergence, but its
tangent is \(\pi_p\), with valuation \(1/(p-1)\).  The extension
\(\mathbb Q_p(\pi_p)/\mathbb Q_p\) is totally ramified of degree
\(p-1\).  If \(K\) is one fixed number field of degree \(d\), then every
completion of \(K\) has ramification index at most \(d\).  For
\(p>d+1\), it cannot contain an element whose minimal local extension is
this degree-\(p-1\) Eisenstein extension.  In addition, a fixed number
field is ramified at only finitely many rational primes.  Hence the
\(\pi_p\) cannot be localizations of one fixed global period for infinitely
many \(p\).

At one fixed prime, adjoining \(\pi_p\) is legitimate.  But its finite
valuation is exactly cancelled by the archimedean sizes of its conjugates
under the product formula.  It is a neutral Tate/period factor, not an
adelic surplus.  Removing it returns the normalized comparison (4.2) and
the same \(1/p\) transition.

## 5. The anchor is preserved locally but not arithmetized globally

Both

\[
                         E_p(0)=\theta_p(0)=1                 \tag{5.1}
\]

hold exactly.  Therefore the local splittings preserve the identity leaf
\(c=1\); this route does not fail by replacing it with a translate.
Moreover (2.5) and (4.2) are exact identities with the ordinary exponential
over their p-adic coefficient fields.

What is missing is a single arithmetic comparison datum.  The collection
of zero-curvature lattices depends on \(p\), while the comparisons to the
ordinary exponential have either the nonsummable Artin--Hasse radius charge
or the Dwork period charge followed by the same normalized \(1/p\) term.
At the original transcendental minimal point there is the additional issue
from Notes 1581--1583: a local constant-term normalization does not turn the
generic complex anchor into a number-field point.

## 6. No-go theorem and conditional descent bridge

**Prime-dependent splitting no-go.**  The standard Artin--Hasse and Dwork
splittings cannot by themselves supply a Bost-adelic zero-curvature model
of the ordinary exponential germ.  Artin--Hasse has zero curvature only
before the nonintegral comparison \(x=\ell_p(U)\); the comparison has
minimal scalar cost \(\log p/p\), whose prime sum diverges.  Dwork either
uses mutually incompatible totally ramified periods \(\pi_p\), or after
period normalization has the same degree-\(p\) coefficient \(1/p\).

This is a no-go for the standard rank-one splittings, not for every
crystalline or syntomic construction.  A sufficient new descent theorem
would consist of:

1. one formal germ over a fixed number field, with its distinguished
   section corresponding to \(c=1\);
2. at almost every finite place, a zero-p-curvature lattice and a comparison
   with the ordinary exponential germ;
3. period-normalized comparison determinants \(C_p\) satisfying
   \(\sum_p\log^+\|C_p^{-1}\|_p<\infty\);
4. compatibility with the complex exponential uniformization and descent
   back to the same anchored incidence, rather than only to its Frobenius
   pullback.

Together with the Liouville hypothesis, these conditions would provide the
adelic-size input for Bost's general formal-germ algebraization theorem.
The explicit Artin--Hasse comparisons fail condition 3 by (3.1), and the
raw Dwork comparisons fail conditions 1 and 3.  Any successful replacement
must therefore create a genuine higher-rank or extension cancellation of
the \(1/p\) transition; changing the rank-one splitting function is not
enough.

The checker tools/check-artin-hasse-dwork-descent.py verifies the exact
Artin--Hasse and tangent-normalized Dwork jets, the integral gauge equation,
the inverse coefficient \(-1/p\), the optimal scalar charge, the growth of
its prime partial sums, and the unbounded Dwork ramification degrees.
