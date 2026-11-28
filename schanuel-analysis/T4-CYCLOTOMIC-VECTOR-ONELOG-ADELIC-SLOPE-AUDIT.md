# T4 cyclotomic vector one-log / adelic-slope observability audit

Date: 2026-11-27

## 0. Verdict

Put

```text
L=log 3,                    tau=2 pi i,
A=N^(6/5+o(1)),             B=N^(3/5+o(1)),
log H(P)<=N^(1+o(1)),       u=27/20,
M prime, B<M<2B,            K=Q(zeta_M), d=M-1.       (0.1)
```

The conjugate-vector, Arakelov-slope, trace-dual and Bombieri--Vaaler
replacements do **not** provide a subcritical
`ArithmeticPeriodCellObservability` theorem.

They improve one overly expensive operation: one need not first form the
scalar coefficient norm, whose degree is `Ad` and whose optimistic one-log
measure costs exponent `27/5`.  But none of the replacements turns a
specified local branch value into a global algebraic scalar.  The missing
field degree reappears in one of three exact places.

1. Restriction of scalars changes `K^(A+1)` into Q-rank `d(A+1)`, of
   exponent `9/5`.  Simultaneous smallness at all conjugate branches has
   effective observation-rank exponent `3/5`; its current Minkowski ceiling
   is only `11/10<u`.
2. Normalized adelic degree divides archimedean sums by `d`, but one chosen
   complex place then has weight `2/d`.  Turning a normalized slope estimate
   back into a bound at that place multiplies its error by `d`; there is no
   degree-free local estimate.
3. The trace pairing acts on **algebraic coefficients**.  The coherent
   one-log vector uses different transcendental arguments
   `x_b=L+tau(b/M+ell_b)`.  Therefore
   `sum_b sigma_b(y) q^sigma_b(x_b)` is not a field trace.  Using the same
   argument in every term restores a coefficient trace, but all terms except
   one cease to be one-log values of the corresponding algebraic numbers.

Even granting an otherwise free global product/vector lower bound, isolating
one coordinate by upper-bounding its `d-1` siblings costs at least

```text
central cells:       d * log H(P)        =N^(8/5+o(1)),
distant cells:       d * A log(A+2)      =N^(9/5+o(1)),              (0.2)
```

both above `N^u`.  A full coefficient-level trace-dual inversion repeats the
cyclotomic discriminant over `A+1` coefficient slots and has logarithmic
determinant cost

```text
(A+1) log|Disc K|/2=N^(9/5+o(1)).                    (0.3)
```

The single-field discriminant has only exponent `3/5` and is subcritical;
it is not a provider because one trace functional has a `(d-1)`-dimensional
kernel and cannot recover a selected embedding.

```text
CYCLOTOMIC_VECTOR_RESTRICTION_Q_RANK_EXPONENT:       9/5
ALL_CONJUGATE_OBSERVATION_RANK_EXPONENT:             3/5
VECTOR_MINKOWSKI_MAX_SMALLNESS_EXPONENT:             11/10
NORMALIZED_ADELIC_LOCAL_WEIGHT:                      2/d
ADELIC_NORMALIZATION_REMOVES_FIELD_DEGREE:           FALSE
COHERENT_BRANCH_VECTOR_IS_A_FIELD_TRACE:             FALSE
ONE_TRACE_RECOVERS_SELECTED_EMBEDDING:               FALSE
CENTRAL_SIBLING_RECOVERY_COST_EXPONENT:               8/5
DISTANT_SIBLING_RECOVERY_COST_EXPONENT:               9/5
SINGLE_CYCLOTOMIC_DISCRIMINANT_EXPONENT:              3/5
FULL_TRACE_DUAL_COEFFICIENT_COST_EXPONENT:            9/5
BOMBIERI_VAALER_GIVES_VALUE_PROPAGATION:              FALSE
SUBCRITICAL_CYCLOTOMIC_VECTOR_PROVIDER:               NOT_AVAILABLE
ARITHMETIC_PERIOD_CELL_OBSERVABILITY_PROVED:          FALSE
SCHANUEL_PROVED:                                      FALSE
```

## 1. The coherent conjugate one-log vector

For `1<=b<=M-1`, set

```text
alpha_b=3 zeta_M^b,
x_(b,ell)=L+tau(b/M+ell),
q_b(X)=P(X,alpha_b).                                  (1.1)
```

Then `exp(x_(b,ell))=alpha_b`, and the vector

```text
V_ell=(q_b(x_(b,ell_b)))_(b in (Z/MZ)^*)             (1.2)
```

consists entirely of one-log polynomial values.  If the branch indices are
paired by

```text
ell_(M-b)=-ell_b-1,                                  (1.3)
```

then `x_(M-b,ell_(M-b))=conj(x_(b,ell_b))`; since `P`
has rational coefficients, the paired values are complex conjugates.  Thus
the vector has `d` real, equivalently `d/2` complex, independent target
directions.  Pairing halves a constant, not the power `d=N^(3/5+o(1))`.

