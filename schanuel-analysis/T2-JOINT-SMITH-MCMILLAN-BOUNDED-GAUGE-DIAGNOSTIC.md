# T2 joint Smith--McMillan bounded-gauge diagnostic

Date: 2026-11-25

## Scope

This note independently diagnoses the calibrated ten-dimensional joint-bulk
step after either exact first shear

```text
G_c(e)=I+c e^2 H3,       c=-1/12 or -1/24.
```

It asks what can be ruled out without replacing the shifted difference
conjugacy by its linearization.  It proves a no-go for rational gauges whose
gauge and inverse are bounded at infinity.  It does **not** prove Moser
irreducibility against polynomially growing gauges.

## Exact local minor data

For both branches the complete rational back-substitution has

```text
B_c(e)=e^2 A2+c+e A1+c+O(1),
max entry degree=2,       rank(A2,c)=2.                 (1)
```

The first assertion gives degree at most `2k` for every `k`-minor.  Since
`A2,c` has rank two, some entry has degree two and some `2 x 2` minor has
leading coefficient equal to a nonzero minor of `A2,c`.  Consequently the
maximum degrees of the one- and two-minors are exactly

```text
delta_1=2,       delta_2=4.                            (2)
```

Equivalently, the two largest local Smith--McMillan exponents at infinity
are both `2`.  The already verified determinant has degree zero, so all ten
local exponents sum to zero.  Thus the two positive directions are balanced
by negative directions; the determinant alone cannot see the obstruction.

## Strict bounded-rational no-go

Let `R(e)` be rational and suppose both `R(e)` and `R(e)^(-1)` have finite,
invertible limits at infinity.  Then the shifted factors
`R(e-2)^(-1)` and `R(e)` are units over the local ring at infinity.
Left and right multiplication by such units preserves every determinantal
valuation.  Therefore (2) is unchanged for

```text
R(e-2)^(-1) B_c(e) R(e).
```

In particular no such biproper rational gauge can lower the maximum Laurent
order below two.  Any successful second reduction must be genuinely
singular at infinity: a polynomial/Laurent shear, a non-biproper rational
gauge, or a factorial/Gamma-type frame.

## Determinant and conditioning ledger

Because `H3^2=0`, the first shear and its shifted inverse are exact:

```text
G_c(e)^(-1)=I-c e^2 H3,       det G_c(e)=1.             (3)
```

For nonzero `c`, the largest singular value of `I+c e^2 H3` is
`Theta(e^2)` and its smallest singular value is `Theta(e^-2)` on the
nontrivial two-dimensional shear plane.  Hence

```text
||G_c(e)||=Theta(e^2),
||G_c(e)^(-1)||=Theta(e^2),
kappa_2(G_c(e))=Theta(e^4).                            (4)
```

Thus even the proved first reduction already spends a fourth-power
condition scale.  Exterior-square induction can square the relevant norm
loss again; no uniform all-`B` endpoint estimate follows from this local
reduction.

## Moser boundary

The dense linear homological systems are compatible (ranks `56=56` and
`57=57`), but this is only the tangent equation.  Exact shifted inversion
contains quadratic terms such as `X B_c X`.  The local indices (2) are not
invariant under polynomially growing unimodular gauges, so they do not give
a general Moser-irreducibility certificate.  No exact second shear is
constructed here.

```text
exact first/second determinantal degrees:       (2,4)
largest two local Smith--McMillan exponents:    (2,2)
bounded rational second reduction:              impossible
polynomial/non-biproper second reduction:       open
general Moser irreducibility:                   not proved
exact second shifted gauge:                     not constructed
sectorial frame, caps, all-B endpoint:           open
```

The lightweight checker is
`computations/t2_joint_smith_mcmillan_bounded_gauge.py`.
