# Jet Ax--Schanuel needs the full ordered-word simplex

## Why the all-level theta flag is not yet a formal arc

Note 398 proves the complete (F)-multiplicity flag in the common-weight
theta space.  This is an algebraic multiplicity theorem, but jet
Ax--Schanuel applies only after one has a nonconstant formal curve in the
exceptional intersection.  Arbitrarily deep zeros of different auxiliary
sections do not supply such a curve.

For the exact endpoint family, use coordinates

\[
 \lambda,\qquad A=\log(1-t/2),\qquad B=\log(1-t/4).
\]

After clearing the two rational denominators, these form a trajectory of
a polynomial vector field in three variables.  The trajectory is
Zariski-dense: a polynomial relation among (t,A,B) would give an algebraic
relation among logarithms of rational functions whose divisors are
independent.  Thus the nonsingular trajectory has the (D)-property with
constant zero.

Binyamini's multiplicity theorem then gives, for a polynomial (P) of
degree (d) which does not vanish identically on the trajectory,

\[
 \operatorname{ord}_b P|_\gamma
 \le (d+a)^3+2(d+a)^2,
\]

where (a) depends only on the fixed vector field.  The cubic scale is
optimal.  By contrast, the common-weight theta packet has only (m+1)
directions and its confluent determinant carries total target order
(m(m+1)/2).  Hence its bare jet multiplicity is quadratic in its linear
degree.  It cannot exceed the cubic Noetherian bound merely by increasing
the theta level.

**BARRIER.** The all-level flag closes the missing-rank problem, but a
single theta flag is dimensionally subcritical for manufacturing the
formal arc required by Ax--Schanuel.

## The missing directions are the ordered words

Let

\[
 H=2A^2-AB-q.
\]

Under the hypothetical algebraic relation, (H(b)=0), and (H) is a
nonzero quadratic polynomial in the three-variable ring

\[
 R=\overline{\mathbf Q}[\lambda,A,B].
\]

Write (R_{\le m}) for polynomials of total degree at most (m).  Since a
nonzero quadratic is a non-zero-divisor, the associated (H)-adic graded
pieces have exact dimensions

\[
 \dim\frac{H^sR_{\le m-2s}}
 {H^{s+1}R_{\le m-2s-2}}
 =\binom{m-2s+3}{3}-\binom{m-2s+1}{3}
 =(m-2s+1)^2.
\]

Consequently

\[
 \sum_{s=0}^{\lfloor m/2\rfloor}(m-2s+1)^2
 =\binom{m+3}{3}.
\]

This is the full cubic Hilbert rank needed to meet the natural
three-dimensional multiplicity scale.  The cumulative (H)-adic order of
an adapted basis is

\[
 E_m=\sum_{s=0}^{\lfloor m/2\rfloor}s(m-2s+1)^2
 =\frac{m^4}{48}+O(m^3).
\]

The identities are checked in `check-ordered-word-hilbert-flag.py`.

The extra square factor ((m-2s+1)^2) is precisely what is absent from the
single theta chain.  It comes from retaining all ordered monomials in the
two Kummer letters, rather than only the one quadratic word (H^s).

## The theta normalization is locally contractive

At the target (\lambda=-1/2),

\[
 Q=-\frac52,\qquad F=-\frac34,
 \qquad z:=\frac{F^2}{Q^2}=\frac9{100}.
\]

Moreover Note 394 gives

\[
 H'(b)=\frac23\log864.
\]

Therefore the normalized length-lowering coordinate (zH) has

\[
 \boxed{(zH)'(b)=\frac{3\log864}{50}=0.405\ldots<1.}
\]

An (H)-adapted full-simplex determinant would contain the genuinely
contracting local factor

\[
 \left(\frac{3\log864}{50}\right)^{E_m},
\]

whose logarithm is negative of order (m^4).  This is the first packet in
the theta route whose multiplicity growth is large enough to interact
with the optimal three-variable Noetherian scale while also having the
correct local archimedean sign.

## What remains before this becomes a proof

The quotient (F^2/Q^2) is not an integral modular function.  Clearing its
(Q)-denominators and comparing the resulting coefficient lattice at all
finite places may cancel the displayed contraction, just as the factor
(16) did in Notes 395--396.  The local inequality alone is therefore not
an adelic determinant proof.

**NEW LIVE TARGET.** Construct the full lattice of sections corresponding
to the (H)-adic basis of (R_{\le m}), clear the (Q)-powers with the free
module decomposition of Note 398, and compute its Smith volume and
archimedean determinant to leading order (m^4).  If the normalized adelic
defect is positive, the determinant vanishes for large (m); the resulting
unbounded local intersection multiplicity gives a formal curve, and
functional Ax--Schanuel excludes the minimal counterexample.  If the
finite volume cancels the (3\log864/50)^{E_m} gain, this entire theta
realization of the Ax bridge is ruled out at its optimal Hilbert scale.

## Literature boundary

Jet formulations of Ax--Schanuel encode derivatives of a nonconstant
analytic or formal germ; they do not turn an isolated numerical point
into such a germ.  Gabrielov's and Binyamini's multiplicity estimates give
the quantitative criterion for forcing a germ, while Binyamini--Novikov
extend effective local bounds to parameter-dependent Noetherian systems.
None of these results supplies the missing adelic vanishing of the
full-simplex determinant.
