# An anisotropic one-center terminal block for the high-envelope branch

## 1. Two independent source degrees

Let

```text
a=dim X,       d=dim C,                                    (1.1)
```

for the additive projection `X` and scalar cone `C` of note 227.  Since
`C` is the scalar saturation of `X`,

```text
d in {a,a+1}.                                               (1.2)
```

Use additive degree `U` and Laurent-toric degree `V` on

```text
E_R(W)=C x G_m^m.                                           (1.3)
```

The source Hilbert function satisfies

```text
dim B_(U,V) asymp U^d V^m.                                 (1.4)
```

Impose one-center radial vanishing

```text
R^qP|_W=0,       0<=q<T.                                   (1.5)
```

### THEOREM 1.1 -- ANISOTROPIC RANK BOUND

The codimension of the kernel of (1.5) is at most

```text
C_W T sum_(i=0)^a (U+T)^i V^(m-1-i).                       (1.6)
```

### Proof

The `q`-th radial derivative has additive degree at most `U+q` and toric
degree at most `V`.  Apply the mixed Hilbert bound (2.3) of note 182 and
sum over `q<T`. QED.

## 2. Strict high-envelope parameter regions

Write

```text
T=Ux,       x->infinity,       omega->infinity slowly.      (2.1)
```

### THEOREM 2.1 -- ONE-CENTER SURPLUS

Assume `d>=2`.

1. If `d=a+1`, take

   ```text
   V=U^gamma,       gamma>0,
   x=V/omega.                                             (2.2)
   ```

2. If `d=a`, then the high-envelope condition forces `a=d>=2`.  Take

   ```text
   V=U^gamma,       gamma>1/(a+1),
   x=V/(U^(1/(a+1)) omega).                                (2.3)
   ```

In both cases the ratio of (1.6) to (1.4) tends to zero, while

```text
T/U=x ->infinity,       T/V ->infinity.                    (2.4)
```

### Proof

Since `T>>U`, the top mixed-Hilbert term `i=a` dominates.  In case 1 its
ratio to the source is

```text
T T^a V^(m-1-a)/(U^(a+1)V^m)
 =(x/V)^(a+1)=omega^(-(a+1)).                              (2.5)
```

All lower terms contain additional negative powers of `U`.  In case 2 the
top ratio is

```text
T T^a V^(m-1-a)/(U^aV^m)
 =U(x/V)^(a+1)=omega^(-(a+1)).                             (2.6)
```

Again lower terms are smaller.  The inequalities in (2.4) follow directly
from (2.2)--(2.3). QED.

The scalar trajectory functions have polynomial degree `O(U)` and
exponential type `O(V)`.  A zero of order at least `T` therefore gives the
baseline disk gain

```text
T log(T/V)-O(T+U log(T/V)),                                 (2.7)
```

which is positive of order `T log U` in both regimes.

### THEOREM 2.2 -- ABUNDANT-FIBRE SUBREGIME

For either high-envelope case, make the more restrictive choice

```text
V=U^gamma,       gamma>a/(a+1),
x=V/(U^(a/(a+1)) omega).                                  (2.8)
```

Then the conclusions of Theorem 2.1 hold and, writing

```text
R_(U,V)=(U+1)(2V+1)^m,                                    (2.9)
```

the global jet codimension `c_(U,V,T)` satisfies

```text
c_(U,V,T)/R_(U,V)=O_W(omega^(-(a+1))).                    (2.10)
```

Moreover

```text
T/V=U^(1/(a+1))/omega ->infinity.                          (2.11)
```

### Proof

The dominant term in (1.6) is `T^(a+1)V^(m-1-a)`.  Substitution of
`T=Ux` and (2.8) gives

```text
T^(a+1)V^(m-1-a)=U V^m/omega^(a+1),                        (2.12)
```

which is (2.10).  Its ratio to the source `U^dV^m` is
`O(U^(1-d)omega^(-(a+1)))`, tending to zero because `d>=2`.
The assertions `T/U->infinity` and (2.11) follow from
`gamma>a/(a+1)`. QED.

## 3. Algebraic closed-point specialization

Let `K_(U,V,T)` be the nonzero kernel in Theorem 2.1, formed over `K_0`.
A nonzero class in the envelope coordinate ring cannot have all radial
derivatives vanish identically on `W`, by the definition
`I(E_R(W))=I_R(infinity)`.  Hence the generic restriction of
`K_(U,V,T)` to radial trajectories through `W` has a nonzero terminal
image after finitely many further derivatives.

Choose a nonzero maximal minor of this terminal image.  Its entries are
regular functions on a dense open subset of `W`, all defined over a number
field.  There is therefore a closed algebraic point

```text
w in W(Qbar)                                                (3.1)
```

outside its zero divisor and all chart denominators.

### LEMMA 3.1 -- BOUNDED-HEIGHT AVOIDANCE

The point `w` can be chosen, for every `(U,V,T)`, with absolute logarithmic
height bounded by a constant depending only on a fixed projective model of
`W`, not on `(U,V,T)`.

### Proof

