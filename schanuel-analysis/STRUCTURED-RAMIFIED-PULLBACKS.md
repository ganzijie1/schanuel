# Structured ramified pullbacks with a positive full-domain numerical budget

A degree-`d` family simultaneously cancels the first `d-1` Taylor moments and
collapses one full set of `d` potential singularities to two distinct points.
For degrees 4 and 5, Liouville finite-element computations retain a positive
budget after every puncture is imposed.  The arithmetic statement is exact;
the analytic positivity is currently numerical and requires certification.

## 1. The family

For `d>=2`, define

```text
A_d(z)=(1+z)^(d-1)*(1+3z),
Q_d(z)=A_d(z)-2z^d,
X_d(z)=z^d/Q_d(z).
```

Then `X_d(0)=0`, `X_d(infinity)=1`, and

```text
F_d(z)=log(1+X_d(z))=log(A_d(z)-z^d)-log Q_d(z),
G_d(z)=log(1+2X_d(z))=log A_d(z)-log Q_d(z).
```

At infinity these tend to `log 2` and `log 3`.  If their product were rational,
`F_dG_d-log(2)log(3)` would be a rational-coefficient G-function vanishing at
infinity.

The polynomial `A_d` has only the two distinct roots

```text
-1, -1/3,
```

with `-1` repeated `d-1` times.  The genuine finite singularity set is therefore
the union of the roots of `Q_d`, the roots of `A_d-z^d`, and these two points:
at most `2d+2` distinct punctures instead of the generic `3d`.

## 2. Exact denominator filtration

Since `Q_d`, `A_d-z^d`, and `A_d` have identical coefficients below degree
`d`, both logarithms begin in degree `d`:

```text
F_d(z)=z^d+O(z^(d+1)),
G_d(z)=2z^d+O(z^(d+1)).
```

Their coefficients have the form `T_n/n`, where `T_n` is an integral
exponential power sum and

```text
T_1=...=T_(d-1)=0.
```

Fermat reduction gives `T_(kp)=T_k (mod p)` away from finitely many primes.
The general moment-cancellation lemma therefore gives denominator exponent at
most `1/d`.  It is exact: at `n=dp`, multiplication by `p` reduces the two
logarithm coefficients respectively to their leading coefficients `1` and `2`
modulo `p`.

For the product, the coefficient at `dp+d` has one surviving denominator
factor `p`, with residue

```text
p*[z^(dp+d)](F_dG_d)=4 (mod p),
```

and the coefficient at `2dp` has two, with residue

```text
p^2*[z^(2dp)](F_dG_d)=2 (mod p).
```

Splitting primes at `N/d` and `N/(2d)` gives the matching upper bound.  Thus
the exact filtration is

```text
(0,1/d,1/d,3/(2d)),
tau_d=37/(32d).
```

This is a strict theorem for every fixed `d`; it does not rely on finite
denominator experiments.

## 3. The cubic member

For `d=3`,

```text
Q_3=z^3+7z^2+5z+1,
A_3-z^3=2z^3+7z^2+5z+1,
A_3=(1+z)^2(1+3z).
```

This is exactly the discriminant-zero candidate `(c_1,c_2)=(5,7)` found in
the cubic search.  It has eight distinct finite punctures and
`tau_3=37/96`.  Across six truncation/mesh choices, the full-domain FEM margin
decreased from about `+0.103` to `+0.017`; the sign remained positive but the
small final margin is not reliable enough for certification.

## 4. Higher-degree full-domain screening

Coarse full-domain computations for the structured family gave

```text
d   punctures   approximate R   log(R)-tau_d
3       8          1.50             +0.021
4      10          1.42             +0.063
5      12          1.39             +0.097
6      14          1.25             +0.027
7      16          1.23             +0.042
```

Adaptive far-field refinements, which keep fine elements near zero and every
puncture but coarsen in the slowly varying outer cusp, produced

```text
d=4: margin +0.056 to +0.064,
d=5: margin +0.072 to +0.114.
```

The `d=5` member currently has the best stable numerical budget.  Unlike the
quadratic family, its positive sign survived both smaller cusp circles and
larger outer radii.

## 5. What remains to make this usable

The CDT positivity hypothesis requires an actual holomorphic disc map, or a
rigorous lower bound on the full universal-cover conformal radius.  The FEM
calculation uses leading cusp asymptotics on truncated boundaries and has no
certified error interval.  Before the candidate can enter a proof, one needs
one of:

