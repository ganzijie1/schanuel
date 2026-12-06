# 725. Kummer propagation is Schanuel-strength and the G-function lift gap

The finite root count in Note 723 is correct, but its input `KGC(d)` is not
an independently weak arithmetic lemma.  This note measures its strength and
replaces it by a more structural specialization problem.

## 1. `KGC` already proves the first unknown logarithm case

Put

```text
x = log 2,    y = log 3.
```

Baker's theorem gives the required rational linear independence, but it does
not give algebraic independence.  Suppose instead that

```text
P(x,y)=0,       P in Qbar[X,Y],       P != 0,
```

and choose such a relation with positive minimal `Y`-degree `d`.  View
`P(x,T)` as a polynomial over `Qbar(x)`.  A `KGC(d)` comparison for the
Kummer motive of `3` which fixes `x` and the coefficients would propagate
the selected branch to

```text
P(x,y+2 pi i k)=0,       0<=k<=d.
```

The arguments are distinct.  Root counting makes `P(x,T)` the zero
polynomial.  Every coefficient in `Qbar[X]` then vanishes at `x`.  But
`x=log 2` is transcendental by Hermite--Lindemann, so evaluation at `x` is
injective on `Qbar[X]`; all coefficients, and hence `P`, would be zero.

Hence a uniform `KGC` theorem already implies the algebraic independence of
`log 2` and `log 3`.  It is a finite reformulation of the missing
fixed-fibre transcendence, not a theorem presently supplied by ordinary
Kummer theory.

## 2. Why the known 1-motive period theorem stops earlier

For a 1-motive, Huber--Wuestholz classify all **linear** relations among
1-periods.  This contains Baker-type logarithmic linear independence.  A
polynomial relation among logarithms is a linear relation among monomials in
periods, hence among periods of tensor powers.  Tensor powers of a Kummer
1-motive are no longer controlled by the abelian category of 1-motives alone.

The 2025 p-adic depth-two theorem of Mohajer--Sebbar does not change this
boundary.  In its Definition 4.5, depth counts the number of summands
appearing through short exact sequences in a formal **linear pairing**.  Its
main theorems identify linear relations among the resulting p-adic periods.
Depth two is not polynomial degree two and does not turn a product such as
`log 2 log 3` into a covered 1-period.

This agrees with Bertolin's motivic calculation: the generalized period
conjecture for toric 1-motives is equivalent to Schanuel's conjecture.  Passing
from the linear 1-period theorem to the tensor-generated period algebra is
exactly the conjectural step.

## 3. A common-point G-function model

Define

```text
f_1(z)=log(1+z),
f_2(z)=log(1+2z).
```

Both are G-functions with algebraic Taylor coefficients at zero, and

```text
f_1(1)=log 2,      f_2(1)=log 3.
```

They satisfy an algebraic first-order differential system after adjoining
the constant function:

```text
f_1'(z)=1/(1+z),       f_2'(z)=2/(1+2z).
```

Their functional algebraic independence is elementary.  Continuation around
`z=-1` translates `f_1` by `2 pi i` and fixes `f_2`; continuation around
`z=-1/2` translates `f_2` and fixes `f_1`.  If a polynomial relation over
`C(z)` existed, all of its independent integer translates would also vanish.
Finite differences, or the two-variable grid lemma already Lean-checked in
this repository, force the polynomial to be zero.

Thus the functional side that Ax--Schanuel is designed to control is already
complete in this test case.

## 4. The exact missing specialization theorem

The required implication is

```text
algebraic relation among f_1(1),f_2(1)
       =>
algebraic relation among f_1(z),f_2(z) over Qbar(z).       (GLP)
```

Call this logarithmic G-lifting principle `GLP`.  Functional independence
plus `GLP` proves that `log 2,log 3` are algebraically independent.

There are close theorems in other categories, but none applies here:

1. Siegel--Shidlovsky/Beukers supplies value-to-function lifting for
   E-functions.  The logarithm series is a G-function, not an E-function:
   writing its coefficient in E-normalization introduces `(n-1)!`, which
   violates the E-function growth condition.
2. Papanikolas proves the analogous tensor-period statement for
   Anderson--Drinfeld motives using a Frobenius-semilinear difference
   equation and an ABP lifting criterion.  There is no characteristic-zero
   Frobenius operator on these logarithm G-functions.
3. Mahler value-lifting theorems require a finite Mahler system.  A
   non-rational D-finite logarithm is not a Mahler function; iterating
   `z -> z^m` also creates an unbounded set of branch points rather than a
   finite system.
4. General G-function value theory provides representations and arithmetic
   denominator estimates, but not `GLP`.  Such a theorem for the two
   functions above would already solve the first open logarithmic
   algebraic-independence case.

## 5. Replacement for the Kummer target

The productive Ax--Schanuel route is therefore not to assume branch
propagation directly.  It is to seek an arithmetic specialization theorem
for the logarithmic G-variation with enough extra structure to imitate the
ABP criterion:

```text
(a) an algebraic differential module for the logarithmic variation;
(b) a tensor-compatible arithmetic lattice at all finite places;
(c) a lifting theorem for a relation at one regular algebraic point;
(d) monodromy/Ax--Schanuel exclusion of the lifted functional relation.
```

Conditions (a) and (d) are available.  Denominator estimates give only part
of (b).  Condition (c) is the genuine missing arithmetic theorem.  Unlike
`KGC`, this formulation identifies the mechanism present in successful
E-function, Mahler, and positive-characteristic proofs and absent here.

## Primary sources

- Huber--Wuestholz, *Transcendence and linear relations of 1-periods*:
  https://arxiv.org/abs/1805.10104
- Mohajer--Sebbar, *P-adic Period Conjectures for 1-motives*:
  https://arxiv.org/abs/2507.15020
- Bertolin et al., generalized periods and Schanuel for toric 1-motives:
  https://arxiv.org/abs/2010.15170
- Gao--Klingler, Ax--Schanuel for mixed Hodge variations:
  https://arxiv.org/abs/2101.10938
- Papanikolas, Tannakian duality and Carlitz logarithms:
  https://arxiv.org/abs/math/0506078
- Fischler--Rivoal, values of G-functions:
  https://arxiv.org/abs/1103.6022

## Status

- `THEOREM`: `KGC` for the two-logarithm packet implies algebraic
  independence of `log 2,log 3`.
- `THEOREM`: the two logarithm G-functions are functionally algebraically
  independent by independent monodromy translations.
- `BARRIER`: known complex and p-adic 1-motive period theorems classify
  linear relations, not the tensor-period algebra needed here.
- `TARGET`: prove `GLP`, or a strictly tailored tensor-compatible
  specialization theorem implying it.
