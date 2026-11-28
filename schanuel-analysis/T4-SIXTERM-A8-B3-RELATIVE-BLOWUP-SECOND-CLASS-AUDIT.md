# T4 six-term `A=8,b=3` relative-blow-up second-class audit

## 0. Verdict

A concrete codimension-two centre can be put through the optimized fibre,
and its blow-up can be computed exactly.  It does **not** create the missing
weight-three class.

Let

```text
P_(A,b)=-1-XY^4Z^7+X^-1-Y^-1+AZ+bYZ^2
```

and, over a sufficiently small open neighbourhood `U` of `(8,3)`, impose

```text
Y=-4,    Z=-3/4,
2187 X^2 - 48(1+A+3b)X + 64 = 0.                 (0.1)
```

This defines a degree-two finite etale multisection `C -> U` of the affine
surface family.  At the target its fibre is the two rational points

```text
q1=(8/81,-4,-3/4),    q2=(8/27,-4,-3/4).         (0.2)
```

If `pi: V~ -> V_U` is the blow-up along `C`, the smooth-centre blow-up
formula gives

```text
H_M^3(V~,Q(3))
 = H_M^3(V_U,Q(3)) + H_M^1(C,Q(2)).              (0.3)
```

On the target fibre the new summand is

```text
H_M^1(Q,Q(2)) + H_M^1(Q,Q(2)) = 0                (0.4)
```

rationally, since it is the Adams-weight-two part of `K_3(Q)` and Borel's
rank is `r_2(Q)=0`.  In particular, the explicit minimal exceptional
candidate

```text
eta_i = j_(i*) p_i^* {2}_2
```

is rationally closed but zero.  Its Bloch boundary is

```text
delta {2}_2 = (1-2) wedge 2 = (-1) wedge 2 = 0
```

after tensoring with `Q`, and the Bloch group of `Q` has rational rank zero.
It is therefore not independent of `{X,Y,Z}`, and its regulator and both
parameter derivatives vanish.

More generally, an exceptional class over a nonreal point can be nonzero on
the **blown-up** surface, but the exceptional summand is killed by `pi_*` and
is orthogonal, under the realization blow-up splitting, to the pullback of
the original holomorphic two-form.  It cannot provide a second regulator
column for the Mahler period on the original six-term surface.  A mixed
higher-Chow representative on a blow-up can still be useful, but only if its
nonexceptional pushforward is explicitly nonzero and independent.  No such
pushforward class is constructed here.

The prime-three semistable blow-up is even less capable of making a new
generic class: its centre is `(u,v,w,3)`.  After inverting `3` this ideal is
the unit ideal, so the blow-up is the identity on the characteristic-zero
generic fibre.  Its exceptional quadric controls the integral return, not a
second generic motivic owner.

```text
EXPLICIT_RELATIVE_CENTRE:                         YES
TARGET_CENTRE_FIBRE:                             TWO_Q_RATIONAL_POINTS
NEW_TARGET_WEIGHT3_MOTIVIC_RANK:                 ZERO
MINIMAL_EXCEPTIONAL_BLOCH_CANDIDATE:             ZERO_OVER_Q
EXCEPTIONAL_CLASS_DESCENDS_TO_ORIGINAL_SURFACE:  NO
MAHLER_REGULATOR_DERIVATIVE_FROM_EXCEPTIONAL_PART: ZERO
SECOND_RELATIVE_HIGHER_CHOW_CLASS:                NOT_CONSTRUCTED
SCHANUEL_PROVED:                                  FALSE
```

## 1. The explicit multisection

Put `Y=-4` and `Z=-3/4`.  Direct substitution gives

```text
64 X P_(A,b) =
2187 X^2 - 48(1+A+3b)X + 64.                    (1.1)
```

Thus (0.1) is literally contained in the six-term family, rather than an
abstract centre imported from a template.  Its discriminant is

```text
Delta_C = 2304 ((1+A+3b)^2-243).                 (1.2)
```

At `(A,b)=(8,3)`, `1+A+3b=18`, and

```text
F_(8,3)(X)=(81X-8)(27X-8),
Delta_C=432^2.
```

The `X`-derivative of `F` is respectively `-432` and `432` at the two
points.  After shrinking `U` away from (1.2), `C -> U` is finite etale of
degree two.  Both points lie in the torus, and `partial P/partial X` is
nonzero there, so the family is smooth along the centre.

This centre is useful because it makes the smallest relative blow-up proposal
fully testable.  It does not assert that this blow-up is canonical or forced
by the toric compactification.

## 2. Exhaustion of smooth relative blow-up centres

The total affine family has dimension four and the parameter base has
dimension two.  A smooth centre which dominates an open part of the base has
codimension at most two:

1. a codimension-one smooth centre is Cartier, and its blow-up is an
   isomorphism;
2. a codimension-two centre is generically finite over the base, as in
   (0.1); after shrinking and an etale base change it is a union of point
   sections;
3. a centre of codimension at least three has dimension below two and cannot
   dominate the base, so it does not create a normal function on a full
   neighbourhood of `(8,3)`.

For a smooth centre of codimension `c`, the motivic blow-up decomposition is

```text
M(Bl_C V) = M(V) + sum_(i=1)^(c-1) M(C)(i)[2i].
```

