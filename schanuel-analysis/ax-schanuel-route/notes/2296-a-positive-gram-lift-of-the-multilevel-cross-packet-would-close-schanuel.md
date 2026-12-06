# A positive Gram lift of the multilevel cross packet would close Schanuel

Fix a primitive direction `v`, a prime `ell`, and `zeta=zeta_ell`.  For a
level `j` and a Galois label `a`, define
\[
 g_{j,a}(Z,X,Y)=
 \left(Z,X+\frac j\ell Zv,\zeta^{ajv}Y\right).         \tag{1}
\]
At `j=0` all labels give the identity; at `j=ell` all labels give the same
integer deck transformation because `zeta^(a ell)=1`.

For `f in I(W)` form the multilevel cross packet
\[
 K_f((j,a),(k,b))=f(g_{j,a}^{-1}g_{k,b}p).             \tag{2}
\]
Every diagonal entry is `f(p)=0`.  Expanding `f` in Laurent monomials in
`Y`, and then expanding its restriction to the additive line in powers of
`(k-j)/ell`, gives terms
\[
 C_{r,m}(k-j)^r\zeta^{-ajm}\zeta^{bkm}.                \tag{3}
\]
Since
\[
 (k-j)^r=\sum_{s=0}^r(-1)^s{r\choose s}j^s k^{r-s},   \tag{4}
\]
each term separates into a row feature and a column feature.  If the line
degree is at most `d` and the projected Laurent support has size `s_v`,
then
\[
 \operatorname {rank}K_f
 \leq s_v\sum_{r=0}^d(r+1)
 =s_v{(d+1)(d+2)\over2}.                               \tag{5}
\]
This bound is independent of `ell` and of the number of rational levels.

## Why low rank and zero diagonal do not close the argument

For the one-mode difference `h(c)=zeta^c-1`, the matrix
\[
 H_{ab}=\zeta^{b-a}-1
\]
has zero diagonal, is nonzero, and has rank at most two.  Hence an
arbitrarily large common Fourier kernel does not imply cross vanishing.
This is the exact point at which Note 2295 stops.

## The positive-Gram closure criterion

If a theta/Catalan comparison functor could lift the joint packet of the
ideal generators to a Hermitian positive-semidefinite Gram matrix `G` such
that

1. its diagonal norm at `(j,a)` is zero exactly because all generators
   vanish at `p`, and
2. vanishing of the Gram cross entry forces the corresponding fixed-ideal
   cross evaluations (2) to vanish,

then `G` would be identically zero.  Indeed, every `2 x 2` principal minor
of a positive-semidefinite matrix gives
\[
 |G_{uv}|^2\leq G_{uu}G_{vv}=0.                        \tag{6}
\]
Taking the endpoint from `j=0` to `k=ell` would yield
\[
 f(T,b+Tv,e^b)=0\qquad(f\in I(W)),                     \tag{7}
\]
the one-step deck return of Note 2286.  This would prove Schanuel.

Thus positivity can replace the missing fixed-locus chain map only if it
is a genuine Gram lift, not merely positivity of an unrelated moment
determinant.  For arbitrary complex counterexamples the raw relation values
have no sign, so the lift must come from a canonical Hermitian theta metric
or a residue pairing combined with its complex conjugate.  Establishing
algebraicity and faithfulness of that lift is the remaining theorem; it is
not supplied by the rank factorization alone.

This criterion explains precisely how a Catalan positive-determinant
machine could interact with the Ax--Schanuel route, and why ordinary
low-rank interpolation cannot.
