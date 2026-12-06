# Fibrewise Ax--Schanuel eliminates every positive-dimensional branch

Let `a` be a minimal arity-`n` Schanuel counterexample, let `W` be the
`Qbar`-locus of `(a,e^a)`, and recall that `dim W=n-1`. We prove that the
analytic intersection `W cap Gamma_exp` is isolated at the selected generic
point.

Assume instead that an irreducible analytic germ `U` of positive dimension
`s` passes through the point. Let `q` be the rank of the lattice of integer
linear combinations of the logarithmic coordinate functions that are
constant on `U`. This lattice is saturated, so after a `GL_n(Z)` change of
coordinates write
\[
 z=(c,b),\qquad c\in\mathbb C^q,quad b\in\mathbb C^\ell,quad
 \ell=n-q,
\]
where all `c_i` are constant on `U` and the functions `b_1,...,b_ell` are
`Q`-linearly independent modulo the constant field. Since `U` is
positive-dimensional, `ell>=1`, `q<n`, and the Jacobian rank of `b` on `U`
is `s`.

Consider the algebraic projection
\[
 \pi_c:W\longrightarrow\mathbb G_a^q\times\mathbb G_m^q.
\]
The tuple `c` is rationally independent. Because `q<n`, minimality of `a`
implies Schanuel for `(c,e^c)`, hence
\[
 \dim\pi_c(W)
 =\operatorname {trdeg}_{\mathbb Q}\mathbb Q(c,e^c)\ge q.
\]
The selected point is generic in `W`, so the fibre `F` through it is a
generic fibre and
\[
 \dim F\le(n-1)-q=\ell-1. \tag{1}
\]

But `U` is contained in this fibre. After fixing the numerical constants
`(c,e^c)`, its varying coordinates are `(b,e^b)`. Differential
Ax--Schanuel over the complex constant field gives
\[
 \operatorname {trdeg}_{\mathbb C}
 \mathbb C(b,e^b)\ge\ell+s, \tag{2}
\]
because the `b_i` are rationally independent modulo constants and their
Jacobian has rank `s`. The Zariski closure of this germ is contained in
`F_C`, so (1) gives the opposite bound
\[
 \operatorname {trdeg}_{\mathbb C}
 \mathbb C(b,e^b)\le\ell-1. \tag{3}
\]
Equations (2) and (3) contradict each other.

Therefore no positive-dimensional analytic germ of the exponential graph
lies in `W` through the selected point. The minimal counterexample is a
genuinely isolated exponential-algebraic intersection.

This closes the affine-constant branch that Notes 2266 and 2281 had left as
a relative gap. The key was to apply Ax--Schanuel again **inside the generic
fibre after fixing the constant block**, rather than trying to add ordinary
Schanuel inequalities for the constant and varying tuples.

The remaining obstruction is purely the isolated arithmetic one: produce
finite deck propagation (FDDP) or an equivalent nonvanishing contradiction.
