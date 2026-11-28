# A structured Apery-Hadamard construction and its scaling obstruction

The structured ramified logarithms admit a direct coefficient-limit
construction that makes a hypothetical rational value of
`log(2)log(3)` visible in a new G-function.  It avoids the failed full
Moebius copy of `FG-c`.  Its first version, however, has an unavoidable
coordinate-scale cost; a simple Schur-type argument rules out removing that
cost entirely.

## 1. Coefficient limits at the regular point infinity

For the degree-`d` structured functions `F_d,G_d`, take

```text
T_b(w)=w/(1-bw),
A_b(w)=1/(1-bw).
```

The pole `r=1/b` of `T_b` maps to old infinity.  Define

```text
U_b(w)=A_b(w) F_d(T_b(w)),
V_b(w)=A_b(w) G_d(T_b(w)).
```

If every true singularity `s` satisfies

```text
|s/(1+bs)| > 1/b,
```

then `F_d(T_b(w))` and `G_d(T_b(w))` are holomorphic on a disc strictly
larger than `|w|<1/b`.  Since their values at `w=1/b` are `log 2` and
`log 3`, coefficient extraction gives

```text
[w^n]U_b / b^n -> log 2,
[w^n]V_b / b^n -> log 3
```

at an exponential rate.  For real positive `b`, the displayed geometric
condition is equivalent to

```text
Re(s) < -1/(2b).
```

The existing structured family has every singularity in `Re(s)<=-1/3`, so
the integer choice `b=2` works for every tested degree.

## 2. The conditional overconvergent G-function

Let `star` denote coefficientwise Hadamard product and suppose
`c=log(2)log(3)` is rational.  Then

```text
P_b(w)=U_b star V_b - c/(1-b^2 w)
```

has rational coefficients.  The first Hadamard singularity, at `w=1/b^2`,
is exactly cancelled because the two coefficient ratios tend to the two
logarithms.  The remaining coefficients are exponentially smaller than
`b^(2n)`, so `P_b` is overconvergent through that point.

Integer Moebius substitution and multiplication by `A_b` preserve the upper
denominator types `1/d` of the two logarithms.  Coefficientwise multiplication
therefore gives `P_b` upper type `2/d`.  For `d=5`, direct exact arithmetic
through 550 coefficients gives `log D_N/N=0.399588...`, and at
`n=5p`, for `p=101,103,107,109`, the coefficient product has exact
`p`-adic denominator order two with residue

```text
p^2 u_(5p)v_(5p) = 2 (mod p).
```

Thus the predicted exponent `2/d=0.4` is sharp (the general upper-bound proof
still needs to be written in full).  This is a genuine conditional new function, not the
four-dimensional identity `FG-c`.

For `d=5,b=2`, the cancelled singularity and the first possible remaining
Hadamard singularity have moduli

```text
cancelled:       1/4             =0.250000000000...
next possible:  (1/2)*0.5234308 =0.261715416654...
ratio:                            1.046861666615...
```

The next point comes from the far negative root of `Q_5`.  Degrees `2` through
`12` all admit `b=2`, but the relative gap decreases from about `1.1547` at
`d=2` to `1.0179` at `d=12`.  Thus higher ramification lowers arithmetic cost
while simultaneously squeezing the overconvergence annulus.

## 3. Why the zero-scale-cost choice `b=1` is impossible

One might try to redesign the integer polynomial `A(z)` so that all roots of

```text
Q(z)=A(z)-2z^d,
P(z)=A(z)-z^d,
A(z)
```

lie in `Re(z)<-1/2`.  Then `b=1` would put the coefficient-limit point at
`w=1`, avoiding the scale loss.  This cannot happen, already for `Q` and `A`.

Apply `w=z/(1+z)` and clear `(1-w)^d`.  Write the transformed polynomial of
`Q` as `Q_tilde(w)` and let `q_d` be its leading coefficient.  Since
`A=Q+2z^d`,

```text
A_tilde(w)=Q_tilde(w)+2w^d,
```

so its leading coefficient is `q_d+2`.  The half-plane condition
`Re(z)<-1/2` is exactly `|w|>1`.  Both transformed polynomials have constant
term one.  If all their roots were strictly outside the unit circle, the
product-of-roots formula would force

```text
|q_d|<1  and  |q_d+2|<1.
```

The two open unit discs centered at `0` and `-2` are disjoint (their closures
only touch at `-1`).  The two strict inequalities are impossible.

Hence an integral coefficient-limit construction of this form must pay a
nontrivial scale.  For the present family the smallest feasible integer is
`b=2`.  Any successful holonomy implementation must show that the low type
`2/d` and a sufficiently large independent comparison module outweigh both
the `1/4` coordinate scale and the narrow overconvergence gap.

The companion script `computations/structured_apery_hadamard.py` reproduces
the singularity-gap table.

## 4. A balanced sparse family with closed coefficient limits

There is a cleaner family that maximizes the transformed root gap subject to
the leading-coefficient balance.  Put

```text
N=2^(d-1),
Q_d(z)=(1+2z)^d-Nz^d,
X_d(z)=Nz^d/Q_d(z).
```

Then `X_d(infinity)=1`, so the two connection values remain `log 2` and
`log 3`.  In the coordinate

```text
w=z/(1+2z),       z=w/(1-2w),
```

the functions become exactly

```text
F_d(w)=-log(1-Nw^d),
G_d(w)=log(1+Nw^d)-log(1-Nw^d).
```

At `w=1/2`, one has `Nw^d=1/2`, hence the desired two logarithms.  With
`K(w)=1/(1-2w)`, write

