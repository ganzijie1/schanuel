# Singularity theory records the Jacobian--polar cost but does not create adelic smallness

## 1. Why the smooth identity needs a singular correction

Note 1453 proves on the smooth full-rank open set `U` of the minimal locus
`V` that

\[
                 L_{\rm exc}\simeq\omega_U^{-1}.       \tag{1.1}
\]

This identity cannot simply be evaluated across the singular or rank-drop
locus.  The useful singularity-theoretic objects are the reflexive kernel,
the determinantal ideal of the exponential distribution, and, outside the
local-complete-intersection case, the Nash blow-up.

Assume first that `V` is normal and locally a complete intersection in

\[
                 G=\mathbf G_a^n\times\mathbf G_m^n.
\]

Then `E=I_V/I_V^2` is locally free of rank `n+1`, the restricted
exponential distribution gives a generically surjective map

\[
                 \rho:E\longrightarrow D^*|_V,        \tag{1.2}
\]

and `K=ker rho` is a rank-one torsion-free sheaf.  Let `P_D` be the
codimension-one length divisor of `coker rho`.  The determinant functor,
including this torsion term, and adjunction give

\[
       K^{**}\simeq \det E\otimes\det D\otimes
                         \mathcal O_V(P_D)
                  \simeq\omega_V^{-1}(P_D).            \tag{1.3}
\]

Off `P_D` this is Note 1453.  Along `P_D`, saturation enlarges the excess
kernel; the primitive cofactor does not acquire that extra freedom.

## 2. The cofactor section carries the rank-drop ideal

Let

\[
 \mathfrak p_D=\operatorname {Fitt}_0(\operatorname {coker}\rho)
               =I_n(\rho)                              \tag{2.1}
\]

be the ideal of maximal minors.  Contraction of `wedge^n rho` produces the
cofactor morphism

\[
 \det E\otimes\det(D^*)^{-1}\longrightarrow E.        \tag{2.2}
\]

Its image is contained in `K`, and in codimension one its saturation is
exactly

\[
        \operatorname {im}(\operatorname {cof}\rho)
              =\mathfrak p_D K                         \tag{2.3}
\]

after identifying `K` with its reflexive hull.  Indeed, over a DVR the
Smith form of `rho` is

\[
 \operatorname {diag}(\pi^{a_1},\ldots,\pi^{a_n})
       \oplus 0,
\]

so `length(coker rho)=a_1+...+a_n`, while the sole saturated kernel
generator is multiplied by `pi^(a_1+...+a_n)` in the cofactor vector.

Writing `P_D` for the divisorial part of `mathfrak p_D`, (2.3) and (1.3)
become

\[
 \boxed{K^{**}\simeq\omega_V^{-1}(P_D),\qquad
        \operatorname {im}(\operatorname {cof}\rho)^{**}_{K}
        =K^{**}(-P_D)\simeq\omega_V^{-1}.}             \tag{2.4}
\]

Here the subscript means reflexive saturation as a fractional submodule of
the saturated kernel.  Thus a cofactor scalarization has a zero of order
`P_D` relative to a primitive saturated excess direction.  It cannot claim
the apparent positive twist in `K^{**}` for free; its `T`-th power pays
`T P_D` in that comparison.

## 3. Nash blow-up gives the non-lci replacement

For a reduced pure-dimensional `V`, let

\[
             \nu:\widehat V\longrightarrow V
\]

be the Nash blow-up and let `Q` be its tautological rank `dim V` quotient
of `nu^* Omega_G`.  The Mather canonical line is

\[
                 \widehat\omega_V=\det Q.             \tag{3.1}
\]

The Nash blow-up need not be normal.  To make divisorial and reflexive
statements unambiguous, pass to its normalization, or to a resolution

\[
                 \mu:\widetilde V\longrightarrow\widehat V.
\]