There is a decisive distinction:

```text
q_b are coefficient conjugates in K[X];
q_b(x_(b,ell_b)) are not conjugates of an algebraic element.             (1.4)
```

Field norm and trace are defined for algebraic elements.  A transcendental
polynomial value does not enter the product formula merely because its
coefficients have been conjugated.

## 2. Restriction of scalars and the vector small-ball charge

The coefficient module `O_K[X]_(<=A)` has K-rank `A+1`; after restriction
of scalars it has Q-rank

```text
R=d(A+1)=N^(9/5+o(1)).                               (2.1)
```

At a fixed branch packet the conjugate observation has real rank `d`
generically.  Requiring every coordinate in (1.2) to have absolute value at
most `epsilon` cuts an archimedean body by a factor

```text
epsilon^d                                                (2.2)
```

up to ball constants, discriminants and singular values.  Equivalently,
using `d/2` complex coordinates gives `(epsilon^2)^(d/2)`.

In the active Roy coefficient body, a complex observation family of rank
`N^(rho+o(1))` at smallness exponent `v` obeys the already derived necessary
volume inequality

```text
rho+2v-1<t0+t1.                                      (2.3)
```

Here `rho=t1=3/5` and `(t0,t1)=(6/5,3/5)`, hence

```text
v<(1+t0)/2=11/10<27/20=u.                            (2.4)
```

Writing the same packet as one Euclidean vector changes neither its real
rank nor (2.2).  Bombieri--Vaaler can optimize the height of a vector in a
kernel, and adelic slopes can express the same covolume invariantly; neither
theorem supplies the missing analytic implication from the central Roy disk
to all coordinates of (1.2).

Primary source for the number-field Siegel lemma: E. Bombieri and J. Vaaler,
*On Siegel's lemma*, Invent. Math. 73 (1983), 11--32,
DOI `10.1007/BF01393823`.

For the adelic minima/slope formalism and its invariance under scalar
extension, see E. Gaudron, *Pentes des fibres vectoriels adeliques sur un
corps global*, Rend. Sem. Mat. Univ. Padova 119 (2008), 21--95:
<https://arxiv.org/abs/math/0605408>.

## 3. Why normalized Arakelov slopes do not make one place free

For an adelic line over `K`, normalized degree averages local logarithmic
norms with weights

```text
n_v/d,       n_v=[K_v:Q_v].                          (3.1)
```

Every complex cyclotomic place has `n_v=2`.  A small value
`epsilon=exp(-N^v)` at one prescribed place therefore changes normalized
degree by only

```text
(2/d) N^v.                                           (3.2)
```

Consequently a normalized global estimate of error `E` yields at that place
an error of order `(d/2)E`.  Scalar-extension invariance says that normalized
heights do not change when the base field is enlarged; it does not say that
one local coordinate has weight one.

If all `d/2` complex places are small, their normalized contributions sum
to `N^v`, but one has then paid for all `d` real conditions, exactly as in
(2.2).  Thus the two descriptions are identical:

```text
one selected place:       local weight 2/d;
all complex places:       total weight 1, target rank d.               (3.3)
```

This is the precise reason an Arakelov slope cannot charge all conjugates
once while retaining a bound for one specified branch.

## 4. Sibling recovery is already supercritical

Suppose, more favorably than any available theorem, that a global vector or
product argument gave a nonzero lower bound with negligible charge.  To
deduce a lower bound for one selected coordinate, every other coordinate
must be upper-bounded.

For `q_b(X)=P(X,3 zeta^b)` one has uniformly

```text
log L(q_b)<=log H(P)+B log 3+O(log B)=N^(1+o(1)).     (4.1)
```

At a central bounded branch, this gives

```text
log max(1,|q_b(x_b)|)<=N^(1+o(1)).                   (4.2)
```

Across `d-1` siblings the recovery charge has exponent

```text
t1+1=8/5>27/20.                                     (4.3)
```

For a distant branch `|ell|<=A`,

```text
log max(1,|q_b(x_(b,ell))|)
 <=log L(q_b)+A log(C(A+1))
 =N^(6/5+o(1)),                                     (4.4)
```

so sibling recovery costs exponent

```text
t1+t0=9/5>27/20.                                    (4.5)
```

The gaps are respectively `1/4` and `9/20`.  Hence even a hypothetical
degree-free lower bound for the whole vector would not yield the required
selected-cell bound by product isolation.

## 5. Trace dual: exact incompatibility of trace and one-log evaluation

The inverse different

```text
D_K^(-1)={y in K: Tr_(K/Q)(y O_K) subset Z}          (5.1)
```

is the Z-dual of `O_K` under the trace pairing.  For `y in D_K^(-1)`,

```text
T_y q(X)=Tr_(K/Q)(y q(X)) in Z[X]                    (5.2)
```

