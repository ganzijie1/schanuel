# Note 2234. The Pluecker--Kummer packet addresses the isolated arithmetic branch, not full Schanuel yet

## 1. Two statements that must not be conflated

Write **ALS** for the algebraic-logarithm statement:

> If \(a_1,\ldots,a_n\in\overline{\mathbf Q}^{\times}\) are
> multiplicatively independent, then any logarithms
> \(L_i\) with \(e^{L_i}=a_i\) are algebraically independent over
> \(\overline{\mathbf Q}\).

Schanuel's conjecture implies ALS. The converse is not known and is not a
formal consequence: in a general Schanuel tuple \(z\), the numbers
\(e^{z_i}\) need not be algebraic.

Notes 2231--2233 construct an arithmetic specialization machine for ALS.
Assuming a relation \(P(L)=0\), the tuple-family centers exist over a
number field, every embedding has a positive-density Kummer edge, and the
edge supplies the algebraic Pluecker relation coordinate
\(\mathcal R_{\mathbf N}\). A successful SPCG and all-place ledger would
therefore prove ALS, not by itself the full Schanuel conjecture.

## 2. The exact Ax--Schanuel boundary

For a putative general counterexample put

\[
 p=(z,e^z)\in G:=\mathbf G_a^n\times\mathbf G_m^n,
 \qquad V=\operatorname {Loc}_{\overline{\mathbf Q}}(p).
\]

After removing rational linear dependencies and taking a minimal
counterexample, one has \(\dim V<n\), and \(p\in V\cap\Gamma_{\exp}\).
Ax--Schanuel rules out an excessive **positive-dimensional analytic
germ** unless it lies in a weakly special locus. It does not rule out an
isolated point of \(V\cap\Gamma_{\exp}\). At such a point all coordinates
are constants for the differential field, so the differential Jacobian
rank is zero; this is the constant-field barrier of Note 2225.

Derived excess, a singular tangent vector, or jets of any one fixed order
do not remove the barrier. Compatible jets of every order would give a
formal arc and hence a positive-dimensional completed local ring, which
contradicts isolatedness. Thus no argument may silently promote finite
osculation to an actual Ax--Schanuel germ.

## 3. The missing specialization theorem

To pass from the full conjecture to ALS one needs a genuinely arithmetic
input. A sufficiently strong version is the following arithmetic Kummer
specialization principle (AKSP).

> Let \(V/\overline{\mathbf Q}\subset G\) contain a non-special isolated
> point \((z,e^z)\in\Gamma_{\exp}\) with \(\dim V<n\). Then there exist a
> number field \(E\), a multiplicatively independent
> \(a\in(E^{\times})^n\), logarithms \(L\) of \(a\), and a nonzero
> polynomial \(P\in\overline{\mathbf Q}[X]\) with \(P(L)=0\), together
> with a flat specialization of the selected local determinant packet of
> \((V,p)\) to the Pluecker--Kummer packet at \((L,a)\), preserving its
> first nonzero Ferrers symbol and finite-place content.

The last clause is essential. Merely finding algebraic points in the
multiplicative projection of \(V\) does not work: a point in an algebraic
fiber need not lie on the exponential graph, and a zero-dimensional
algebraic fiber would make its additive coordinates algebraic, where
Hermite--Lindemann gives a different obstruction.

No theorem in the audited Ax--Schanuel, unlikely-intersection, or
1-motive-period literature currently supplies AKSP. Treating it as an
automatic specialization would be the same unsupported jump identified
in Notes 2225--2226.

## 4. What the fixed-step packet contributes geometrically

At an algebraic exponential point, Proposition 10.4 of arXiv:2611.39117
supplies exactly the Kummer deformation missing from the constant-field
picture:

\[
 Y_{c+e}-Y_c=A L,qquad
 \sigma(b_{c+e})/\sigma(b_c)=a^A.                  \tag{4.1}
\]

The centers are algebraic, but their logarithmic chord is the desired
constant direction. The Pluecker cross ratio of Note 2232 converts that
chord into an algebraic approximation to \(L\), and the sparse determinant
of Note 2233 converts the alleged relation into a signed nonzero minor.

Thus the packet is a concrete realization of the **target** of AKSP on
the algebraic branch. It does not manufacture such a Kummer deformation
from an arbitrary isolated point.

## 5. Conditional closure map

The logically valid implications are

\[
 \text{SPCG + all-place ledger}\Longrightarrow\text{ALS},             \tag{5.1}
\]

and

\[
 \text{AKSP + ALS + Ax--Schanuel on positive-dimensional branches}
 \Longrightarrow\text{Schanuel}.                                      \tag{5.2}
\]

The active work therefore has two noninterchangeable gates:

1. **Arithmetic isolated branch:** prove SPCG and its exact all-place
   inequality for the packet of Notes 2231--2233.
2. **Geometric specialization branch:** derive AKSP, or a weaker packet-
   preserving version sufficient for (5.2), from exceptional-intersection
   geometry.

The first gate is now concrete enough for exact determinant and Smith-
content calculations. The second remains the genuinely full-Schanuel
step.