1. a validated Liouville solver with interval residual and barrier functions;
2. certified accessory parameters for the `(2d+3)`-punctured sphere (including
   the affine-chart puncture at infinity);
3. an explicit multivalent disc map avoiding all punctures with derivative
   greater than `exp(37/(32d))`.

Even certified positivity would only make the fine holonomy inequality
available.  A second step must still convert the rational connection constant
into a new independent branch or an asymptotically significant second-fiber
vanishing filtration; a constant shift alone remains invisible to the rank
bounds.

## 6. First attempt to create the extra branch

Assume `c=log(2)log(3)` is rational and put `H=F_dG_d-c`.  For an integer
Moebius map

```text
T(z)=A*z/(1+B*z),
```

the function `H(T(z))` still has rational coefficients.  Binomial
transformation does not increase its denominator exponent beyond `3/(2d)`.
If `T^(-1)` introduces a puncture outside the original set, monodromy at that
puncture proves that `H(T(z))` is `Q(z)`-independent of
`1,F_d,G_d,F_dG_d`.  The five-dimensional type then has cost

```text
tau_d^(5)=32/(25d).
```

For `d=5`, a search over `|A|,|B|<=12` selected

```text
T(z)=-z/(1+3z),
```

which sends the common puncture `-1/3` to infinity and leaves 21 distinct
finite punctures in the union.  Its two-puncture tests have ample positive
margin.  The full-domain FEM result, however, changes sign under refinement:

```text
epsilon  outer radius   log(R)-32/125
0.070       32             +0.0058
0.050       36             +0.0009
0.035       42             -0.0096
0.025       50             -0.0668
0.018       58             -0.0956
```

Thus this most natural fifth-branch construction is numerically ruled out.
The positive four-dimensional budget remains useful, but a successful use of
the connection zero must add less singular geometry than a full Moebius copy
of `H`.

## 7. Correction: infinity is regular and must not be counted as a cusp

The first full-domain screens above used a large outer cusp boundary in the
original `z` coordinate.  This adds infinity as if it were a singularity.  It
is not: `F_d` and `G_d` are holomorphic at infinity, with values `log 2` and
`log 3`.  The actual analytic surface is

```text
P^1 minus the 2d+2 finite singularities,
```

not `C` minus those singularities with one further puncture at infinity.

To put the correct surface into the affine form required by a holomorphic
disc map, compose with an integer Moebius coordinate change that sends a true
singularity to infinity.  For `d=5`, the best of the two common rational
singularities is

```text
T(z)=-z/(1+3z),       T(infinity)=-1/3.
```

The pole `z=-1/3` maps to old infinity and is removable.  The old singularity
`-1/3` moves to new infinity, leaving eleven finite punctures.  Integer
binomial transformation preserves rational Taylor coefficients and the upper
denominator filtration, while `|T'(0)|=1` preserves the conformal-size
normalization.

Early non-certified FEM refinements gave

```text
coordinate                         finite punctures     R          log R-tau_5
T(z)=-z/(1+z)   (send -1 out)            11          1.32784        +0.05230
T(z)=-z/(1+3z)  (send -1/3 out)          11          1.54066        +0.20096
```

These two values cannot both approximate the exact answer: the coordinate
changes have derivative absolute value one at zero and describe the same
pointed punctured sphere, so the exact universal-cover radius is invariant.
Adding the coordinate that sends the rational singularity `-1/2` to infinity
made the inconsistency larger (about `1.30`).  In the `T(z)=-z/(1+z)` chart,
where all finite punctures lie inside radius `1.30`, refinements through an
outer radius of `75` and more than `111,000` vertices decrease the estimate to
about `1.28677`.  The former `1.54066` value must therefore be treated as an
outer-cusp truncation artifact, not positive evidence.

Two simple routes to an explicit certificate were also tested and fail:

1. Start with an exact two-puncture modular-lambda covering and shrink the
   disc before any of the other punctures is hit.  Exhausting all 66 base
   pairs in the corrected coordinate gives maximal derivative about `0.74201`, below
   `exp(37/160)=1.26017`.
2. Enclose every transformed puncture in one axis-aligned ellipse and use the
   explicit Joukowski covering of its exterior.  Optimizing the ellipse gives
   derivative only about `0.88272`.