Applying `Hom(-,Q(3)[3])` and taking `c=2` gives exactly (0.3).  Fibrewise,
if `C_b` has residue fields `F_j`, the new part is

```text
direct_sum_j H_M^1(F_j,Q(2))
 = direct_sum_j K_3(F_j)^(2) tensor Q.            (2.1)
```

Its rank is `sum_j r_2(F_j)`.  Formula (0.4) follows because both fields in
(0.2) are `Q`.

## 3. Explicit exceptional candidate and boundary

Let `E_i=P^1_Q` be either exceptional curve, `p_i:E_i -> q_i`, and
`j_i:E_i -> V~_(8,3)`.  The exceptional map in the blow-up formula is

```text
beta |-> j_(i*) p_i^* beta,
beta in CH^2(Q,3)=H_M^1(Q,Q(2)).                 (3.1)
```

The smallest one-letter Bloch proposal compatible with the constants already
present in the project is `beta={2}_2`.  Its rational boundary vanishes
because `-1` is torsion.  Closure is not enough: Borel's theorem gives

```text
dim_Q CH^2(Q,3)_Q = r_2(Q)=0,
```

so `beta=0`, hence `eta_i=0`.  The same conclusion holds for every rational
exceptional candidate at either point, not only `{2}_2`.

The original coordinate symbol causes no new boundary here.  The values

```text
X=8/81 or 8/27,    Y=-4,    Z=-3/4
```

are all units at the centre.  Their pullbacks have exceptional order zero,
so the tame residue of `{X,Y,Z}` along each `E_i` is zero.

## 4. Pushforward, independence, and regulator derivative

The decomposition (0.3) is compatible with pullback and proper pushforward:

```text
pi^* xi = (xi,0),
pi_* (xi,eta) = xi.                              (4.1)
```

Consequently every exceptional-only class has zero pushforward to the
original surface.  At the target there is the stronger statement that the
exceptional rational group itself is zero.  Therefore the two proposed
`eta_i` cannot be independent of the coordinate class: they represent zero.

The same splitting holds for Deligne/Betti realizations.  Pullback of the
original holomorphic two-form belongs to the first summand, while an
exceptional regulator belongs to the centre-Tate summand.  Projection of the
latter to the original Gauss--Manin system is identically zero.  For the
explicit constant candidate `{2}_2` this is visible before projection:

```text
partial_A reg({2}_2)=partial_b reg({2}_2)=0.      (4.2)
```

Thus neither its value nor its first or second parameter derivatives can
supply the missing Mahler regulator direction.  For a nonconstant class on
a nontrivial multisection, its internal Borel regulator may vary, but its
projection to the original period system still vanishes and its pushforward
is still zero.

## 5. The arithmetic semistable blow-up

The verified prime-three local model blows up the closed ideal

```text
I=(u,v,w,3).
```

Over `Q_3`, the element `3` is invertible, hence `I[1/3]=(1)`.  The Rees
construction of the unit ideal is the identity blow-up.  The exceptional
quadric and its conic intersection therefore have empty generic fibre.  They
can alter the integral log-syntomic lattice and finite-place height, but they
cannot define a second characteristic-zero class.

## 6. What remains open

This audit rules out the minimal and, fibrewise, the entire exceptional-only
sector of smooth relative blow-ups.  It does **not** rule out a cycle which is
represented on a blow-up but has a nonzero nonexceptional component.  Such a
proposal must provide a chain `Gamma` with all four properties:

1. `partial Gamma=0` including horizontal, toric, and exceptional faces;
2. `pi_* Gamma` is nonzero in `H_M^3(V_(8,3),Q(3))`;
3. `pi_* Gamma` is independent of `{X,Y,Z}`;
4. its regulator derivative has a nonzero projection to the certified
   two-parameter Gauss--Manin/Mahler sector.

The Boolean partial-sum complex already shows that merely resolving its
horizontal incidences and adding exceptional corrections cannot work: its
middle cohomology is zero before the blow-up.  A viable mixed cycle must use
new functions or auxiliary curves and must survive pushforward.

## 7. Literature boundary

The decomposition used above is the smooth blow-up triangle plus the
projective-bundle formula in Voevodsky's category of motives; see
[Voevodsky, *Triangulated categories of motives over a field*](https://www.math.ias.edu/Voevodsky/files/files-original/Dropbox/Published_papers/Motives/Collection/s5.pdf).
Borel's rank theorem supplies the vanishing of the rational `K_3(Q)`
summand.  Doran--Kerr construct genuine toric motivic classes only under
explicit geometric hypotheses and compute their regulators; their result
does not turn an arbitrary exceptional divisor into a second class:
[Doran--Kerr, *Algebraic K-theory of toric hypersurfaces*](https://arxiv.org/abs/0809.4669).

## 8. Reproducibility

Run

```text
python computations/check_t4_sixterm_a8_b3_relative_blowup_second_class.py
```

The checker reconstructs the multisection directly from `P`, factors its
target fibre, verifies the etale derivatives and torus-unit conditions,
computes the blow-up cohomological index shift, checks the rational Bloch
boundary of `{2}_2`, applies the exact Borel rank, and verifies the
pushforward/regulator projections.

