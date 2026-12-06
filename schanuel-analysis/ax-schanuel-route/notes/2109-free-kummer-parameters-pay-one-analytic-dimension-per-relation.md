# Note 2109. Free Kummer parameters pay one analytic dimension per relation

## 1. The tempting positive-dimensional lift

Let \(a\in\mathbf C^n\), \(e^a=\beta\in\overline{\mathbf Q}^{*n}\),
and let \(K\in\operatorname {Mat}_{n,r}(\mathbf Z)\).  Add \(r\)
exponential parameters

\[
 (T,Z)\in\mathbf G_a^r\times\mathbf G_m^r,qquad Z=e^T,
\]

and impose the algebraic toric coupling

\[
 Y=\beta Z^K.                                        \tag{1.1}
\]

On the local exponential graph this gives

\[
 X=a+KT.                                             \tag{1.2}
\]

If \(r\ge2\), the single equation \(F(X)=0\) usually cuts a
positive-dimensional germ

\[
 F(a+KT)=0                                           \tag{1.3}
\]

through \(T=0\).  This does not propagate the original relation and does
not create an Ax--Schanuel defect.

## 2. Exact dimension conservation

Work in the exponential group of dimension \(n+r\), whose algebraic
ambient dimension is \(2(n+r)\).  Let \(H_1,\ldots,H_s\in
\overline{\mathbf Q}[X]\), and define the algebraic variety

\[
 V:\quad Y=\beta Z^K,qquad H_1(X)=\cdots=H_s(X)=0.   \tag{2.1}
\]

When the equations are algebraically independent along the relevant
component,

\[
 \dim V=2(n+r)-n-s=n+2r-s.                           \tag{2.2}
\]

The exponential graph has dimension \(n+r\), so the expected intersection
dimension is

\[
 (n+2r-s)+(n+r)-2(n+r)=r-s.                          \tag{2.3}
\]

On the local branch (1.2), the intersection is exactly the zero locus

\[
 H_i(a+KT)=0\qquad(1\le i\le s)                      \tag{2.4}
\]

inside \(T\)-space.  If its Jacobian has rank \(s\), its analytic
dimension is also

\[
 \boxed{r-s.}                                        \tag{2.5}
\]

Thus free Kummer parameters convert an isolated relation into a
positive-dimensional zero set only by paying the expected analytic cost.
They do not preserve the original excess unit.

For \(s=1,r=2\), the attractive-looking curve (1.3) has expected and
actual dimension one.  For \(s=2,r=3\), two equations give an expected and
actual curve.  Neither realizes AGPR.

## 3. The only escape is the desired rank drop

At \(T=0\), the Jacobian of (2.4) is

\[
 J_{ij}=dH_i(a)(k_j),                                 \tag{3.1}
\]

where \(k_j\) are the columns of \(K\).  Two algebraically independent
ambient equations cost only one analytic dimension exactly when

\[
 \operatorname {rank}J=1<2.                          \tag{3.2}
\]

But (3.2) is precisely the paired-conormal dependence which AGPR asks
geometry to produce.  Adding parameters does not imply it.

If the rank drop persists on a Zariski-dense open subset of an irreducible
relation divisor, then the restricted differentials are dependent in its
function field.  In the base ring, Note 2107 forces all equations
vanishing on that divisor into \((F)\); in an auxiliary mixed-period space
one still needs a genuinely non-split off-diagonal coupling.

## 4. Comparison with split suspension

The split suspension of Note 2067 instead imposes

\[
 F(X-KT)=0.                                           \tag{4.1}
\]

On (1.2), this becomes \(F(a)=0\) identically, so the analytic branch has
dimension \(r\) while the expected dimension is \(r-1\).  The old excess
unit is retained, but the algebraic shear \(A=X-KT\) identifies the family
with the original isolated problem times a free exponential graph.

The two constructions exhaust the elementary alternatives:

* \(F(X)=0\): non-split appearance, but no excess;
* \(F(X-KT)=0\): excess one, but algebraically split.

A nonlinear shift cannot preserve the exponential graph algebraically:
Notes 2082--2083 classify every open graph-preserving algebraic
correspondence as rational Kummer.

## 5. Consequence for AGPR

AGPR cannot be obtained by adding enough free Kummer variables and then
taking an ordinary complete intersection.  Its two equations must be
analytically dependent for a reason not already encoded by the free
parameter count.  Equivalently, one must prove a rank drop such as (3.2)
from global mixed-period monodromy while retaining the quotient weak orbit.

This is an entrance theorem, not a dimension trick.

## 6. Verification

Run

```text
python tools/check-note2109-kummer-parameter-dimensions.py
```

