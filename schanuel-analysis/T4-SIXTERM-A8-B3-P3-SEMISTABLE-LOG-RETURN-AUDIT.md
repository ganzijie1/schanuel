# T4 six-term `A=8,b=3`, prime-three semistable/log-return audit

## 0. Verdict

At the unique torus node of the special fibre, the completed local equation is
not merely inferred from the discriminant.  Hensel lifting the logarithmic
critical equations gives a unique critical section over `Z_3`; its critical
value is

```text
c = 3^2 epsilon,       epsilon in Z_3^x,       epsilon = 2 mod 3.
```

The Hessian is unimodular.  The formal Morse lemma (valid because `2` is a
unit) therefore gives

```text
R[[u,v,w]] / (u v + alpha w^2 + 3^2 epsilon),
R = Z_3,   alpha in R^x,   alpha = 2 mod 3.
```

Here changes of `epsilon` and `alpha` by unit squares are harmless.  This is
an exact formal equation after a formal etale coordinate change, not an
assertion that the original Laurent polynomial is literally quadratic.

Blowing up the closed point `(u,v,w,3)` gives a regular strict semistable
model.  Its special fibre consists of the resolved old component and one
smooth exceptional quadric, both with multiplicity one, meeting transversely
along a smooth conic.  The local monodromy is the square of ordinary A1
Picard--Lefschetz monodromy.  Since the vanishing-cycle reflection has order
two in relative dimension two, the pullback monodromy is the identity and
the semistable nilpotent operator is `N=0` on this local vanishing summand.
It is therefore incorrect here to write a nonzero `N=2 N_0`.

The coordinate functions `X,Y,Z` remain units on the whole local blow-up.
Thus `{X,Y,Z}` extends as a local log-Milnor symbol and has zero residue on
both new components and their intersection.  This closes the *local motivic
unramifiedness* gate at the node.  It does not by itself construct the global
integral weight-three log-syntomic regulator or identify its lattice with the
complex/Gauss--Manin period lattice.

## 1. Critical section and formal Morse equation

Write the six term values as in the node audit.  At the special point

```text
(X,Y,Z) = (2,1,2) mod 3
```

the logarithmic Hessian is

```text
H = [1 2 2; 2 1 2; 2 2 0] mod 3,       det(H)=2 mod 3.
```

Consequently the three logarithmic derivative equations have a unique
solution in the residue disc by multivariate Hensel.  Successive lifts modulo
`3^n` give, for example,

```text
mod 27:  (X,Y,Z)=(17,10,26),  c=18,
mod 81:  (X,Y,Z)=(71,64,26),  c=72,
mod 243: (X,Y,Z)=(152,145,107), c=234.
```

Thus `v_3(c)=2` and `c/9=2 mod 3`.  Translation by this critical section
removes the linear terms.  Since the quadratic Hessian is unimodular and two
is invertible, the complete local formal Morse lemma removes every term of
degree at least three.  The isotropic ternary quadratic form over `F_3` is a
hyperbolic plane plus a line, and the determinant fixes the last unit class;
one may write it as

```text
u v + alpha w^2,       alpha=2 mod 3.
```

This proves the displayed completed local equation.  It also independently
explains the discriminant contact two: the transverse smoothing coordinate
is `c=9 epsilon`, not `3` times a unit.

## 2. Explicit blow-up model

Blow up the maximal ideal `(u,v,w,3)`.  In the `u`-chart put

```text
v=u v1,  w=u w1,  3=u pi1.
```

The strict transform is

```text
v1 + alpha w1^2 + epsilon pi1^2 = 0,
```

and the special divisor is `u pi1=0`.  Hence this chart is regular and the
two components `u=0` and `pi1=0` cross normally.  The `v`- and `w`-charts are
the analogous quadratic charts.  In the `3`-chart the strict transform is

```text
u1 v1 + alpha w1^2 + epsilon = 0,
```

which is smooth because `epsilon` is a unit.  Globally over the exceptional
projective space the exceptional component is the smooth quadric

```text
E: U V + alpha W^2 + epsilon Pi^2 = 0 in P^3_F3.
```