Fix a finite Noether normalization from the projective closure of `W` to
`P^(m-1)`.  On the dense base torus, torsion points are Zariski dense and
have height zero.  Choose a torsion point outside the norm to the base of
the terminal-minor divisor, the branch divisor, and the fixed chart
boundary.  Any point in its finite fibre is algebraic and avoids the
specified divisors.  Functorial height inequalities for a fixed finite
morphism bound its height uniformly in terms of the base height, hence by
`O_W(1)`. QED.

Although the number fields of the points may grow, all product-formula
heights are normalized by field degree.  At least one complex embedding has
local projective and boundary height no larger than the global average, so
the analytic trajectory constants can also be chosen uniformly after
passing among the conjugates.

### THEOREM 3.2 -- ALGEBRAIC TERMINAL BLOCK

At such a point `w`, one can choose a quotient basis
`P_1,...,P_r` of the nonzero trajectory image and derivative orders
`S_1,...,S_r` satisfying

```text
T<=S_i<R_(U,V):=(U+1)(2V+1)^m,                              (3.2)
```

such that

```text
Delta_w=det((R^(S_i)P_j)(w)) !=0.                            (3.3)
```

is an algebraic number.  Every column trajectory has a zero of order at
least `T` at the same algebraic center.

### Proof

On a fixed radial trajectory, every `(U,V)` section is a linear combination
of

```text
u^b exp((nu dot x)u),       0<=b<=U, |nu_i|<=V.             (3.4)
```

This space has dimension at most `R_(U,V)`, and its first `R_(U,V)` Taylor
rows separate it by the confluent exponential Vandermonde theorem.  Generic
nonzero rank therefore supplies a minor using rows below `R_(U,V)`; rows
below `T` vanish by (1.5).  The choice of `w` preserves that minor, and
evaluation of algebraic differential operators on algebraic sections at an
algebraic point is algebraic. QED.

This avoids the field-of-definition obstruction in (3.2) of note 227.  It
does not require the algebraic point `w` itself to lie on the exponential
graph; the analytic function used is the radial trajectory through `w`,
and only one center is used.

## 4. Why a block, rather than one coefficient

A single divided Taylor coefficient retains a factorial height of order
`S log S`, as in note 189.  A sufficiently large and filtration-compatible
version of the determinant (3.3) would permit simultaneous saturation of
the factorial and frequency discriminant by the radial Wronskian mechanism
of note 176.  The all-arity normal determinant itself has no residual
divisor after note 228.

### THEOREM 4.1 -- TERMINAL IMAGE ABUNDANCE

In the abundant-fibre regime of Theorem 2.2, after base change to the
generic point of `W`, the image of `K_(U,V,T)` in the trajectory coefficient
space has rank

```text
r>=R_(U,V)-c_(U,V,T)
 =(1-o(1))R_(U,V).                                         (4.1)
```

### Proof

At the generic counterexample point the additive coordinates are
`Q`-linearly independent.  Hence the functions (3.4), for all displayed
`b,nu`, are linearly independent and the restriction map from the source
to the generic trajectory has rank `R_(U,V)`.

Let `B` be the source, `K` the global jet kernel, and `Z` the kernel of this
generic trajectory restriction.  Linear algebra over `K_0(W)` gives

```text
dim image(K)>=dim K-dim Z
 >=(dim B-c_(U,V,T))-(dim B-R_(U,V)),                       (4.2)
```

which is (4.1).  The last asymptotic is Theorem 2.2. QED.

Thus the terminal image cannot collapse to one exceptional quotient.  Its
complement in the full radial Wronskian space has relative rank `o(1)`.
What is not yet proved is that the corresponding integral image lattice is
saturated with sufficiently small Plucker height.

### TARGET 4.2 -- SATURATED TERMINAL-BLOCK HEIGHT

Replace (3.3) by its primitive determinant in the saturated radial image
lattice and prove

```text
h(Delta_w^prim)
 =o(sum_i S_i log(S_i/V))                                   (4.3)
```

uniformly in either parameter regime of Theorem 2.1.

It is enough to establish that the normalized determinant slope consists
only of:

```text
O(U+V) source slope,
O((U+V)log(U+V)) divided-power content,
the fixed divisor Delta_(theta_R),
and the vanishing kernel-rank ratio omega^(-(a+1)).          (4.4)
```

Indeed all these are negligible relative to (2.7), after summing over the
same terminal rank.  Using Theorem 4.1, the product formula is applied to
the full nonzero algebraic determinant (3.3), so no maximum slope of one
exceptional first-survival quotient is required.  The missing input is the
integral saturation/height assertion, not terminal rank.

Proving Target 4.2 would eliminate every high-envelope branch.  The minimal
direction branch remains governed by notes 221--222 in rank two and by the
all-arity terminal pairing for `m>=3`.

### STATUS UPDATE

Notes 237--239 proposed a closure of this target, but note 271 retracts it:
the partial terminal Hasse minor retains row-dependent factorial/Smith
content.  Directional polarization controls the unitriangular part but not
this diagonal arithmetic factor.  Target 4.2 therefore remains open.
