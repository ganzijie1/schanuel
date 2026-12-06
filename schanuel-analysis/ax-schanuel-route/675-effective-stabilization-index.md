# Effective finite stabilization index

## Algebraic procedure

Let `B=Qbar[x_1,...,x_n,y_1,...,y_n]`, let
`I=(f_1,...,f_s)`, and let `R` be the radial derivation.  Define

    J_q = (R^k f_j : 0 <= k <= q, 1 <= j <= s).

Each `J_q` is finitely generated and

    J_0 subseteq J_1 subseteq J_2 subseteq ... .

Noetherianity gives a finite stabilization index `q_0`.  It can be found by
the following terminating exact procedure, assuming the generators of `I`
are available over a computable algebraic coefficient field:

1. compute the derivative generators `R^k f_j`;
2. compute a reduced Gröbner basis of `J_q`;
3. compute a reduced Gröbner basis of `J_(q+1)`;
4. stop at the first equality of the two bases.

Equality of ideals is decidable by mutual Gröbner reduction.  Termination is
guaranteed by the ascending-chain condition, although no useful uniform small
bound for `q_0` is asserted here.

## Why this matters for the arithmetic bridge

The AJR depth is no longer an unspecified infinite requirement.  For the
chosen finite relation presentation, it suffices to produce Tate-jet
certificates through order `N=q_0`.  Note 674 then converts those certificates
to the radial vanishing needed by Note 672.

The logical chain is now:

    finite generators of I(W)
      => computable q_0
      => AJR at Tate order q_0
      => pointed R-stable Z through p
      => Ax--Schanuel dimension contradiction.

## Important limitation

The procedure is conditional on having an explicit finite presentation of the
actual relation ideal `I(W)`.  It does not compute `I(W)` from an arbitrary
tuple of complex numbers, and therefore does not by itself prove Schanuel.
It does show that the remaining AJR demand is genuinely finite once the
minimal counterexample's algebraic locus is fixed.

## Status

`PROVED`: termination and finite reduction by Noetherianity/Gröbner equality.

`OPEN`: constructing the required relation ideal and its AJR certificates for
an arbitrary hypothetical counterexample.
