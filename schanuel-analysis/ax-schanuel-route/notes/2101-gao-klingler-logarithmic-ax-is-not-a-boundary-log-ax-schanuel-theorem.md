# Note 2101. Gao--Klingler's “logarithmic Ax” is not a boundary log Ax--Schanuel theorem

## 1. The naming ambiguity

Section 7.4 of Gao--Klingler is titled “Logarithmic Ax.”  Its setup is
nevertheless the ordinary period map of a VMHS over a complex algebraic
variety \(S\):

\[
 [\Phi]:S^{\rm an}\longrightarrow\Gamma\backslash\mathcal D. \tag{1.1}
\]

The analytic set in Theorem 7.2 lies in the usual fiber product

\[
 S^{\rm an}\times_{\Gamma\backslash\mathcal D}\mathcal D.    \tag{1.2}
\]

The theorem does not replace \(S\) by a log pair \((\bar S,D)\), does not
use a Kato--Usui boundary period space, and does not state an inequality for
limiting nilpotent orbits supported at \(D\).

Thus the word “logarithmic” in that section cannot be used as authorization
to insert a boundary limiting mixed Hodge structure into Theorem 1.1.

## 2. Exact one-parameter boundary model

Let \(q\) be a coordinate on a punctured disk and put

\[
 \ell(q)=\frac{\log q}{2\pi i}.
\]

A scalar regular-singular extension period has local form

\[
 T(q)=R\,\ell(q)+h(q),                                \tag{2.1}
\]

where \(R\) is its monodromy residue and \(h\) is holomorphic at \(q=0\).
An algebraic toric coordinate has the form

\[
 Z(q)=q^m u(q),\qquad u(0)\ne0,                       \tag{2.2}
\]

with integral valuation \(m\).  The logarithmic residual is

\[
\begin{aligned}
 \theta_{\log}
 &=d\log Z-2\pi i\,dT\\
 &=(m-R)\frac{dq}{q}+d\log u-2\pi i\,dh.             \tag{2.3}
\end{aligned}
\]

Hence

\[
 \boxed{\operatorname{Res}_{q=0}\theta_{\log}=m-R.}  \tag{2.4}
\]

This is the exact boundary datum sought in Notes 2085 and 2100.

## 3. Open graph preservation forces residue cancellation

If the pair lies on the ordinary exponential graph throughout a punctured
neighborhood,

\[
 Z(q)=\exp(2\pi i T(q)),                              \tag{3.1}
\]

then

\[
 q^m u(q)=q^R\exp(2\pi i h(q)).
\]

Single-valuedness and equality of valuations force

\[
 m=R,\qquad u=\exp(2\pi i h),                         \tag{3.2}
\]

and therefore

\[
 \boxed{\theta_{\log}=0.}                             \tag{3.3}
\]

This is the boundary form of the Kummer cancellation in Notes 2090 and
2095.  A nonzero residue can survive only when the matching is imposed at
the normalized boundary value, not on an open exponential-graph germ.

## 4. Boundary-only matching is invisible to the ordinary theorem

The normalized period

\[
 T_{\rm reg}(q)=T(q)-R\ell(q)=h(q)                   \tag{4.1}
\]

has a finite value at \(q=0\).  One may impose

\[
 u(0)=\exp(2\pi i h(0))                              \tag{4.2}
\]

while allowing \(m-R\ne0\).  Then the normalized values match at the
boundary and (2.4) is nonzero.

But (4.2) defines only a condition at \(q=0\), which is not a point of the
open base \(\Delta^*\).  It supplies no positive-dimensional analytic
subset of (1.2).  Applying Gao--Klingler Theorem 1.1 to it would be a
category error.

Approaching \(q=0\) by a sequence also does not help: Ax--Schanuel is a
dimension statement for analytic irreducible subsets, not a statement
about a convergent sequence of isolated points.

## 5. Two parameters do not remove the applicability gap

For a normal-crossing boundary \(q_1q_2=0\), write

\[
 T=\sum_{j=1}^2 R_j\ell(q_j)+h(q),\qquad
 Z=q_1^{m_1}q_2^{m_2}u(q).                            \tag{5.1}
\]

Then

\[
 \operatorname{Res}_{q_j=0}\theta_{\log}=m_j-R_j.    \tag{5.2}
\]

The residue vector can survive modulo an old Tate line, and two central
coordinates give a residue matrix whose quotient rank is directly
computable.  Nevertheless, if the ordinary graph identity holds on the
open quadrant, every row of \(M-R\) is zero.  If it holds only on the
boundary, the ordinary mixed Ax--Schanuel theorem still has no analytic
set to which it applies.

## 6. The actual missing theorem

Kato--Nakayama--Usui theory supplies log manifolds and extended period maps
for nilpotent cones.  It does not by itself supply an Ax--Schanuel
dimension inequality.

The boundary route needs the following additional result.

> **Log-boundary Ax--Schanuel (LBAS).** For an admissible VMHS on a
> log-smooth pair \((\bar S,D)\), an analytic irreducible subset of the
> graph of the extended log period map into a Kato--Usui type partial
> compactification satisfies a dimension inequality whose weak-special
> term includes the surviving nilpotent cone and unipotent residue orbit.

The required application must count a nonzero quotient residue

\[
 [m-R]\ne0
\]

as a retained weak logarithmic direction even though the normalized
period value lies on a boundary matching incidence.

No theorem located in the current primary literature gives this exact
statement.  Gao--Klingler proves the open mixed-period theorem; recent
Kato--Usui work proves completion of period maps by nilpotent orbits.  The
bridge between these two results remains new.

## 7. Two possible exits

The proof program now has two logically valid options.

1. Prove LBAS for the specific two-step Heisenberg/Tate boundary needed
   here.  A full general Kato--Usui theorem is unnecessary if the local
   period domain is an explicit unipotent group.
2. Convert the boundary residue to an interior positive-dimensional
   analytic incidence without restoring the exponential graph by an
   algebraic unit.  Such a conversion must avoid both the cancellation
   (3.3) and the zero-locus weak-orbit loss of Note 2100.

The first option is now more concrete.  In a two-step Heisenberg block the
log period map is polynomial in the logarithmic coordinates by the
Baker--Campbell--Hausdorff formula, so a special-case LBAS may reduce to
Ax's differential theorem for exponentials plus an explicit central
commutator ledger.

## 8. Verification

Run:

    python tools/check-note2101-boundary-log-residue.py

The checker verifies the residue formula, open-graph cancellation, and the
rank of a two-level quotient residue matrix.

## References

* Z. Gao and B. Klingler, *The Ax--Schanuel conjecture for variations of
  mixed Hodge structures*, Math. Ann. 388 (2024), especially Theorems 1.1
  and 7.2.
* K. Kato, C. Nakayama, and S. Usui, the theory of extended period domains
  and log mixed Hodge structures.
* C. Robles, *Completion of two-parameter period maps by nilpotent
  orbits*, arXiv:2312.00542.