The strict transform `S~` of the old special fibre is its minimal resolution
near the A1 point.  The intersection is the smooth conic

```text
E intersect S~: Pi=0,  U V + alpha W^2=0.
```

Both `E` and `S~` occur with multiplicity one because `3=u pi1` in a crossing
chart.  This is a strict semistable formal model over `Z_3`.

After the unramified quadratic extension which splits the unit
`-epsilon/alpha` (it is `2 mod 3`), the equation factors in the standard
threefold-node form.  Choosing either ruling of the split exceptional quadric
gives a small simultaneous resolution.  This optional choice is not needed
for the blow-up semistable model and must not be treated as canonical.

## 3. Monodromy bookkeeping

Let `t` denote a transverse smoothing coordinate for the A1 family.  Locally

```text
t = 3^2 times a unit.
```

A loop in the arithmetic parameter therefore maps to two loops around
`t=0`.  The ordinary surface-node Picard--Lefschetz operator `T0` is a
reflection: it acts by `-1` on the vanishing class and satisfies `T0^2=1`.
Accordingly

```text
T_arithmetic = T0^2 = 1,
N = log(T_arithmetic) = 0
```

on the local vanishing summand.  The exceptional geometry in the nonminimal
two-component blow-up model does not create a new nonzero monodromy operator.
Its weight-spectral contributions cancel accordingly.  A claim that contact
multiplicity two simply produces a nonzero doubled nilpotent applies to a
unipotent transvection, not to this even-dimensional A1 reflection.

## 4. Coordinate symbol and the remaining integral gate

At the centre, `X=2`, `Y=1`, and `Z=2` modulo three.  In the completed local
ring each is a unit of the form its Teichmueller lift times `1+(u,v,w,3)`.
Pullback to the blow-up preserves invertibility.  Therefore

```text
ord_D(X)=ord_D(Y)=ord_D(Z)=0
```

for `D=E`, `S~`, and their conic intersection, and every Milnor tame boundary
of `{X,Y,Z}` created by this resolution is zero.  The class consequently
defines a local section of the logarithmic Milnor `K_3` sheaf and its local
`dlog X wedge dlog Y wedge dlog Z` has no new logarithmic pole.

What is now closed:

```text
P3_FORMAL_A1_EQUATION: PROVED
P3_STRICT_SEMISTABLE_BLOWUP: EXPLICIT
P3_LOCAL_MONODROMY: TRIVIAL AFTER DOUBLE CONTACT
P3_COORDINATE_SYMBOL_LOCAL_LOG_EXTENSION: YES
P3_NEW_TAME_RESIDUES: ZERO
```

What is not closed:

```text
GLOBAL_REGULAR_LOG_MODEL_INCLUDING_TORIC_BOUNDARY: NOT_CONSTRUCTED
INTEGRAL_WEIGHT3_SYNTOMIC_SYMBOL_AT_p=r=3: NOT_CONSTRUCTED
FROBENIUS/NYGAARD_AND_HYODO--KATO_LATTICE_COMPARISON: NOT_COMPUTED
GLOBAL_PERIOD_TO_SYNTOMIC_REGULATOR_IDENTIFICATION: NOT_PROVED
SECOND_INDEPENDENT_MOTIVIC_CLASS: NOT_DEFINED
RANK2_ALL_PLACE_HEIGHT: NOT_SUPPLIED
```

The range `p=r=3` is specifically important: the usual small-weight integral
Fontaine--Messing shortcut is unavailable.  One needs an explicit integral
log-syntomic/prismatic construction, including torsion control and comparison
with the chosen Gauss--Manin lattice.  Abstract semistable reduction and zero
tame residues do not supply those data.

## 5. Reproducibility

Run

```text
python computations/check_t4_sixterm_a8_b3_p3_semistable_log_return.py
```

The checker verifies the Hensel lifts, exact valuation and leading unit of the
critical value, Hessian quadratic class, regular blow-up charts, smooth
exceptional quadric/conic, multiplicity-one crossing, the order-two
Picard--Lefschetz bookkeeping, and zero coordinate-symbol valuations.

