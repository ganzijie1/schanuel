# Note 2095. A one-axis biextension jet is gauge dependent and an algebraic-unit twist cancels on the exponential graph

## 1. The one-axis escape from the product-ideal no-go

Use local coordinates \(z\) on \(J\) and \(w\) on \(J^\vee\). A
bi-rigidified Poincare coordinate has a logarithm
\[
 \ell(z,w)\in (z)(w).
\]
At the double origin its first jet is zero. At a one-axis point
\((0,w_0)\), \(w_0\ne0\), the term
\[
 \ell(z,w)=c zw+\cdots
\]
has normal derivative \(cw_0\,dz\), which can be nonzero.

This does not yet define an invariant. A compatible frame change
\[
 \ell'(z,w)=\ell(z,w)+a zw
\]
preserves both rigidifications and changes the derivative at
\((0,w_0)\) by \(aw_0\,dz\). Since \(a\) is arbitrary, the ordinary
one-axis first jet of the Poincare torsor is gauge dependent.

Therefore a successful one-axis construction must provide more than a
biextension line. It needs a canonical section or a canonical connection
and a specified section whose covariant derivative is nonzero.

## 2. The algebraic-unit trap

Suppose that a canonical local algebraic trivialization turns the proposed
section into an algebraic unit \(f\) with \(f(h)=1\). Starting from an
exponential pair
\[
 Z=e^{T_0},
\]
the formal marked twist is
\[
 T=T_0+\log f,\qquad Z\ \text{unchanged}.            \tag{2.1}
\]
At \(h\), this has the desired residual
\[
 d\log Z-dT=-d\log f.
\]
But away from \(h\),
\[
 e^T=Zf\ne Z,
\]
so (2.1) is not a germ in the ordinary exponential graph.

There is only one algebraic way to restore the graph:
\[
 Z'=Zf=e^T.
\]
Then the residual cancels identically:
\[
 \boxed{d\log Z'-dT
 =d\log Z+d\log f-dT_0-d\log f=0.}                  \tag{2.2}
\]

Thus an algebraic-unit representative of the one-axis section is exactly
a charged Kummer suspension. Keeping the old torus coordinate leaves the
graph; changing the torus coordinate to the correct one kills the proposed
new conormal.

## 3. Consequence for Note 2091

Note 2091's local formula is valid as a formal marked-point identity, but
it does not by itself produce a positive-dimensional germ in the ordinary
exponential graph. To use ordinary Ax--Schanuel, one must prove one of:

1. the twist is realized by an algebraic correspondence preserving an
   open exponential-graph germ; Note 2083 then forces a rational Kummer
   correspondence, for which (2.2) cancels the residual;
2. the twist occurs only as a boundary logarithmic residue and the
   limiting mixed period map has its own Ax--Schanuel theorem;
3. a larger mixed period domain contains both the exponential coordinate
   and the normal-function coordinate, with an algebraic incidence whose
   expected-dimension defect survives projection back to the marked point.

An independent auxiliary curve or Poincare factor is not enough. Its
canonical section either becomes a local algebraic unit and falls under
(2.2), or remains a period coordinate outside the scope of the ordinary
exponential graph.

## 4. Revised target

The surviving target is MBAS (mixed-boundary Ax--Schanuel):

1. a boundary variation with the two rational Tate centers of Note 2092;
2. a canonical normal-function or biextension section with nonzero
   logarithmic residual in the second center;
3. an Ax--Schanuel theorem for the combined exponential and mixed-period
   map;
4. an algebraic incidence at the selected point whose defect is not
   removed by the added period coordinate;
5. projection of the mixed residual to the quotient of the old excess
   line, recovering the nonzero coefficient in Note 2085.

This is stricter than BHTR alone. It closes the algebraic-unit loophole and
states exactly why a genuine mixed-period theorem, rather than a local
choice of logarithm, is required.

## 5. Verification

Run: python tools/check-note2095-one-axis-gauge-and-kummer.py

