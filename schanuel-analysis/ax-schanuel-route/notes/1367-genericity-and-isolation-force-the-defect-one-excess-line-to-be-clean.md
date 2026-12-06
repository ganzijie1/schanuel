# Genericity and isolation force the defect-one excess line to be clean

## 1. The hypothetical counterexample point is generic on its locus

Let

\[
p=(a,e^a),\qquad
V=\operatorname {Zcl}_{\overline{\mathbf Q}}(p),
\qquad\dim V=n-1                                      \tag{1.1}
\]

for a minimal-arity Schanuel counterexample.  By definition, `p` lies in no
proper `Qbar`-closed subvariety of `V`: if it did, that subvariety would be a
smaller `Qbar`-Zariski locus of the same point.

In characteristic zero the singular locus of an irreducible variety is a
proper `Qbar`-closed subset.  Hence

\[
                         p\in V_{\rm sm}.                \tag{1.2}
\]

Since the ambient group `G=G_a^n x G_m^n` is smooth of dimension `2n`, the
local ideal of `V` at `p` is a complete intersection of codimension `n+1`.
Thus the LCI hypothesis of Note 1366 is automatic for the original minimal
locus, although it is not automatic for an arbitrary auxiliary model.

## 2. The algebraic exponential distribution

On `G` define the commuting algebraic vector fields

\[
D_j={\partial\over\partial X_j}
       +Y_j{\partial\over\partial Y_j},
\qquad j=1,\ldots,n.                                    \tag{2.1}
\]

They span an algebraic involutive rank-`n` distribution `mathcal D`.  Its
leaf through `(a,e^a)` is locally

\[
t\longmapsto(a+t,e^{a+t}),                               \tag{2.2}
\]

namely the exponential graph through `p`.

Choose local equations `f_0,...,f_n` for `V`, over a number field containing
their coefficients.  The map from the exponential distribution to the
normal bundle is represented by the algebraic matrix

\[
J_D=(D_jf_i)_{0\le i\le n,\ 1\le j\le n}.               \tag{2.3}

Its kernel on the tangent side is

\[
T V\cap\mathcal D.                                      \tag{2.4}

## 3. Isolation forces maximal rank

### Theorem 3.1

At `p`,

\[
                         \operatorname {rank}J_D(p)=n.   \tag{3.1}

### Proof

Suppose the rank were `<n`.  Every `n x n` minor of (2.3) would vanish at
`p`.  These minors are algebraic functions defined over `Qbar` on the chosen
chart.  Genericity of `p` forces them to vanish identically on `V`; after
removing a proper closed subset, `T V cap mathcal D` therefore has constant
positive rank.

This intersection distribution is involutive.  Indeed, vector fields tangent
to `V` have bracket tangent to `V`, while sections of `mathcal D` have bracket
in `mathcal D`.  The analytic Frobenius theorem gives a positive-dimensional
integral leaf through `p`, contained both in `V` and in the exponential leaf
(2.2).  Hence `V intersect Gamma_n` has a positive-dimensional analytic germ
at `p`, contradicting the isolated-minimal-counterexample theorem in root
Note 01.  Therefore (3.1) holds.  QED.

The argument also covers a further rank drop at `p`: every determinantal
rank stratum is `Qbar`-closed, so a point generic on `V` has the generic rank
of (2.3).

## 4. The arithmetic excess cofactor line

For each row `i`, delete that row from `J_D` and put

\[
c_i=(-1)^i\det J_D^{\widehat i}.                         \tag{4.1}

Laplace expansion gives the algebraic identities

\[
                         \sum_{i=0}^n c_iD_jf_i=0
                         \quad(1\le j\le n).             \tag{4.2}

By (3.1), the vector `c=(c_0,...,c_n)` is nonzero at `p` and spans the
one-dimensional left kernel of `J_D(p)`.  It is defined symbolically over
the same number field as the equations of `V`; no centering at the
transcendental point is needed to define it.

After restriction to the exponential leaf, choose `n` equations whose
Jacobian minor is nonzero.  They are formal parameters, and the remaining
equation is their combination.  Note 1366 then applies without an extra
hypothesis:

\[
H_0K(F_0,\ldots,F_n)=\mathbf C,qquad
H_1K(F_0,\ldots,F_n)=\mathbf C,qquad H_{\ge2}=0.         \tag{4.3}

The class (4.1) is the algebraic determinant-line precursor of this local
derived excess generator.

## 5. What remains arithmetic

The cofactor section is defined over a fixed number field, but its value at
`p` need not be algebraic: its entries are regular functions evaluated at a
point of transcendence degree `n-1`.  Therefore the ordinary product formula
cannot yet be applied directly to `c(p)`.

The next bridge must keep (4.1) symbolic while constructing auxiliary
Hermite/Macaulay classes, then take traces/norms or specializations whose
values lie in controlled number fields.  It must prove that the single
degree-one class (4.3) survives as a primitive class through unbounded
windows.  This is now a sharper target than assuming an unspecified
singularity invariant:

> amplify the explicit algebraic cofactor vector (4.1), with all circuit
> multiples included, into compatible unbounded top-symbol functionals.

The special amplitude `A_1` calculation models one possible boundary
transport for this line; the universal input is the cofactor construction,
not the quadratic cone.

## 6. Verification

`tools/check-defect-one-excess-cofactor.py` verifies symbolically that the
signed maximal-minor vector annihilates a generic `(n+1) x n` matrix and
checks the clean normal form `(z_1,...,z_n,sum b_i z_i)`.