when `q in O_K[X]`.  This is a useful integral coefficient projection, but
at a fixed complex argument `x`

```text
(T_y q)(x)=sum_b sigma_b(y) q_b(x).                  (5.3)
```

Only the term with `exp(x)=alpha_b` is a one-log value for `alpha_b`; the
other terms in (5.3) are evaluated at the wrong logarithm.

If instead every term is put at its correct branch, one obtains

```text
sum_b sigma_b(y) q_b(x_(b,ell_b)),                   (5.4)
```

but (5.4) is not (5.2) evaluated anywhere: its argument depends on `b`.
It is a transcendental linear combination, not an algebraic trace.  No
product formula or one-log theorem applies to it as a scalar trace.

One trace also cannot recover one embedding.  The Q-linear map
`z -> Tr(yz)` from the d-dimensional space `K` to Q has rank one and kernel
dimension `d-1`.  Recovering all embedding coordinates requires a full
trace-dual basis; the discriminant/index then returns.

For the trace dual and different, see J. Neukirch, *Algebraic Number
Theory*, Chapter III, Section 2; an openly accessible statement of the
duality is:
<https://openmaths.org/courses/NT-ANT/the-different-and-the-discriminant.html>.

## 6. Exact cyclotomic discriminant budget

For prime `M`,

```text
O_K=Z[zeta_M],       |Disc K|=M^(M-2).               (6.1)
```

Thus

```text
log|Disc K|=(M-2)log M=N^(3/5+o(1)).                 (6.2)
```

This single discriminant cost is below `u`; it is not itself the no-go.
The obstruction is what must be dualized.

* Dualizing one coefficient gives one rank-one projection with a large
  kernel.
* Recovering all `d` coefficient coordinates in a polynomial of degree `A`
  repeats the embedding/trace determinant over `A+1` slots.  Its absolute
  log determinant is

```text
(A+1) log|Disc K|/2=N^(9/5+o(1)).                   (6.3)
```

This exceeds `u` by `9/20`.  Passing from an integral basis to its trace
dual reverses the determinant but does not erase it; clearing the inverse
different pays the reciprocal index at finite places.  This is exactly the
finite-place compensation required by the product formula.

Formula (6.1) is the prime-conductor case of the cyclotomic discriminant
formula; see L. Washington, *Introduction to Cyclotomic Fields*, 2nd ed.,
Proposition 2.7.

## 7. Bombieri--Vaaler and absolute Siegel lemmas

Bombieri--Vaaler bounds the product of heights of a basis of a K-linear
subspace using its height and a root-discriminant factor.  In the cyclotomic
family the root discriminant has logarithm `O(log M)`, so an individual
normalized-height constant can indeed be only `N^o(1)`.

That fact does not contradict (2.1), (2.2), or (6.3):

1. normalized height divides global logarithmic covolumes by `d`;
2. the theorem finds algebraic coefficient vectors, not small values of
   `q_b(x_(b,ell_b))` at transcendental points;
3. imposing the `d` archimedean small-value conditions restores target rank
   `d`;
4. converting a normalized result to one prescribed embedding restores its
   local weight `1/d`;
5. applying a full trace-dual change of coordinates to all `A+1`
   coefficients restores (6.3).

Absolute Siegel lemmas can remove explicit dependence on a chosen field in
the height of an algebraic kernel vector.  They cannot turn the nonlinear
evaluation family `(q_b(x_b))_b` into one algebraic coordinate, nor do they
provide upper propagation from the Roy disk.

## 8. Consequence for the observability interface

A future subcritical provider must use more than conjugate packaging.  It
would need a new identity that simultaneously supplies:

```text
CyclotomicVectorPeriodCellProvider:
  same_object          the selected Roy polynomial P_N;
  coherent_branches    x_b is a branch of log(3 zeta_M^b);
  rank_compression     effective archimedean rank N^(rho), rho<1/10;
  local_readout        controls a specified branch without a factor d;
  arithmetic_scalar    a genuine algebraic/product-formula object;
  finite_lattice       inverse-different/discriminant charge o(N^u);
  upper_propagation    preserves -N^u through A+1 period cells.
```

The threshold `rho<1/10` follows from (2.3) at `v=u`.  The ordinary
conjugate vector has `rho=3/5`; trace gives rank one only by discarding the
selected coordinate in a kernel of dimension `d-1`.  No inspected theorem
provides the required simultaneous rank compression and local readout.

Therefore the scalar field norm's `27/5` charge can be avoided as a formal
construction, but no subcritical observability provider results.  The best
verified replacement certificates already fail at exponents `8/5`, `9/5`,
or at the vector ceiling `11/10`.

## 9. Reproduction

Run

```text
python computations/check_t4_cyclotomic_vector_onelog_adelic_slope.py
```

The checker verifies the power ledger, the prime-cyclotomic trace Gram and
discriminant, the rank-one trace kernel, the branch pairing, and the exact
failure margins.
