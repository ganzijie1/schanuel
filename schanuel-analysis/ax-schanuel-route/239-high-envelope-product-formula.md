# Product-formula exclusion of every high-envelope branch

> **RETRACTED AS A BRANCH CLOSURE.**  Note 271 identifies a missing partial
> Hasse-factorial/Smith contribution in Sections 3--4.  Theorem 5.1 is not
> established, and the high-envelope branch remains open.

## 1. Input and parameter regime

Assume the direction cone of the minimal counterexample has

```text
d=dim C>=2.                                                 (1.1)
```

Use the abundant parameters of note 229:

```text
V=U^gamma,       gamma>a/(a+1),
T=V U^(1/(a+1))/omega,
omega=U^o(1),       omega->infinity.                        (1.2)
```

Let `E` be the generic radial trajectory space,

```text
R=dim E=(U+1)(2V+1)^m,                                    (1.3)
```

and let `L` be the image in `E` of the global kernel of all radial
conditions of order `<T`.  Notes 229 and 238 give

```text
r=dim L=R-q,       q/R=O_W(omega^(-(a+1))),                (1.4)
h_Gr(L)=o(r T log(T/V)).                                   (1.5)
```

Note 237 supplies a primitive terminal pivot coordinate whose row and
source indices agree after directional polarization.

## 2. Algebraic realization of polarized rows

The polarized row module consists of algebraic coefficient functionals on
the radial Hasse coefficients

```text
J^[s]P(w)=[u^s]P((1+u)x(w),y(w)exp(x(w)u)).                 (2.0)
```

The ordinary `R^s` rows and the `J^[s]` rows are related by triangular
Stirling matrices, so they define the same cutoff and terminal flag.  A
finite collection of these functionals can be
realized by evaluations at a finite tuple of closed algebraic points of
`W`, followed by a fixed triangular interpolation matrix.

### LEMMA 2.1 -- BOUNDED-HEIGHT TERMINAL REALIZATION

The nonzero terminal pivot of note 237 can be realized as a nonzero
determinant

```text
Delta=det((J^[S_i]P_j)(w_i))_(1<=i,j<=r),
S_i>=T,                                                     (2.1)
```

where repetitions among the `w_i` are allowed, all `w_i` are algebraic,
and

```text
(1/[K:Q]) sum_(sigma:K->C) sum_i h_sigma(w_i)=O_W(r).       (2.2)
```

Here `K` is any common field of definition and `h_sigma` denotes the local
projective and boundary height needed by the trajectory estimate.

### Proof

Take a fixed finite Noether normalization of a projective model of `W`.
On its base torus, torsion points are Zariski dense and have height zero.
Choose successively enough torsion points outside the norm of the pivot
divisor, the branch divisor, and all chart boundaries, and lift them to
`W`.  Functorial height bounds for the fixed finite map give uniformly
bounded absolute height for every lift.  Evaluation at a Zariski-dense set
spans the dual of every finite-dimensional section space, so a suitable
tuple preserves the nonzero pivot.  Summing the local heights over all
embeddings gives (2.2). QED.

The field degrees of the `w_i` may grow.  Equation (2.2), rather than a
single preferred embedding, is the form needed below.

## 3. Analytic determinant estimate

For every embedding `sigma:K->C`, put

```text
f_(j,i,sigma)(u)
 =P_j(Phi_u(w_i^sigma)),                                    (3.1)
```

using the local radial parameter centered at `w_i^sigma`.  Since the
global kernel vanishes to radial order `T` on all of `W`,

```text
ord_(u=0) f_(j,i,sigma)>=T.                                (3.2)
```

Each function has polynomial degree at most `U` and exponential type
`O(V)` with local constants controlled by `h_sigma(w_i)`.

### THEOREM 3.1 -- TERMINAL ARCHIMEDEAN GAIN

After the divided-power normalization used in notes 176 and 238,

```text
-(1/[K:Q]) sum_(sigma) log |sigma(Delta)|
 >=(1-o(1)) r T log(T/V).                                  (3.3)
```

### Proof

Apply Cauchy's coefficient estimate in row `i` at radius comparable to
`S_i/V`.  Before restoring factorial content, the negative term is

```text
S_i log(S_i/V)-O(S_i)-O(U log(S_i/V))                      (3.4)
```

plus a local trajectory constant linear in `S_i h_sigma(w_i)`.  Sum the
Hadamard determinant estimate over `i` and then over every embedding.
Equation (2.2) makes the average local trajectory contribution `O(sum_i
S_i)`.  Since `S_i>=T`, `(U+V)/T=o(1)`, and
`log(T/V)->infinity`, (3.4) sums to (3.3).

Multiplying the Hasse coefficients by `S_i!` moves the factorial term from
the finite places to the archimedean estimate.  The integral radial
discriminant identity of note 176 shows that these two changes cancel
exactly after saturation.  Thus no factorial is counted twice. QED.

## 4. Arithmetic height of the same determinant

Theorems 3.1 and 4.1 of note 238 bound the primitive source pivot by
`o(rT log(T/V))`.  The automatic pivot theorem of note 237 says that the
terminal comparison does not add a Schur or Smith factor.  Restoring the
explicit gauges contributes

```text
O_W(r(U+V)log(U+V+2))+O_W(qT),                              (4.1)
```

which is also `o(rT log(T/V))` by (1.2) and (1.4).

### THEOREM 4.1 -- GLOBAL HEIGHT UPPER BOUND

The nonzero algebraic determinant in (2.1) satisfies

```text
h(Delta)=o(r T log(T/V)).                                  (4.2)
```

### Proof

Combine note 238 with the pivot equality of note 237.  The fixed
Groebner, cone-degeneration, Koszul-normal, and chart transition factors
are precisely the gauges in (4.1).  Bounded absolute heights of the
specialization points turn their evaluation degrees into the same bound.
All ratios to the right side of (4.2) tend to zero. QED.

## 5. Product-formula contradiction

For any nonzero algebraic number, the normalized sum of its negative local
logarithms is at most its logarithmic height.  The archimedean part alone,
by (3.3), is at least

```text
(1-o(1))rT log(T/V),                                       (5.1)
```

whereas Theorem 4.1 makes the full height `o(rT log(T/V))`.  This is
impossible for sufficiently large `U`.

### THEOREM 5.1 -- HIGH ENVELOPES ARE IMPOSSIBLE

The direction cone of a minimal Schanuel counterexample cannot have
dimension at least two.

Equivalently, every putative minimal counterexample lies in the
minimal-envelope branch

```text
E_R(W)=L_c x G_m^m                                         (5.2)
```

for a single additive direction `L_c`.

### Proof

If `d>=2`, notes 229, 237, and 238 construct the nonzero determinant
`Delta`; Theorems 3.1 and 4.1 contradict the product formula. QED.

## 6. Remaining global branch

The high-envelope part of the proof is now closed.  Rank two in the
minimal-envelope branch is excluded by notes 221--225 and 222.  The only
remaining case is the all-arity terminal pairing for a one-direction
minimal envelope when `m>=3`, already isolated by notes 223 and 228.
