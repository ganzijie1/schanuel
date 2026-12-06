# OpenAI's pi method and the logarithmic test problem

## 1. Status and scope

OpenAI's preprint *The irrationality exponent of pi is 2* proves the
eventual bound

```text
|pi - p/q| >= q^(-nu)  for every fixed nu>2 and all sufficiently large q.
```

The selected main statement has an accompanying Lean formalization. The
OpenAI repository nevertheless describes the collection as research material
at different stages of review, so the human-readable proof still has to be
audited as mathematics rather than accepted from the headline alone.

The method is relevant to Schanuel because it crosses the same boundary that
ordinary Ax-Schanuel does not cross: it turns functional interpolation into an
arithmetic assertion at specified numerical points.

## 2. Proof architecture

Assume, for contradiction, that a fixed `nu>2` admits arbitrarily large
approximations

```text
|pi-p_i/q_i| <= q_i^(-nu).
```

The proof then performs the following steps in this order.

1. Choose a dimension `m`, a number of period centres `K`, and separated
   weights before choosing the rational approximants.
2. Use the centres
   `c_ji=2*i*j*p_i/q_i`, which approximate the exact exponential periods
   `2*pi*i*j`.
3. Prove a centre-uniform, separated-weight jet interpolation theorem for
   polynomials in `Y,X_1,...,X_m` along
   `Y=1+t`, `X_i=c_ji+u_i+log(1+t)`.
4. Select a nonzero full-row-rank minor `Delta_H` of the jet matrix.
5. Clear denominators. After column and row scalings, the matrix lies over
   the Gaussian integers, so a nonzero determinant has modulus at least one.
   This gives the arithmetic lower bound.
6. Translate every row from the rational centre to the exact period. The
   columns become entire test functions
   `[u^a]P(exp(z),z+u)`.
7. Split determinant terms into two alternatives:
   - many rows have small transverse index `a`; repeated Taylor degrees
     within one `a)-group force a quadratic collision saving
     `-c sum_a n_a^2`;
   - many rows have large transverse index; each supplies a high power of
     the small approximation error.
8. Choose the finite dimension and weights so that either analytic upper
   bound is strictly below the arithmetic lower bound, then let the
   polynomial degree `H` tend to infinity.

The sharp threshold `2` arises from the full-simplex volume comparison.
The proof would be circular if the interpolation thresholds depended on the
centres before the approximants were selected; centre-uniformity is therefore
a structural part of the theorem, not a technical convenience.

## 3. Reusable ingredients

Four components are candidates for reuse in the Schanuel program.

### PI-1: Uniform jet generation

Weighted jets are generated at finitely many unknown future centres, with
weight thresholds independent of the centre locations. The proof uses a
curve inequality, persistent derivative ideals, separated weights, and the
residue obstruction to an algebraic identity `dX=dY/Y`.

### PI-2: Exact denominator ledger

The arithmetic lower bound records every column height, row rescaling, least
common multiple, and coefficient denominator. This is the part that a
pointwise transcendence proof cannot replace by a dimension count.

### PI-3: Collision rather than raw smallness

Low-order rows are not individually very small. Their determinant is small
because equal transverse indices force distinct Taylor degrees. The saving is
quadratic in group size.

### PI-4: Order of limits

Dimension, weights, centres, and approximation scales are fixed before the
auxiliary polynomial degree tends to infinity. Reversing this order would
invalidate the nonvanishing and error comparison.

## 4. Why this does not directly prove Schanuel

The pi argument has two arithmetic anchors:

```text
exp(2*pi*i*j)=1
```

and rational centres whose cleared jet matrices lie over `Z[i]`.

An arbitrary isolated point `z` on the exponential graph has neither a
known algebraic exponential value nor rational approximants whose exponential
coordinates have controlled height. Local nonsingularity supplies no
Gaussian-integer determinant. Thus the interpolation theorem can inform the
analytic half of `IPS`, but the arithmetic lower bound still requires a new
anchor.

## 5. Choice of preliminary problem

Both proposed warm-up statements are open:

- the irrationality of `pi+e`;
- the irrationality of `log(2)log(3)`.

The logarithmic product is the better test. It retains exact algebraic
anchors

```text
exp(log 2)=2,  exp(log 3)=3,
```

and Calegari-Dimitrov-Tang already prove irrationality and linear
independence for a family of nearby products

```text
log(1+1/m) log(1+1/n).
```

Their mechanism is arithmetic holonomy: holonomic generating functions,
controlled denominator growth, analytic continuation, and an Arakelov slope
bound. Their paper explicitly states that `log(2)log(3)` is not covered.

### TARGET AH23

Extend the arithmetic-holonomy construction to the rational parameters
corresponding to

```text
log 2 = log(1+1/1),
log 3 = log(1+1/(1/2)),
```

and prove that its conformal-capacity gain exceeds the complete denominator
slope after clearing the parameter `1/2`.

The required conclusion is the `Q`-linear independence of

```text
1, log 2, log 3, log 2 log 3.
```

This immediately implies the desired irrationality.

### BARRIER AH23-1

The published product theorem assumes integral parameters and a strong
closeness condition. Passing to `1/2` changes both the denominator type and
the analytic domain. It is invalid to invoke the theorem by formal
substitution; the denominator slope and conformal radius must be recomputed.

## 6. Target-parameter audit

### COMPUTATION AH23-2 (singularity geometry)

In the published construction, write

```text
a=2m+1,  b=2n+1.
```

The direct parameters for `log 2` and `log 3` are `m=1` and
`n=1/2`, hence `a=3`, `b=2`. The four extra singularities are the
images

```text
x=(a +/- sqrt(a^2-1))(b +/- sqrt(b^2-1)),
y=x^2/(x-1).
```

Numerically they are

```text
22.800174316354,
4.341961307377,
-1.139920278510,
-0.002215345221.
```

The proof for nearby integer parameters uses their closeness to force all
extra singularities either extremely close to zero or extremely far away.
That separation creates the large singularity-free domain needed by the
arithmetic-holonomy inequality. For `a=3,b=2`, two singularities remain at
moderate scale, one close to the base singularity `4` and one on the
negative real axis.

Therefore the direct extension in `AH23` is insufficient even after
denominator clearing.

### CANDIDATE AH23-3 (full modular symmetrization)

The published construction has already quotiented by the involution
`x -> x/(x-1)`, using `y=x^2/(x-1)`. In this coordinate the remaining
full anharmonic quotient is only cubic:

```text
u(x)=x^2(1-x)^2 / (256(1-x+x^2)^3)
    =y/(256(y-1)^3)=1/j(x).
