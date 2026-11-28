# The dimension-two essential core

## 1. Shape of a minimal counterexample

Let `y_1,y_2` be rationally linearly independent and write

```text
K=Q(y_1,y_2,exp(y_1),exp(y_2)).
```

If the dimension-two case of Schanuel fails, then

```text
trdeg_Q K <= 1.
```

It cannot be zero.  At least one `y_i` is nonzero; if `y_i` were algebraic,
Hermite--Lindemann would make `exp(y_i)` transcendental, while if `y_i` is
transcendental then `Q(y_i)` already has transcendence degree one.  Therefore

```text
trdeg_Q K=1,
delta(y_1,y_2)=-1.
```

For every nonzero integer pair `(a,b)`, rational linear independence gives

```text
u=a y_1+b y_2 != 0.
```

The one-dimensional Schanuel theorem (again Hermite--Lindemann) gives

```text
trdeg_Q Q(u,exp(u)) >= 1.
```

Since this field is contained in `K`, equality holds.  Thus no rational
one-dimensional projection carries a negative predimension; the defect first
appears only for the full two-dimensional span.  Every dimension-two
counterexample is consequently essential in Kirby's sense and belongs to
`ecl(emptyset)^2`.

## 2. Algebraic-curve formulation

Let

```text
z=(y_1,y_2,exp(y_1),exp(y_2)) in Ga^2 x Gm^2
```

and let `V=Loc_Q(z)` be its irreducible algebraic locus over `Q`.  The preceding
calculation gives

```text
dim V=1.
```

The analytic exponential graph

```text
Gamma_exp={(x_1,x_2,e^x_1,e^x_2)}
```

has complex dimension two in the four-dimensional ambient group.  The point
`z` lies in the intersection `V(C) intersect Gamma_exp`.

Because `z` is exponentially algebraic, after adjoining finitely many
auxiliary variables it is a nonsingular isolated solution of a square
Khovanskii system.  This is the isolation statement supplied by Kirby's
reduction.  It must not be confused with transversality, or even with
set-theoretic isolation, of `V(C) intersect Gamma_exp` in the original four
coordinates.  Neither follows formally from `dim V=1` and rational linear
independence.

Ax--Schanuel controls positive-dimensional analytic families subject to the
appropriate functional-rank hypotheses.  It does not by itself turn the
augmented Khovanskii isolation into an arithmetic lower bound at the specified
complex zero.  That last passage is the obstruction retained below.

## 3. The `log(2),log(3)` specialization

For

```text
y_1=log(2), y_2=log(3),
```

the multiplicative coordinates are the rational point `(2,3)`.  A failure of
Schanuel would therefore be exactly a nonzero polynomial

```text
P(log(2),log(3))=0
```

and an algebraic curve in the additive plane through `(log(2),log(3))`.
The Khovanskii presentation is already depth one:

```text
exp(X_1)-2=0,
exp(X_2)-3=0,
```

whose Jacobian is `diag(2,3)` and is nonsingular.  Hence any proposed
arithmetic Khovanskii separation theorem must handle this example with no
appeal to nested exponentials or a degenerate Jacobian.

The common-kernel construction in `MULTILOG-COMMON-KERNEL.md` converts each
fixed polynomial relation `P` into a rational overconvergent G-function, but
its denominator type grows linearly with `deg(P)` while the first-mode gap
does not.  The dimension-two core therefore isolates the remaining issue as
an all-degree amplification problem.

## 4. A precise dimension-two target

It is enough to prove the following statement.

### Certified arithmetic isolated-intersection principle, `CAIIP(2)`

There do not exist the following finite data:

1. rationally linearly independent `y_1,y_2`;
2. an irreducible curve
   `V=Loc_Q(y_1,y_2,e^y_1,e^y_2)` in `Ga^2 x Gm^2`;
3. finitely many auxiliary complex variables `y_3,...,y_N` and exponential
   polynomials `f_1,...,f_N` over `Q` such that

```text
f_1(y)=...=f_N(y)=0,
det(Df_i/DX_j)(y) != 0.
```

Exponential polynomials may first be flattened, by adding variables, so that
every nested exponential is represented by a new coordinate.  The determinant
condition is the finite Khovanskii certificate; no transversality of `V` with
the unaugmented exponential graph is assumed.

`CAIIP(2)` is equivalent to the two-dimensional Schanuel conjecture.  Indeed,
a counterexample has `dim V=1` by Section 1, is essential, and hence has the
required certificate by Kirby's theorem.  Conversely, the displayed data
already give a rank-two tuple of transcendence degree one and therefore a
Schanuel counterexample.  Its value as a research target is that the remaining
quantifiers are finite:

1. one algebraic curve over `Q`;
2. one finite nonsingular Khovanskii certificate;
3. absence of a rational linear degeneracy in the two primary coordinates;
4. one required arithmetic lower bound at the certified point.

Roy's criterion supplies a quantitative route to `CAIIP(2)`: exclude its
auxiliary grid polynomials using the fixed Khovanskii certificate.  Arithmetic
holonomy supplies another: turn the defining polynomial of `V` into a
conditional overconvergent function with an all-degree filtration whose
analytic gain dominates its denominator type.

## 5. Relation to broader conjectures

This formulation is an exponential analogue of an unlikely-intersection
problem, but invoking Zilber--Pink or the generalized period conjecture does
not prove it: the required exponential/period statement is itself of
Schanuel strength.  Likewise, the four exponentials conjecture is a necessary
pressure test but is strictly weaker than `CAIIP(2)`.

The next genuine advance must therefore be quantitative, not terminological:
either a separation bound for the isolated Khovanskii point or an all-degree
holonomy amplification on the curve `V`.
