# Same-P primitive differential Bezout: literature boundary

## 1. Target and verdict

Write

```text
P(Z,W)=sum_(j=0)^B P_j(Z)W^j,   deg P_j<=A,
D=partial_Z+W partial_W,
q_k(Z)=(D^kP)(Z,c),             0<=k<K,
```

and divide the `q_k` by their common polynomial factor.  The proposed bound
for the primitive certificate quotient is

```text
log covol Cert(r_0,...,r_(K-1))
 <= C(log H(P)+K log(A+B)+A log(A+B)).          (T)
```

For

```text
A=N^1.2,  B=N^0.5,  K=N^1.25,  log H(P)=O(N),
```

the right side of `(T)` is `N^(1.25+o(1))`.

**Literature verdict.** No theorem located in arithmetic Nullstellensatz,
effective differential Nullstellensatz, differential Chow/resultant theory,
Weyl-algebra filtration, or Ruppert--Gao differential factorization proves
`(T)`.  The generic arithmetic theorem gives instead
`N^(2.45+o(1))`.  Conversely, no known general lower bound rules out `(T)`
for a same-`P` derivative family.  Simple exact examples show that the usual
degree-times-height lower bound is false in this structured class.

Thus `(T)` is a genuine new structured arithmetic statement, not a quoted
corollary and not presently contradicted by a necessary lower bound.

## 2. Arithmetic Nullstellensatz: the precise loss

Krick--Pardo--Sombra, Theorem 1, states for polynomials in `n` variables of
degree at most `d` and logarithmic height at most `h` that an integral Bezout
identity can be chosen with height bounded by

```text
4 n(n+1)d^n (h+log s+(n+7)log(n+1)d).
```

At the fixed node there is one polynomial variable, so `n=1` and `d<=A`.
The differentiated generators satisfy

```text
h(q_k) <= log H(P)+O(K log(A+B)+B log|c|),
```

whose dominant exponent is `1.25`.  Substitution into the theorem gives

```text
A h(q) = N^(1.2+1.25+o(1))=N^(2.45+o(1)).
```

The intrinsic Theorem 2 does not automatically remove this product.  In one
variable its degree parameter can be small, but its formula still has an
outer factor `d` multiplying system height/input height.  Proving that the
special derivative presentation cancels that factor is essentially the new
claim `(T)`, not an available hypothesis of the theorem.

The standard generic lower bound is real.  For `f_1=Z-M`, `f_2=Z^A`, every
integer identity `a=g_1f_1+g_2f_2` has `M^A | a`, by evaluation at `Z=M`.
It therefore costs `A log M`.  But these two polynomials are not derivatives
of one polynomial, so this does not settle the same-`P` question.

