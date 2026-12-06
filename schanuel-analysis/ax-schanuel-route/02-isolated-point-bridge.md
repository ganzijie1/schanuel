# The isolated-point arithmetic bridge

## 1. Exact countable core

### TARGET CORE-SP

For every finite tuple `a in ecl^C(emptyset)`,

```text
delta(a) = trdeg_Q Q(a,exp(a)) - ldim_Q(a) >= 0.
```

### REDUCTION 1.1

`CORE-SP` is equivalent to Schanuel's conjecture for `C_exp`.

### Proof

Schanuel immediately implies `CORE-SP`. Conversely, if Schanuel fails,
choose a counterexample of minimal arity and replace it by a rational-linear
basis. Lemma 5.2 makes this an essential counterexample, and Kirby's theorem
puts it in `ecl^C(emptyset)`. This contradicts `CORE-SP`. QED.

This is a genuine narrowing: an assertion about all complex tuples is reduced
to a countable, parameter-free exponential-algebraic core. It is not yet an
effective enumeration, because deciding and comparing closed exponential
terms already contains hard transcendence questions.

## 2. Geometric refinement of the core

Theorem 4.1 gives more than membership in the core. A minimal counterexample
`a` also satisfies

```text
germ_(a,exp(a))(
  Zcl_Qbar(a,exp(a)) intersect Gamma_n
) = {(a,exp(a))}.
```

Thus it is enough to prove `CORE-SP` for core points that are isolated in
their own `Qbar`-Zariski locus. This couples two different structures:

- the Khovanskii witness is parameter-free but may use closed exponential
  terms and auxiliary variables;
- the isolated algebraic locus has numerical `Qbar` coefficients but need
  not have a nonsingular square presentation.

The two descriptions need not be coupled in order to obtain a numerical
simple system. The compression theorem below works directly with the
Khovanskii witness.

### THEOREM QKC (Khovanskii compression)

Let `a` be `Q`-linearly independent and suppose every coordinate lies in
`ecl^C(emptyset)`. There is a `Q`-linearly independent tuple `c` such that:

1. `c` is a simple isolated zero of a square exponential-polynomial system
   with numerical `Q` coefficients;
2. `delta(c)<=delta(a)`;
3. the original tuple `a` is recovered by rational linear combinations of
   `c`.

This is Theorem 1.1 of `08-khovanskii-compression.md`. Its key point is that
the auxiliary columns of the nonsingular exponential Jacobian give enough
ordinary algebraic equations to bound the auxiliary relative transcendence
degree. Thus a negative defect cannot be erased.

## 3. Remaining simple-zero target

The following statement now finishes Schanuel without an additional
coefficient-extraction hypothesis.

### TARGET IPS (isolated-point specialization)

Let

```text
P_1,...,P_m in Qbar[X_1,...,X_m,Y_1^{+-1},...,Y_m^{+-1}]
```

and let `c in C^m` be a `Q`-linearly independent solution of

```text
P_i(c,exp(c))=0,
det((D_j P_i)(c,exp(c))) != 0.
```

Then

```text
trdeg_Q Q(c,exp(c)) >= m.
```

Here

```text
D_j P = partial P/partial X_j + Y_j partial P/partial Y_j.
```

### REDUCTION 3.1 (exact equivalence)

`IPS` is equivalent to Schanuel's conjecture.

Schanuel immediately implies `IPS`, because its conclusion applies to every
`Q`-linearly independent tuple, independently of the displayed system.
Conversely, Kirby puts a minimal counterexample `a` in
`ecl^C(emptyset)`. Theorem `QKC` transforms it into a tuple `c` satisfying
the hypotheses of `IPS` while retaining
`delta(c)<=delta(a)<0`, a contradiction.

Thus `IPS` is not a weaker conjecture. Its gain is structural: it replaces
all tuples by the countable class of simple zeros of numerical square
exponential-polynomial systems.

## 4. The specialization barrier

For a square system `P`, define

```text
Phi_P(x) = (P_1(x,exp(x)),...,P_m(x,exp(x))).
```

At a simple zero `c`, the holomorphic inverse function theorem supplies a
local inverse branch

```text
g: (U,0) -> (C^m,c),  Phi_P(g(t))=t.
```

Differential Ax-Schanuel controls the generic function tuple
`(g(t),exp(g(t)))`, outside rational affine exceptions. It does not control
the value at `t=0`: transcendence degree can drop at a single algebraic
parameter even in an unramified family.

### BARRIER 4.1

Neither local nonsingularity nor generic functional transcendence implies
arithmetic transcendence of the special fibre. A proof of `IPS` must add a
genuine arithmetic specialization theorem.

## 5. Candidate global mechanism

### BARRIER 5.1 (universal finite branching is false)

A general exponential-polynomial map need not have finitely many singular
values. For example,

```text
f(z)=z+exp(z)
```

has critical points `(2k+1)pi i` and pairwise distinct critical values
`(2k+1)pi i-1`. Thus global finiteness cannot follow from the analytic form
of `Phi_P` alone. The former untruncated `AMF` target was too strong as a
general mechanism.

### TARGET AMF-T (arithmetic monodromy truncation)

For increasing analytic/arithmetic complexity bounds `R`, construct a finite
packet of inverse branches that contains every branch used by the
interpolation determinant and satisfies:

1. an effective bound for the packet size and its critical/asymptotic loss;
2. a trace, resultant, or regularized norm of the packet determinant lying
   in a fixed number field;
3. a product-formula lower bound whose growth is smaller than the analytic
   collision saving forced by a transcendence-degree defect.

The pure-toric subcase must be handled first. There the packet is the explicit
period lattice `c+(2 pi i Z)^m`, and `IPS` becomes algebraic independence of
`Q`-linearly independent logarithms of algebraic numbers (`LOG-AI` in
`11-toric-core-and-branch-obstruction.md`).

## 6. Acceptance test

The first two former gates are settled by `QKC`. Any proposed proof of the
remaining target must explicitly settle all applicable items below:

1. arithmetic specialization at the specified algebraic parameter;
2. conversion of affine rational exceptions into homogeneous rational
   relations;
3. a justified complexity truncation of critical and asymptotic values if
   monodromy is used;
4. an algebraic trace/norm construction for the truncated branch packet.

Without all applicable items, the isolated-point gap remains open.