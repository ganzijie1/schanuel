# Note 1580. The universal translate discriminant is smooth but Zariski dense

## Setup

Let

\[
G_n=\mathbf G_a^n\times \mathbf G_m^n,
\qquad
\Gamma_n=\{(z,e^z):z\in\mathbf C^n\}.
\]

Assume that \(p\in V\cap\Gamma_n\), where \(V\subset G_n\) is an irreducible
\(\overline{\mathbf Q}\)-variety of dimension \(n-1\), and that the
intersection is transverse at \(p\):

\[
T_pV\cap T_p\Gamma_n=0.
\]

This is the local geometry supplied by an original minimal-arity defect-one
counterexample after Note 1579 has removed every positive-dimensional branch.

Consider the universal translate map

\[
\mu:\Gamma_n\times V\longrightarrow G_n,
\qquad (\gamma,v)\longmapsto \gamma v^{-1}.
\]

It sends \((p,p)\) to the identity \(e\).

## 1. The local image is a smooth analytic hypersurface

Use invariant tangent coordinates on the commutative algebraic group \(G_n\).
Then

\[
d\mu_{(p,p)}(u,w)=u-w.
\]

Transversality makes this map injective, because its kernel is the diagonal
copy of \(T_p\Gamma_n\cap T_pV\).  Its rank is therefore

\[
n+(n-1)=2n-1.
\]

The holomorphic constant-rank theorem gives a neighbourhood on which \(\mu\)
is an immersion and its image \(\Sigma_p\) is a smooth analytic hypersurface
germ at \(e\).

Its conormal line is

\[
N^*_{\Sigma_p/G_n,e}
=(T_p\Gamma_n+T_pV)^\perp
=\operatorname{Ann}(T_p\Gamma_n)\cap N^*_{V/G_n,p}.
\]

Thus this conormal is exactly the derived excess line \(L_{\rm exc,p}\) from
Note 1453.  The translate construction therefore gives a genuine geometric
meaning to the excess covector.

## 2. Nevertheless the hypersurface germ is Zariski dense

Fix any \(v_0\) in the chosen neighbourhood of \(p\) inside \(V\).  The local
image contains

\[
U_{\Gamma}\,v_0^{-1},
\]

where \(U_{\Gamma}\) is a nonempty analytic open subset of \(\Gamma_n\).
Every such open subset is Zariski dense in \(G_n\).  Indeed, if a Laurent
polynomial \(P(X,Y,Y^{-1})\) vanishes on it, then

\[
P(z,e^z,e^{-z})=\sum_{m\in F}p_m(z)e^{m\cdot z}
\]

vanishes on an open set.  It vanishes identically by analytic continuation,
and the linear independence of exponential polynomials with distinct
frequencies forces every polynomial coefficient \(p_m\) to be zero.

Translation by \(v_0^{-1}\) is algebraic, so \(U_\Gamma v_0^{-1}\), and hence
\(\Sigma_p\), is Zariski dense in \(G_n\).

Consequently no nonzero algebraic function can define the local hypersurface
germ \(\Sigma_p\).  Any local first integral whose differential spans
\(L_{\rm exc,p}\) is necessarily transcendental.

## 3. Why this closes one tempting route

The universal translate construction does not turn the isolated graph point
into an algebraic anomalous locus to which an Ax--Schanuel exceptional-set
classification can be applied.  It produces a perfectly smooth analytic
hypersurface of codimension one which is already Zariski dense.

Therefore the missing bridge cannot merely be:

1. form all translates through the isolated point;
2. take their local discriminant;
3. invoke algebraic exceptional-intersection theory.

An additional theorem must force arithmetic algebraization or rigidity.  A
usable version would need at least one of the following:

* algebraic differential equations of uniformly bounded complexity for the
  local first integral;
* compatible algebraic contact of unbounded order whose heights are controlled;
* an arithmetic slope/adelic estimate contradicting the existence of the
  transcendental hypersurface with the prescribed \(\overline{\mathbf Q}\)
  jet at the identity.

The calculation identifies the precise object such a theorem must control:
not an algebraic divisor, but the all-order jet of the Zariski-dense analytic
translate hypersurface, beginning with the excess conormal line.

## 4. One-dimensional model

For \(n=1\), an open graph patch \(Y=e^X\) is an analytic curve in
\(\mathbf G_a\times\mathbf G_m\), but it is Zariski dense.  The higher
dimensional \(\Sigma_p\) has exactly the same mismatch: analytic codimension
one and algebraic codimension zero.

## Conclusion

The translate incidence does recover \(L_{\rm exc}\) canonically, but it does
not algebraize it.  The main route should now target an arithmetic theorem on
the jet/height of this transcendental hypersurface, rather than another
ordinary tangent-space or stabilizer argument.