Primary source: [Krick--Pardo--Sombra, *Sharp estimates for the arithmetic
Nullstellensatz*, Theorems 1--2](https://arxiv.org/html/math/9911094v1).

## 3. Why differential Nullstellensatz is not the required theorem

The effective differential Nullstellensatz asks how far one must prolong a
differential system before `1` appears in the ordinary algebraic ideal of
the prolonged equations.  Gustavson--Kondratieva--Ovchinnikov give upper and
lower bounds for that prolongation order, including several commuting
derivations.

This does not bound any of the following arithmetic quantities required by
`(T)`:

```text
integer coefficient height of multipliers,
Smith content after gcd removal,
primitive Plucker coordinates,
covolume of the certificate quotient.
```

After setting `W=c`, the present problem is already an ordinary ideal in
`Z[Z]`; its difficulty is arithmetic conditioning/content, not membership in
a differential ideal.  Hence an order bound cannot be substituted for the
missing height bound.

Primary source: [Gustavson--Kondratieva--Ovchinnikov, *New effective
differential Nullstellensatz*](https://arxiv.org/abs/1411.1000).

## 4. Differential Chow forms and resultants

Differential Chow theory establishes generic intersection laws and defines
differential Chow forms/resultants.  Sparse differential resultant theory
adds order and degree bounds, determinant constructions, and algorithms.
These are useful for identifying elimination objects, but the published
statements are algebraic degree/order statements.  They do not give an
arithmetic coefficient-height or primitive-quotient estimate of the form
`(T)`.

Moreover, resultant degree in the input coefficients normally multiplies
input logarithmic height.  The simplest same-`P` example displays exactly
why the resultant is too large:

```text
Q=Z^A-M,
Res(Q,Q')=+-A^A M^(A-1),
ZQ'-AQ=AM.
```

The resultant charges `(A-1)log M`; an admissible nonzero primitive integer
certificate charges only `log M+log A`.

Primary sources:

- [Gao--Li--Yuan, *Intersection Theory in Differential Algebraic Geometry:
  Generic Intersections and the Differential Chow Form*](https://arxiv.org/abs/1009.0148).
- [Li--Yuan--Gao, *Sparse Differential Resultant for Laurent Differential
  Polynomials*](https://arxiv.org/abs/1111.1084).
- [Rueda, *Differential elimination by differential specialization of
  Sylvester style matrices*](https://arxiv.org/abs/1310.2081).

## 5. Weyl/Bernstein filtration: a rigorous restricted obstruction

The Bernstein filtration is a natural language for the operator action, but
by itself it records order/degree rather than arithmetic lattice height.  A
more concrete statement is available here without invoking a general Weyl
algebra theorem.

On the finite space spanned by `Z^aW^j`, `0<=a<=A`, `0<=j<=B`, the operator
`D` has, for each `j`, one Jordan block with eigenvalue `j` and size `A+1`.
For a generic vector having a top-degree term in every spectral component,
its minimal polynomial is

```text
prod_(j=0)^B (T-j)^(A+1),
```

of order `(A+1)(B+1)=N^(1.7+o(1))`.  Therefore no constant-coefficient
polynomial in `D` of order `K=N^1.25` can universally extract a constant.

The low-height operator

```text
C_B(T)=prod_(j=0)^B(T-j)
```

lowers every `Z`-degree by one.  With the available jets it can be iterated
only

```text
r=floor(K/(B+1))=N^(0.75+o(1))=o(A)
```

times.  Its coefficient cost is nevertheless excellent:

```text
log ||C_B^r||_1 <= r log((B+1)!)=O(K log B).
```

This proves both a positive fact and a boundary: the `K log(A+B)` term is
compatible with spectral descent, but constant-coefficient `D`-calculus
cannot finish the descent at these parameters.  This is **not** a lower bound
for general Bezout multipliers in `Z`; those multipliers can couple Jordan
levels and are precisely the unresolved freedom in `(T)`.

## 6. Ruppert--Gao factorization methods

Ruppert turns bivariate factorization into a kernel problem for a partial
differential equation; Gao develops the resulting linear-algebraic
factorization method.  This is structurally relevant because it replaces
factor detection by a differential matrix.  It does not provide `(T)`:

- its output is a factorization/reducibility certificate, not the primitive
  Bezout quotient of one invariant-derivative orbit;
- determinant/Hadamard estimates retain degree-times-height dependence;
- Ruppert's explicit reduction theorem contains the height exponent
  `H^(2mn+n-1)`, illustrating rather than removing this multiplication.

Primary sources:

- [Ruppert, *Reducibility of polynomials f(x,y) modulo p*](https://arxiv.org/abs/math/9808021).
- [Gao, *Factoring Multivariate Polynomials via Partial Differential
  Equations*](https://www.math.clemson.edu/~sgao/papers/fac_bipoly.pdf).

The useful import from this line is therefore the **kernel presentation**,
not its generic determinant height estimate.  A viable proof would need a
Smith/Plucker analysis of that kernel specialized to the common cyclic
`D`-module generated by `P`.

## 7. No inevitable degree-times-height lower bound for same-P families

Two exact families exclude the most tempting no-go claim:

```text
Q=Z^A-M:       ZQ'-AQ=AM,
Q=MZ^A+1:      AQ-ZQ'=A.
```

The second certificate is independent of `M`; the first is additive in
`log M` and `log A`.  Hence no universal lower bound `c A log H(Q)` can hold
for primitive certificates of `(Q,Q')`.

Nor are the individual terms in `(T)` known to be necessary lower bounds.
They are a plausible upper budget.  In particular, the examples above do
not force `A log A`, and normalization/divided derivatives can alter the
apparent factorial cost.  Any impossibility proof must exploit the full
multi-frequency action `D=partial_Z+W partial_W`, not generic resultant size.

## 8. Sharp next theorem to prove

The literature reduction leaves one focused statement:

> For the cyclic integral `D`-module generated by a bidegree `(A,B)`
> polynomial, after fixed-node specialization and removal of the common
> polynomial factor, bound the primitive Plucker/Smith certificate quotient
> additively by `log H(P)+K log(A+B)+A log(A+B)`.

A proof must use at least one feature absent from generic elimination:

```text
one common cyclic generator P,
the separated integer spectrum 0,...,B,
primitive saturation after gcd removal,
large syzygy redundancy among K consecutive Krylov vectors.
```

The most concrete route is to combine spectral descent for the first
`K/(B+1)` levels with a fraction-free subresultant or Popov/Smith reduction
whose pivot product is charged once globally, rather than once per degree.
The missing lemma is an arithmetic pivot-product bound for this confluent
Krylov matrix.  None of the cited theories currently supplies it.

## 9. Reproducibility

Run:

```text
python computations/check_same_p_primitive_differential_bezout_boundary.py
```

It verifies the exponent ledger, the two exact Bezout identities, the
resultant/certificate gap, and the constant-coefficient spectral-order
barrier.
