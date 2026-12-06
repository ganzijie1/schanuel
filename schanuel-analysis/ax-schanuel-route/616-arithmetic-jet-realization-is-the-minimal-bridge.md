# Arithmetic jet realization is the minimal bridge

## 1. Why the target must be finite-order

The finite coideal lemma of Note 610 says that, for generators `f_j` of the
minimal algebraic relation ideal, vanishing of the finitely many Tate jets

`per(delta^alpha f_j)=0`,  `0 <= alpha_i <= deg_{X_i}(f_j)`,

forces every integral Tate translate `(a+2 pi i k,e^a)` into the same
relation locus.  Finite-grid interpolation then gives an affine fibre and
contradicts `dim(W)=n-1`.

This is strictly weaker than global stability `delta_i(J) subset J`.  Global
stability would force the full additive coideal, and for a nonconstant linear
residual `R` one has `delta_v R=Z u dot v`; on the generic open set this is a
unit.  The strong condition would therefore erase the residual rather than
prove its vanishing.

## 2. Arithmetic-jet realization (AJR)

For a hypothetical minimal circuit, define `AJR_N` to mean the following
finite package.

1. There is a number field `F`, a smooth `F`-model of the coefficient
   variety, and a finite cover carrying an integral horizontal lattice
   whose complex comparison coordinate contains the Tate period `2 pi i`.
2. The selected complex branch is a specified comparison point of this
   lattice, not merely an unlabelled lift of the torus coordinate.
3. The algebraic relation generators admit horizontal comparison sections
   `s_j` whose first `N` covariant Tate derivatives at the selected point
   agree with the algebraic derivatives `delta^alpha f_j`.
4. For every `alpha` in the degree box of `f_j`, the arithmetic realization
   supplies an integral or number-field vanishing certificate for
   `s_j^(alpha)` at that point.

The package is finite: `N` is the maximum additive degree of a chosen finite
generating set.  It asks only for the jets needed by interpolation, not an
infinite monodromy-invariant ideal.

## 3. Conditional bridge theorem

Assume `AJR_N` for the minimal circuit and that the comparison sections are
faithful on the selected relation ideal.  Horizontal Taylor expansion in the
Tate coordinate gives

`f_j(a+2 pi i k,e^a)=sum_alpha k^alpha/alpha! * per(delta^alpha f_j)=0`

for every integer vector `k`.  The finite-grid argument of Note 350 then
contains an `n`-dimensional affine fibre in `W`, contradicting
`dim(W)=n-1`.  Hence

`Ax--Schanuel + AJR_N => Schanuel`.

The proof uses no unproved infinite stability and no assertion that the
selected point is algebraic.  The arithmetic input is exactly the finite
jet vanishing certificate.

## 4. What a theta/interpolation construction must deliver

Multilevel theta or Hermite--Padé blocks are useful only if their normalized
comparison sections satisfy all four AJR conditions.  In particular, they
must provide:

- a branch-labelled integral lattice, so that the Tate coordinate is fixed;
- a horizontal map to the actual relation generators, not only to a product
  or Rees power of the residual;
- a nonzero arithmetic norm/divisibility certificate for each required jet;
- a faithful comparison at the selected transcendental fibre.

Local contact order, a theta zero, or a determinant with coefficients in the
transcendental period field supplies none of these certificates by itself.

## 5. The remaining construction problem

The natural Kummer, Heisenberg, and ordinary `K_2` realizations audited in
Notes 573--600 fail one of the four conditions: they either lose the branch,
return only a regulator derivative, produce a Rees power, or have no
number-field norm at the selected fibre.  The next concrete mathematical
target is therefore an AJR construction for the matched rank-one cylinder.
Any construction that succeeds there would close the minimal-counterexample
proof by the conditional bridge above.

## Status

`THEOREM`: AJR_N implies the finite Tate grid and the Schanuel contradiction.

`TARGET`: construct AJR_N from a number-field period/normal-function object.

`BARRIER`: current theta, Kummer, and interpolation objects do not yet give
the required faithful arithmetic jet certificates.
