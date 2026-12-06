# Prime cyclotomic conjugates give a unit normal basis

Let `ell` be prime, `zeta=zeta_ell`, and `O=Z[zeta]`.  The true Galois
orbit of `zeta` is
\[
 \zeta,\zeta^2,\ldots,\zeta^{\ell-1},                  \tag{1}
\]
indexed by `(Z/ell Z)^times`, not by the additive group `C_ell` including
the root `1`.

The elements in (1) form a `Z`-basis of `O`.  Indeed, the standard power
basis is `1,zeta,...,zeta^(ell-2)` and
\[
 \zeta^{\ell-1}=-(1+\zeta+\cdots+\zeta^{\ell-2}).      \tag{2}
\]
Replacing `1` by the last element of (1) is a unimodular column operation.
Thus `zeta` is an integral normal-basis generator and
\[
 O\simeq\mathbb Z[\operatorname {Gal}(\mathbb Q(\zeta)/\mathbb Q)]
\]
as Galois modules.  In particular,
\[
 \operatorname {Tr}_{\mathbb Q(\zeta)/\mathbb Q}(\zeta)
 =\sum_{a=1}^{\ell-1}\zeta^a=-1,                       \tag{3}
\]
which is a unit.  The `ell` augmentation index of Notes 2292--2293 belongs
to the different additive Fourier module and disappears here.

## What this repairs

For a rational deck step `T/ell`, Note 2291 still correctly says that the
comparison field has degree `ell-1` up to a fixed constant-field factor.
But degree growth does not itself impose a determinant denominator: the
Galois-conjugate branches admit the unit integral basis (1).  A
matrix-valued theta/Hermite construction may therefore package all
primitive conjugates without paying the scalar `1/ell` projector.

This is the first viable integral exit from the denominator audit.  It
requires retaining the nontrivial Galois weights; taking an unweighted
average over all `ell` roots reverts to the additive Fourier model.

## The remaining cross-evaluation problem

Let `f in I(W)` and use a primitive deck direction `v`.  At the fixed
additive shift `b+Tv/ell`, the conjugate toric branches are
\[
 p_a=\left(T,b+\frac{T}{\ell}v,\zeta^{av}e^b\right),
 \qquad a\in(\mathbb Z/\ell\mathbb Z)^\times.           \tag{4}
\]
Galois descent controls the diagonal statements `f_a(p_a)=0` for the
correspondingly conjugated translated equations `f_a`.  The desired deck
tangent requires a cross statement comparing `f_a(p_1)` for several `a`,
so that toric motion can be separated from additive motion.  The normal
basis makes that comparison integral, but does not make off-diagonal values
vanish.

Hence the next determinant is the cross-evaluation matrix
\[
                       M_\ell=(f_a(p_b))_{a,b}.          \tag{5}
\]
Its diagonal vanishes tautologically; its off-diagonal entries encode
torus-scaled evaluations of the original relation.  A useful theta identity
must prove a rank defect of (5) whose nullvector survives the unimodular
normal-basis transform.  This is a narrower and arithmetically viable
target, but the rank defect has not yet been proved.
