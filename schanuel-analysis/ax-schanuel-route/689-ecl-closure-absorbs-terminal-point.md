# ecl closure absorbs the terminal point

## Observation

Let `F=Qbar(b,exp(b))` and suppose a terminal configuration has

    c in F^alg,   exp(c) in F^alg.

Choose the separable minimal polynomial `P(X)` of `c` over `F`.  Then

    P(c)=0,   P'(c) != 0,

so `P(X)` is an exponential-polynomial equation with nonzero Jacobian at `c`.
Consequently

    c in ecl(F).

This is compatible with the terminal defect: ecl algebraicity is weaker than
field membership and does not imply the required transcendence-degree bound.

## Why ecl-closed bases do not solve the problem

If one replaces `F` by its ecl-closure `C=ecl(F)`, then `c` is absorbed into
the base by definition.  The relative linear dimension of `c` over `C` is
zero, so the relative Schanuel inequality has no remaining one-dimensional
content to test.  This explains why the pregeometry of ecl and the BKW
relative theorem cannot by themselves exclude the nonlinear terminal case.

The arithmetic problem is instead to compare **field algebraicity** over `F`
with **ecl algebraicity** over `F`, while retaining the original Q-linear
direction.  That comparison is precisely what a fixed-fibre period/AJR
certificate would have to supply.

## Consequence for the route

The correct base for the terminal argument must remain the finitely generated
field `F`, not its ecl-closure.  Any construction that first closes the base
under ecl loses the defect it is supposed to contradict.

## Status

`PROVED BOUNDARY`: terminal points are ecl-algebraic, and ecl closure absorbs
their relative defect.

`OPEN`: a fixed-fibre arithmetic comparison distinguishing field algebraicity
from ecl algebraicity.
