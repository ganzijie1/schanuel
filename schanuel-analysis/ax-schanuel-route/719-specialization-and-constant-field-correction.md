# 719. Specialization and constant-field correction

Notes 711--713 conflated three different objects:

1. the universal algebraic exponential graph, where `b_i,z_i` are coordinates;
2. a differential field with a chosen derivation and its own constant field;
3. the selected complex fibre `z_i=exp(b_i)`, possibly with algebraic `z_i`.

They cannot be interchanged.

## Collapse at an algebraic exponential fibre

Let `F/Qbar` contain `b` and an algebraic nonzero `z`, with the selected
complex identity `z=exp(b)`.  In `Omega_(F/Qbar)`, one has `dz=0`.
Consequently, imposing `dz-z db=0` implies `db=0`.

For `b_1=log 2,b_2=log 3`, the quotient called `Omega_exp` in Note 713 kills
both logarithmic directions.  It cannot have rank two and cannot feed an Ax
contradiction.  This is not a coordinate defect: the numerical exponential
identity is analytic data not represented by the algebraic field extension
after `z` has become a base constant.

## What Ax's theorem returns

For a differential field `(F,D)` with `C=Const(D)`, Ax's theorem assumes
`D y_i=D z_i/z_i` and low transcendence degree over `C`.  Its additive
conclusion is

```text
sum m_i y_i in C,
```

not necessarily in `Qbar`.  `Q`-linear independence of the values `D y_i`
does not justify replacing `C` by `Qbar`.  Note 712 omitted this control.

## Corrected interface

A viable AFT statement needs every arrow below:

```text
universal exponential graph
        -> differential family with controlled Const(D)
        -> branch-labelled arithmetic specialization
        -> selected numerical fibre.
```

It must prove the exponential differential equations before specialization,
identify the constant field, preserve the needed rank, and carry a nonzero
arithmetic value through a faithful return square.  Note 717 checks only
finite matrix compatibility after these data are supplied; it constructs none
of the arrows.

The previous assertion that the integrable terminal branch was closed is
withdrawn.  The remaining step is a specialization theorem with constant-field
control.  The `log 2,log 3` collapse is a mandatory regression test for every
future proposal.

## Source

Ax's differential theorem is quoted in the UIC lecture notes, Theorem 2.2;
it explicitly works over the constant field of the chosen derivation:
<https://homepages.math.uic.edu/~marker/msri/ax.pdf>.
