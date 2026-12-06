# Note 2089. The genus-three hyperelliptic Ceresa block removes the generic-point loophole

## 1. The fixed-point problem in Note 2088

The genus-two path-torsor quotient of Note 2088 is nonsplit at a general
point, but the selected minimal exponential point is fixed. A proper
real-analytic splitting locus may contain that point. Generic
nonsplitting therefore does not finish MPTBR.

There is a stronger auxiliary Hodge block where the relevant derivative is
known to be nonzero at every point.

## 2. The hyperelliptic divisor in genus three

Let

\[
 \mathcal H_3\subset\mathcal M_3
\]

be the hyperelliptic locus. Since

\[
 \dim\mathcal M_3=3\cdot3-3=6,\qquad
 \dim\mathcal H_3=2\cdot3-1=5,
\]

\(\mathcal H_3\) is a divisor.

Let \(\nu_{\rm Cer}\) be the Ceresa normal function. On a hyperelliptic
curve the Ceresa cycle is algebraically trivial, so

\[
 \nu_{\rm Cer}|_{\mathcal H_3}=0.                     \tag{2.1}
\]

Its tangential derivative along \(\mathcal H_3\) is consequently zero.

Hain proves that the rank of \(\nu_{\rm Cer}\) is exactly \(1\) at every
point of \(\mathcal H_3\). Since the locus has codimension one, this means
that the normal derivative

\[
 \partial_\perp\nu_{\rm Cer}:
 N_{\mathcal H_3/\mathcal M_3}
 \longrightarrow
 \mathcal J_{\rm Cer}^{\rm lin}                       \tag{2.2}
\]

is nonzero at every point. Here the target denotes the linearized
intermediate-Jacobian direction relevant to the canonical derivative.

The proof identifies the Green--Griffiths invariant with a nonzero multiple
of the Teichmüller modular form \(\chi_{4,0,-1}\); its restriction is
controlled by the Siegel modular form \(\chi_{4,0,8}\), which has no zeros
on the hyperelliptic locus.

Thus (2.2) is a pointwise statement, not merely a generic one.

## 3. What this solves for the Schanuel route

Choose any algebraic point \(h\in\mathcal H_3(\overline{\mathbf Q})\).
The Ceresa block gives a canonical nonzero normal derivative

\[
 \delta_h:=\partial_\perp\nu_{\rm Cer}(h)\neq0.        \tag{3.1}
\]

There is no exceptional splitting subset to avoid. Therefore, if a marked
boundary construction supplies an injective realization

\[
 \rho_h:
 \langle\delta_h\rangle
 \hookrightarrow E/L
\]

with

\[
 \rho_h(\delta_h)=[\theta_E],                         \tag{3.2}
\]

then automatically

\[
 [\theta_E]\neq0.
\]

Together with Note 2085 this yields

\[
 \eta\wedge\eta'
 =c\,\eta\wedge\theta_E\neq0
\]

and hence the Frobenius contradiction.

The Ceresa block therefore removes the marked-point loophole from the QRB
strategy.

## 4. Why an independent product does not suffice

It is easy to form the product of the minimal exponential locus with a
fixed hyperelliptic Ceresa block. That does not prove anything. The added
normal direction would be independent by construction, while the ambient
dimension and expected defect would also increase. Such a split product is
the Hodge analogue of the failed suspensions in Notes 2069 and 2085.

The required map \(\rho_h\) in (3.2) must arise from the same marked
boundary incidence that pulls back the target excess generator. In
particular it must satisfy:

1. **non-split coupling:** it cannot factor through an independent product
   summand;
2. **old-line compatibility:** the old Tate/Hodge subline maps exactly to
   \(L\);
3. **new-line compatibility:** the transverse Ceresa derivative maps to
   the primitive residual \(d\log z-dt\) modulo \(L\);
4. **defect neutrality:** the construction does not add an uncharged
   ambient normal direction.

Call these four conditions the **coupled Ceresa realization** (CCR).

## 5. The remaining theorem is now pointwise and algebraic

The previous MPTBR target included both a generic-point problem and a
coupling problem. The Ceresa block eliminates the first. The remaining
statement is:

> **CCR theorem (open).** Every minimal defect-one exponential incidence
> admits an algebraic marked degeneration into the genus-three
> hyperelliptic Ceresa boundary for which the induced map on residual
> extension lines satisfies Conditions 1--4 above.

This is stronger and more precise than asking for positive curvature or
nonzero normal-function rank. Its decisive local assertion is the
nonzero map of one-dimensional fibers

\[
 \langle\delta_h\rangle
 \longrightarrow E/L.                                \tag{5.1}
\]

All quantities on the source of (5.1) are now nonzero at every
hyperelliptic point. Any failure of CCR is therefore entirely in the
period-to-exponential coupling, not in Hodge nonvanishing.

## 6. Consequence for the next construction

The most economical candidate is a one-node genus-four degeneration whose
normalization is a genus-three hyperelliptic curve with two marked points.
Hain's boundary analysis already decomposes the Ceresa nilpotent orbit into
a residual normal function and a one-dimensional normal-rank contribution.

The next task is to compare that one-dimensional normal quotient with the
rank-one logarithm parameter of Note 2084. Concretely, one needs a local
period coordinate \(T\) for the smoothing direction such that the induced
residual form satisfies

\[
 dT\longmapsto d\log z-dt\pmod L,                     \tag{6.1}
\]

while the invariant part of the nilpotent orbit maps to the old excess
line. Equation (6.1), together with defect neutrality, is the remaining
local calculation.

## Source

* R. Hain, *The Rank of the Normal Functions of the Ceresa and Gross--Schoen
  Cycles*, <https://arxiv.org/abs/2408.07809>, version dated 27 October
  2026; see Theorem 2 and Corollary 3.

