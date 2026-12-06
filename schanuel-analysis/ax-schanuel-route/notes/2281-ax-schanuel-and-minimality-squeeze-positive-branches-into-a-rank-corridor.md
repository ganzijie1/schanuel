# Intermediate corridor, subsequently eliminated fibrewise

**Superseded by Note 2282.** The corridor below is correct but not final.
Fixing the rank-`q` constant block and applying differential Ax--Schanuel to
the remaining `ell=n-q` functions gives a lower bound `ell+s`, whereas the
generic fibre has dimension at most `ell-1`; hence the corridor is empty.

Let `a` be a minimal arity-`n` counterexample, `W` its defect-one locus, and
let `U` be a positive-dimensional analytic germ of `W cap Gamma_exp` through
the generic point. Put
\[
 s=\dim U.
\]
Let `ell` be the rational functional rank of the logarithmic coordinate
functions on `U` modulo constants, and put
\[
 q=n-\ell.
\]
After an integral coordinate change there are `q` independent integer
combinations of the logarithms that are constant on `U`.

Differential Ax--Schanuel gives
\[
 \ell+s\le\dim W=n-1,
\]
and therefore
\[
 q\ge s+1. \tag{1}
\]

Let `M` be the rank-`q` integer matrix of constant combinations. Since
`s>0`, at least one logarithmic direction varies, so `q<n`. The tuple `Ma`
has arity `q` and is rationally independent. Minimality of the original
counterexample gives
\[
 \dim [M]W
 =\operatorname {trdeg}_{\mathbb Q}\mathbb Q(Ma,e^{Ma})\ge q. \tag{2}
\]
On the other hand, `U` lies in a fibre of `W -> [M]W`. Because the selected
point is `Qbar`-generic in `W`, the generic fibre dimension is at least `s`.
Thus
\[
 \dim[M]W\le(n-1)-s. \tag{3}
\]
Combining (2) and (3) gives
\[
 q\le n-1-s. \tag{4}
\]
Hence every positive-dimensional branch must satisfy the exact corridor
\[
 \boxed{s+1\le q\le n-1-s},
 \qquad n\ge2s+2.
\]

Consequences:

* branches of dimension at least `(n-1)/2` are impossible;
* a curve branch (`s=1`) needs at least two and at most `n-2` independent
  constant integer combinations;
* the unresolved affine-constant problem is confined to low-dimensional
  fibres with a quantitatively large constant block.

This is stronger than merely saying that Ax--Schanuel produces one affine
relation. It does not yet eliminate the corridor: lower-arity Schanuel gives
the lower image bound but not relative transcendence between the constant
block and the varying block. A completion must show that a corridor branch
splits, or that its constant block is a weak Mumford--Tate/period exception
handled by an arithmetic theorem.