## 8. Conditional residue lift at the removable point

There is a fifth branch that uses the putative relation without adding any
finite puncture.  In the corrected coordinate, let `a=-1/3` be the removable
point mapping to old infinity and assume `c=log(2)log(3) in Q`.  Then

```text
P(z)=integral_0^z (F(t)G(t)-c)/(t-a) dt
```

has rational coefficients and extends across `a`, because its numerator
vanishes there.  Moreover `1,F,G,FG,P` are `Q(z)`-linearly independent: if
`P=A+BF+CG+DFG`, coefficient comparison after differentiation would force the
rational function `D` to satisfy `D'=1/(z-a)`, which is impossible by residues.

This solves the former conceptual problem that a constant shift does not add a
branch.  It does not yet solve the numerical problem.  The refined CDT type is

```text
b-rates = (0,1/d,1/d,3/(2d),3/(2d)),
e-vector = (0,0,0,0,1),
tau(d)=32/(25d)+9/25.
```

For `d=5`, `tau=77/125=0.616`, already far beyond every numerical radius
estimate.  About seventy independent one-integration branches of the same
principal type would be needed just to recover positivity.  The full de Rham
filtration improves this to 46 functions of cost `0.417832...`, but a rank
contradiction would still require a univalent radius above `1.532833`; stable
FEM refinements are near `1.29`.  Full details are in
`LOGARITHMIC-RESIDUE-LIFT.md` and `DE-RHAM-AMPLIFICATION.md`.

The large corrected FEM value therefore depends on navigating between the
punctures; it cannot be certified by a single two-puncture subcover or one
convex obstacle.

Finally, even a certified four-dimensional radius does not by itself use the
assumption `log(2)log(3) in Q`.  The CDT proof for nearby logarithms instead
turns a hypothetical value relation into a rational-coefficient,
overconvergent Hadamard-product G-function and compares it with an independent
pure module.  Reproducing that mechanism for `(log 2, log 3)`, rather than
adding a complete Moebius copy of `H`, is the remaining arithmetic task.  The
literal CDT specialization `(a,b)=(3,2)` has now been checked separately and
is analytically impossible even under optimistic arithmetic assumptions; see
`CDT-APERY-HADAMARD-TARGET-NOGO.md`.

The companion script `computations/structured_pullback_family.py` verifies the
exact coefficient recurrences, prime congruences, finite denominator rates,
and pairwise conformal-radius screens.
The script `computations/structured_pullback_fem.py` reproduces the
non-certified full-domain screens, with optional `--mobius-a` and
`--mobius-b` parameters for the fifth-branch experiment.

## 8. Further explicit-certificate screens

The corrected `d=5` threshold is

```text
exp(37/160)=1.2601742436...
```

Three additional elementary certificate families were screened.

1. Real polynomials `f(z)=sum_(r=1)^D a_r z^r` were optimized under the
   correct root condition that every zero of `f(z)-p_i` lie outside the unit
   disc.  The best stable degree-six candidate had derivative about `0.3021`;
   boundary-distance optimization without the root condition was rejected
   because its boundary curve can wind around a puncture.
2. Nested exponential maps were built recursively from
   `f=p(1-exp(g))`.  Each level omits one forbidden value exactly and replaces
   all others by their complete logarithmic preimage lattices.  A beam screen
   through six levels reached at most about `0.81` in the tested truncations.
   The reproducible candidate screen is
   `computations/nested_exponential_radius_screen.py`.
3. For the monic polynomial with all eleven finite punctures as roots, the
   largest critical value has modulus about `4.50e10`, whereas `|P(0)|=1/4`.
   Hence the connected polynomial-lemniscate exterior containing zero does
   not exist at the critical level; this naive lemniscate certificate is
   unusable.

These are numerical no-go screens, not universal impossibility theorems.  They
do show that the `+0.20096` FEM margin comes from genuinely multiply connected
navigation and is not reproduced by the simplest polynomial, iterated
one-puncture, or all-roots lemniscate subdomains.

As of 21 November 2026, the new preprint on
`log(1+1/N)log(1+2/N)` explicitly states that its `N=1` case
`log 2 log 3` remains open.  Its unconditional/conditional ranges therefore
do not supersede this target.