```text
[w^n] K F_d = 2^n a_floor(n/d),
[w^n] K G_d = 2^n b_floor(n/d),

a_m=sum_(1<=k<=m) 1/(k 2^k),
b_m=sum_(1<=k<=m, k odd) 2/(k 2^k).
```

Thus `a_m -> log 2` and `b_m -> log 3` with no asymptotic theorem needed.
If `c=log(2)log(3)` is rational, the normalized unlikely series is

```text
R_d(x)=sum_(n>=0) (a_floor(n/d)b_floor(n/d)-c)x^n.
```

It has rational coefficients and radius `2^(1/d)`.  Equivalently,

```text
R_d(x)=(1+x+...+x^(d-1)) S(x^d),
S(y)=sum_(m>=0)(a_m b_m-c)y^m,
```

where `S` has radius two.

There is an important arithmetic distinction between the native and normalized
coordinates.  Before replacing `w` by `x/4`, the conditional Hadamard series
has coefficients

```text
4^n(a_floor(n/d)b_floor(n/d)-c),
```

so its non-fixed-prime denominator type is exactly `2/d`, but its radius is
`2^(1/d)/4<1`.  Dividing the variable by four removes the coefficient factor
`4^n` and enlarges the radius, but exposes the powers of two in the partial
sums.  The normalized common-denominator rate is

```text
(2+2 log 2)/d,
```

not merely `2/d`.  At `d=5,N=550`, exact computation gives
`log D_N/N=0.6705457...`, approaching `0.6772588...`.  This fixed-prime cost
is the arithmetic form of the coordinate-scale obstruction; normalization is
not free.

The corresponding fixed-variable pure functions are

```text
A(y)=sum a_m y^m = -log(1-y/2)/(1-y),
B(y)=sum b_m y^m = log((1+y/2)/(1-y/2))/(1-y),
C(y)=sum a_m b_m y^m,
S(y)=C(y)-c/(1-y).
```

The hypothetical rationality of `c` makes `S` a rational-coefficient branch
that extends across `y=1`, while `A`, `B`, and `C` generically retain that
singularity.  Ignoring the additional fixed-prime powers (an optimistic lower
cost), the four-function lcm filtration is

```text
(0,1,1,2),       tau=11/8.
```

The actual adelic cost is larger because `a_m` and `b_m` contain powers of
two.  Therefore every negative conclusion below that already follows from
the optimistic `11/8` remains valid a fortiori.

This is a particularly explicit version of the CDT unlikely-function
mechanism.  Its analytic surface has the fixed singular set
`{1,2,-2,infinity}`, with the conditional branch extending through `1`.

## 5. The ordinary univalent four-function bound still cannot contradict

Using the optimistic lcm-only threshold, non-certified full-domain FEM for
`C minus {1,2,-2}` increases under
refinement as follows:

```text
epsilon  outer radius     R         log R-11/8
0.070       20          3.4863       -0.1262
0.045       30          3.6547       -0.0790
0.030       45          3.7692       -0.0481
0.022       60          3.8223       -0.0341
0.016       80          3.8762       -0.0201
```

The limiting sign relative to the mere applicability threshold
`exp(11/8)=3.9551...` is not certified.  More importantly, the univalent
rank bound could contradict four independent functions only if

```text
log R/(log R-11/8) < 4,
```

equivalently `log R>11/6`, or `R>6.2547...`.  Omitting just the pair
`{1,-2}` gives the rigorous Hempel/Agard upper bound

```text
R <= 5.97242114332721...,     log R=1.7871523968... < 11/6.
```

Therefore the ordinary univalent four-function route is impossible.  Any use
of the balanced sparse family must exploit the finer local-leaf fact that the
conditional function `S` crosses `y=1` while the pure functions do not.  That
is now the precise remaining CDT-style problem; neither more ramification nor
a better full-domain radius can repair the basic univalent inequality.

The companion script `computations/sparse_apery_hadamard.py` verifies the
closed coefficient identities and the exact denominator witnesses.

## 6. The rational kernel does not create stacky overconvergence

There is a further structural limitation.  The kernel

```text
K(w)=1/(1-2w)
```

has only a pole at its artificial connection point.  Consequently
`K F_d`, `K G_d`, and their generic Hadamard product are already meromorphic
there.  The hypothetical rationality of `c` cancels that pole and makes the
conditional combination holomorphic, but the basic CDT holonomy hypotheses
allow meromorphic pullbacks from the outset.  Cancelling an allowed pole does
not enlarge the meromorphic continuation surface in the way that cancelling
a branch singularity does.

This also explains why simply deleting `y=1` from the puncture set does not
turn the preceding radius calculation into an irrationality proof.  The pure
functions `A`, `B`, and `C` are meromorphic at `y=1`; only their residues or
regular parts change.  The value relation remains invisible to the standard
meromorphic rank bound.

The published CDT construction uses algebraic square-root kernels.  Their
conditional Hadamard combination cancels nontrivial local monodromy, producing
a genuinely new holomorphic leaf through what was otherwise a branch
singularity.  A viable structured replacement must therefore use a kernel
with all three properties:

1. nontrivial local monodromy at the artificial connection point;
2. rational coefficients with a low adelic denominator rate;
3. transformed true singularities far enough away to leave a quantitative
   holonomy margin after the Hadamard product.

Integral algebraic kernels such as central-binomial square roots supply the
first two properties, but their nearest singularity is typically at a scaled
point such as `1/4`, reintroducing a severe conformal-size cost.  Optimizing
this algebraic-kernel tradeoff is the next concrete problem; the rational
kernel construction is an exact arithmetic model and a useful no-go boundary,
not yet a proof mechanism.