```

This is invariant under the full anharmonic `S_3` action. At the four
singular points above it takes only two values:

```text
8.596433406731e-6,
4.544035665933e-4.
```

Thus the full quotient collapses the two reciprocal pairs and moves both
extra orbits into a small cusp neighbourhood. Moreover `1/j` has an
integral cusp expansion beginning `q-744q^2+...`, so this change of
coordinate is compatible with arithmetic denominator control.

The cubic map is branched over `0`, `1/1728`, and infinity. In particular,
`u(4)=u(-1/2)=1/1728`; the point `-1/2` has ramification index two. This is
compatible with the order-two local monodromy at `y=4`: a descended
order-two monodromy can become trivial after pullback at the ramified point.

### TARGET S3-DESCENT

Show that the 17-function differential module used in the logarithmic-product
argument can be descended or pushed through the degree-three map
`y -> y/(256(y-1)^3)`
while retaining an arithmetic-holonomy bound strictly smaller than its
resulting rank.

The obstruction is explicit. The functions are not individually
`S_3`-invariant. The published homogeneous operator has order four, so its
naive direct image has order twelve. Traces or norms may destroy the
functional independence that encodes the assumed period relation. A
successful argument must either prove genuine descent or recover the
factor-three cost, possibly by grouping conjugate jets and applying a
collision estimate analogous to the pi determinant proof.

## 7. Connection back to Schanuel

Success on `AH23` would not prove Schanuel, but it would produce a verified
instance of the missing arithmetic-fibre mechanism:

1. algebraic values of the exponential map provide the coefficient field;
2. a global differential system provides analytic continuation;
3. denominator growth provides an arithmetic determinant lower bound;
4. capacity or collision estimates provide the incompatible upper bound.

The Khovanskii-witness side of this transfer is now supplied by `QKC` in
`08-khovanskii-compression.md`. The remaining Schanuel task is to replace
the special algebraic anchors `2,3` by an arithmetic specialization theorem
for the resulting numerical simple system. This is exactly the role of
`IPS`.
