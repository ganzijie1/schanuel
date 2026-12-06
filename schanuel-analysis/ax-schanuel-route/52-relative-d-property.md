# Modular zero estimates and the relative D-property

## 1. What the modular method can now contribute

The radial derivation from note 51,

```text
R=sum_i x_i(partial_(x_i)+y_i partial_(y_i)),
```

is defined over `Q`.  It therefore removes the coefficient-field obstruction
which prevented the direct use of the scalar field
`sum_i c_i D_i` in note 46.

Binyamini--Salant's 2026 global version of Nesterenko's zero estimate applies
to a number-field polynomial vector field and, under an arithmetic
`D`-property, controls the number and smallness of zeros of an arithmetic
polynomial along a compact piece of a trajectory.  This is the closest
available modular-form mechanism to the radial construction.

It does **not** by itself prove `RADIAL-ANCHOR`.  The exact reason is given
below.

## 2. Direct single-trajectory use fails

The analytic flow of `R` is

```text
x_i(s)=exp(s)x_i(0),
y_i(s)=y_i(0) exp(x_i(0)(exp(s)-1)).
```

Hence every orbit preserves the projective additive direction `[x]`.  If
`m>1`, the orbit through `(c,exp(c))` is contained in the complex linear cone

```text
c_j x_i-c_i x_j=0  (1<=i,j<=m).
```

Thus it is not Zariski dense over `C`, even when no such cone is defined over
the arithmetic coefficient field.  This violates the geometric hypothesis
of the global single-trajectory theorem.  The `T`-flat perturbation in note
51 restores analytic nonvanishing, but it is not an integral curve of `R`, so
it cannot repair this hypothesis.

### BARRIER SINGLE-RADIAL-D

The Nesterenko/Binyamini--Salant theorem cannot be applied directly to the
scalar radial orbit in arity greater than one.  Any successful import must be
relative to the positive-dimensional family of radial orbits starting on
`W`.

## 3. Classification of radial differential obstructions

Work in

```text
A=K[x_1,...,x_m,y_1^+-,...,y_m^+-]
```

in characteristic zero.  Let `P` be an `R`-stable prime and put
`p=P intersect K[x]`.

### LEMMA 3.1

1. `p` is homogeneous.
2. Put `F=Frac(K[x]/p)` and let `E=sum_i x_i partial_(x_i)`.  If the extension
   of `P` to `F[y^+-]` is nonzero, then there are a nonzero
   `q in Z^m` and `b in F^*` such that

   ```text
   E(b)/b=-q dot x.
   ```

3. Such an equality forces `q dot x=0` in `F`; then `E(b)=0` and `b` is a
   degree-zero rational function on the projectivization of `V(p)`.

### Proof

The contraction is stable under `E`; an `E`-stable prime in a polynomial
ring is homogeneous.

For the second assertion choose, in the extended differential prime, a
nonzero Laurent polynomial

```text
Q=sum_(u in S) a_u y^u
```

with minimal support.  Fix `u_0 in S`.  Subtract from `R(Q)` the multiple

```text
(E(a_(u_0))/a_(u_0)+u_0 dot x)Q.
```

The `u_0` coefficient vanishes.  Minimality forces the whole difference to
vanish.  Comparing any other coefficient and taking
`q=u-u_0`, `b=a_u/a_(u_0)` gives the displayed logarithmic-derivative
identity.

To prove the last assertion, specialize at a generic `x` of the homogeneous
variety and set `B(t)=b(tx)`.  The identity gives

```text
d log B(t)/dt=-q dot x.
```

Therefore

```text
B(t)=B(1) exp(-(t-1)q dot x).
```

The left side is rational in `t`; the right side is rational only if
`q dot x=0`.  Then `E(b)=0`.  QED.

Consequently every proper radial differential obstruction has at least one
of the following forms:

```text
(a) a homogeneous additive relation cutting the projective x-direction;
(b) an integral linear relation q dot x=0, together with a nontrivial
    Laurent relation whose exponent differences lie in the lattice
    {q:q dot x=0} and whose coefficient ratios are degree-zero functions
    of [x].
```

This is the radial analogue of the invariant-variety classification behind
Nesterenko's `D`-property.

## 4. The log-product radial saturation is dense

Assume, for contradiction, that

```text
a=log(2)log(3)
```

is algebraic and nonzero, and consider

```text
W_a: y_1=2, y_2=3, x_1 x_2=a.
```

Let `Sat_R(W_a)` be the Zariski closure of the union of all local `R`-orbits
meeting `W_a`.

### THEOREM 4.1

```text
Sat_R(W_a)=G_a^2 x G_m^2.
```

### Proof

If the saturation were proper, its nonzero ideal would be `R`-stable.  In
characteristic zero its minimal primes are `R`-stable.  Since `W_a` is
irreducible and lies in the finite union of the corresponding components,
one such component contains `W_a`; its prime is contained in `I(W_a)`.
Lemma 3.1 supplies an obstruction of type (a) or (b).

No nonzero homogeneous polynomial in `x_1,x_2` vanishes on
`x_1x_2=a`: substituting `x_1=s,x_2=a/s` separates its homogeneous
monomials as distinct Laurent powers of `s`.

Likewise, an identity

```text
q_1 s+q_2 a/s=0
```

for every `s` forces `q_1=q_2=0`, contradicting the nonzero `q` required in
type (b).  Hence neither obstruction exists.  QED.

This density theorem is stronger than density of any one radial orbit and
uses exactly the positive-dimensional relative support already present in
the anchor matrix.

## 5. The precise modular-form target

### TARGET RELATIVE-D-PROPERTY

Let `R` be a number-field polynomial vector field and `W` an arithmetic
subvariety whose `R`-saturation is Zariski dense.  Prove a bounded-degree
relative zero estimate for

```text
P, RP, ..., R^(T-1)P
```

restricted to the finite endomorphism packet `[k]W`, `1<=k<=N`.  If the
anchored linear system has the identity as a base point, the estimate must
produce either

1. a proper `R`-stable subvariety containing `W` (or one of its relevant
   dilation images), or
2. the same Hilbert-function lower bound on the restriction rank as in the
   radial dimension ledger of note 51.

For `W_a`, alternative 1 is excluded by Theorem 4.1.  Alternative 2 would
contradict the fixed-margin kernel choice and prove `LOGPRODUCT-RADIAL-ANCHOR`.

## 6. Decision

Modular forms are useful here through their **proof technology**, not through
a direct modular parametrization of `e`, `pi+e`, or `log(2)log(3)`:

```text
Ramanujan/Nesterenko D-property
       -> global arithmetic zero estimates
       -> required relative D-property for radial orbit families
       -> radial anchor separation.
```

The new task is narrower than a general relative Fischler theorem because it
uses only one derivation, and Theorem 4.1 removes its invariant-variety
alternative in the log-product test case.  The remaining unproved step is a
relative, finite-degree version of the Nesterenko induction converting a
base-point certificate into an invariant differential ideal.