Pull back `Q` and let `N^*_(Nash)` be the kernel of
`mu^*nu^*Omega_G -> mu^*Q`.  On the full-rank open set, restriction to `D`
has a rank-one kernel; let `widetilde L_exc` be its saturation.  If
`widetilde P_D` is the divisorial part of the maximal-minor ideal of this
map, the same determinant calculation gives

\[
 \boxed{\widetilde L_{\rm exc}
   \simeq\mu^*\widehat\omega_V^{-1}(\widetilde P_D),
 \qquad
 \operatorname {im}(\operatorname {cof})^{\rm div}
   \simeq\mu^*\widehat\omega_V^{-1}.}                \tag{3.2}
\]

There are **two distinct divisors** in a raw equation presentation.

1. `widetilde P_D` is the `D`-dependent rank-drop divisor of the map from
   the already saturated Nash conormal bundle to `D^*`.
2. Comparing raw Kahler/Jacobian conormals with the tautological Nash
   conormal introduces the Jacobian or Mather-discrepancy divisor.

The first is measured by the maximal minors of the restricted distribution
map.  The second is measured by the image of top Kahler differentials in
the Mather canonical line.  Polar multiplicities can relate their
intersection data in a chosen family, but the two divisors are not equal by
definition and must not be merged without an additional theorem.  A raw
cofactor presentation pays both applicable comparison factors.

## 4. What polar multiplicities can and cannot do

Polar varieties and Le--Teissier multiplicities can make the correction in
(2.4), and separately the raw-to-Nash comparison, computable in a family.
They can help in three concrete ways:

1. certify that the rank-drop locus has codimension at least two, in which
   case `P_D=0` and the smooth anticanonical identity extends reflexively;
2. compute the divisorial loss when rank drops in codimension one;
3. control specialization of the conormal cycle and prevent an alleged
   nonzero jet from disappearing on a singular fibre.

They do **not** attach a product-formula height to a vector at a
transcendental complex point.  Nor does a large polar multiplicity provide
analytic vanishing credit: in the cofactor lattice it appears with the
negative sign in (2.4).  For order `T`, both its finite valuation and its
metric contribution scale linearly with `T`; there is no automatic
quartic-logarithmic surplus.

## 5. A cusp shows why saturation is compulsory

For the cusp `y^2=x^3`, normalized by `(x,y)=(t^2,t^3)`, the defining
conormal is

\[
             df=(-3x^2,2y)=t^3(-3t,2).                \tag{5.1}
\]

The factor `t^3` is the raw Jacobian-to-Nash saturation contribution.
Treating `df` as a
primitive conormal generator invents three orders of vanishing.  The Nash
conormal is generated by the saturated vector `(-3t,2)`; the missing
factor must remain in the divisor ledger.  This example audits the second
divisor in Section 3; it is **not** by itself an example of the
`D`-rank-drop divisor `P_D` in (2.3), because no restricted distribution
map has been specified.

## 6. Consequence for the Schanuel route

Singularity theory is useful here as an exact bookkeeping and extension
mechanism.  It upgrades Note 1453 to the following safe statement:

> the primitive cofactor line is anticanonical (Mather-anticanonical in the
> non-lci case); the saturated excess kernel gains the effective
> `D`-rank-drop divisor, while a raw singular presentation may additionally
> pay a distinct Jacobian/Mather saturation divisor.

Therefore singularities cannot by themselves supply the missing adelic
contraction of Note 1455.  A successful use would have to prove the strong
extra fact `P_D=0` in codimension one and then combine it with either
Gauss-map rigidity or a genuine arithmetic specialization theorem.

`tools/check-singular-cofactor-polar-cost.py` checks the DVR Smith/cofactor
identity and the cusp saturation factor.

For the Nash blow-up, Mather canonical line, Jacobian discrepancy, and their
relation to jet schemes used above, see de Fernex--Docampo,
[*Jacobian discrepancies and rational singularities*](https://arxiv.org/abs/1106.2172).
