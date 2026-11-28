# Translation convolutional code and balanced Forney kernel basis

Date: 2026-11-28

## 0. Verdict

Let

```text
J[h;(i,j)]=(h)_i j^(h-i),
0<=h<T, 0<=i<m, 0<=j<W,
```

and `L_W=ker_Z J`.  Translation in the node variable turns the family
`(L_W)_W` into a one-dimensional convolutional code.  Over `Q`, put

```text
A=Q[z]/(z^T),       E(f)=e^z f mod z^T,
Phi:Q[x]^m -> A,    Phi(q_0,...,q_(m-1))
                    =sum_i z^i q_i(E)1.              (0.1)
```

Then the finite words of length `<W` in `ker Phi` are exactly
`L_W tensor Q`.  Moreover

```text
rank span{E^j z^i:0<=j<R,0<=i<m}=min(T,mR).          (0.2)
```

Consequently the `m` Forney indices of `ker Phi` are

```text
floor(T/m)  repeated m-(T mod m) times,
ceil(T/m)   repeated T mod m times.                  (0.3)
```

They sum to `T`.  There are therefore exactly `m` polynomial generators
`g_1,...,g_m`; each uses at most `ceil(T/m)+1` consecutive nodes, and

```text
{x^a g_r:0<=a<W-deg(g_r)}                            (0.4)
```

is a rational basis of the full finite kernel.  This closes the previously
uncertain **rank/codimension** part of the local-check proposal.  One local
packet and all its translations really do span every global relation.

It does not yet close the arithmetic height.  After making every `g_r`
primitive integral, the direct rank-one criterion gives

```text
lambda_1(L_W^dual)>=1/max_r ||g_r||_2.               (0.5)
```

Thus the active Schanuel gate would follow from the single new estimate

```text
max_r log ||g_r||_2=o(N).                            (FH)
```

Translation costs nothing in (0.5).  At the active parameters

```text
m=N^(6/5+o(1)), W=N^(11/20+o(1)), T=N^(27/20+o(1)),
deg g_r=N^(3/20+o(1)), d=N^(7/4+o(1)),
log sigma=N^(19/20+o(1)).                            (0.6)
```

Hence `(FH)` is sufficient, including the mean-scale factor `sigma`.
However the presently justified fraction-free Hermite/Smith construction
only gives

```text
log ||g_r||=O(T log(T+2)),                           (0.7)
```

whose principal power is `27/20>1`.  It is not an admissible substitute for
`(FH)`.  The exact local covolume identity below also shows why a
Bombieri--Vaaler product estimate cannot be assigned separately to the `m`
generators without proving the needed Smith cancellation.

```text
JET_KERNEL_IS_A_TRANSLATION_CONVOLUTIONAL_CODE:      PROVED
TRUNCATED_CONTROL_RANK:                              min(T,mR)
FORNEY_INDICES:                                      floor(T/m),ceil(T/m)
NUMBER_OF_MODULE_GENERATORS:                         m
MAXIMUM_GENERATOR_NODE_LENGTH:                       ceil(T/m)+1
SHIFTS_OF_FORNEY_GENERATORS_FORM_Q_BASIS:            PROVED
SHORT_FORNEY_HEIGHT_IMPLIES_RANK_ONE_GATE:           PROVED
CANONICAL_EXTRAPOLATION_GENERATOR_LOG_HEIGHT:        Omega(T)
CANONICAL_FORNEY_BASIS_CLOSES_ACTIVE_GATE:           FALSE
KNOWN_CANONICAL_INTEGRAL_HEIGHT_IS_SUBCRITICAL:      FALSE
ACTIVE_PRIMITIVE_FORNEY_HEIGHT_O_N:                  OPEN
SCHANUEL_PROVED:                                     FALSE
```

## 1. Exact behavioral-system model

For a finite word `c=(c_(i,j))`, its exponential generating function is

```text
sum_(h>=0) [sum_(i,j)c_(i,j)(h)_i j^(h-i)] z^h/h!
 =sum_(i,j)c_(i,j) z^i e^(jz).                       (1.1)
```

Thus `Jc=0` is equivalent to the right side vanishing modulo `z^T`, which
is exactly (0.1).  Multiplication by `x` shifts every node by one.  This
proves the same-object identification; no Hasse rescaling or change of the
Euclidean coefficient lattice is being made.

The vectors in (0.2) are the columns of the consecutive confluent
Vandermonde matrix with `R` nodes and multiplicity `m`.  Hermite
interpolation gives its rank as `min(T,mR)`.  In systems language, `(E,B)`
with `B=(1,z,...,z^(m-1))` has controllability growth

```text
rho(R)=min(T,mR).                                    (1.2)
```

Also `1` is cyclic for `E`: since `e^z-1=z+O(z^2)`, the vectors
`1,(E-1)1,...,(E-1)^(T-1)1` are a triangular basis of `A`.  Therefore

```text
A is isomorphic to Q[x]/(x-1)^T                     (1.3)
```

as a `Q[x]`-module, and `ker Phi` is free of rank `m` with determinant
ideal `(x-1)^T`.

## 2. Forney indices and the finite-word basis

Let the row degrees of a reduced polynomial basis of `ker Phi` be
`nu_1,...,nu_m`.  The predictable-degree property says

```text
dim{q in ker Phi:deg q<R}=sum_r max(0,R-nu_r).       (2.1)
```

On the other hand (1.2) gives the same dimension exactly as

```text
max(0,mR-T).                                         (2.2)
```

Writing `T=qm+s`, `0<=s<m`, comparison for every integer `R` forces

```text
nu_r=q     for m-s indices,
nu_r=q+1   for s indices.                            (2.3)
```

For finite width `W`, predictable leading positions make all vectors (0.4)
independent.  Their number is

```text
sum_r (W-nu_r)=mW-sum_r nu_r=mW-T=dim_Q(L_W).        (2.4)
```

They are therefore a basis.  Equivalently, one can glue consecutive local
interpolants: adjacent windows overlap in at least `T` Hermite conditions,
so their degree-`<T` interpolating polynomials agree.

This is stronger than merely counting many local circuits.  It proves that
a fixed set of `m` origin relations and its translates cover the last
kernel direction as well.

## 3. The exact arithmetic condition

Clear each rational generator separately and divide by its content, giving
primitive integral `g_r`.  Translation preserves both integrality and the
Euclidean norm.  If `y` is a nonzero class in `L_W^dual`, rational spanning
in (0.4) implies `g_r^t y` (after a suitable shift) is a nonzero integer.
Hence

```text
1<=|g_r^t y|<=||g_r||_2 ||Pi_L y||_2,               (3.1)
```

which proves (0.5).  Since both `log sigma=N^(19/20+o(1))` and an assumed
`max log||g_r||=o(N)` are `o(N)`, (0.5) is stronger than the required

```text
lambda_1(L_W^dual)>=sigma^(-1)exp(-o(N)).            (3.2)
```

By the already proved rank-one-to-all-exteriors theorem, `(FH)` would close
the entire Archimedean exterior gate, not just rank one.

## 4. Why the existing height estimates do not prove `(FH)`

A canonical reduced basis is obtained by taking the first `T` Krylov
columns as a confluent-Hermite basis and expressing the next `m` designated
columns in it.  Cramer's rule followed by the explicit block-confluent Smith
right inverse proves (0.7).  This is a genuine common-denominator bound, but

```text
T log T=N^(27/20+o(1))                              (4.1)
```

is not `o(N)`.

This failure is not only an upper-bound artifact.  On the infinite
subfamily `T=mq`, consider the canonical generator which extrapolates
`p(q)` from the complete raw jets at `0,...,q-1`.  The cardinal Hermite
polynomial for the derivative of order `m-1` at node `j` is

```text
E_(j,m-1)(X)
 =(X-j)^(m-1)/(m-1)! *
   product_(0<=k<q,k!=j)((X-k)/(j-k))^m.             (4.2)
```

Consequently the ratio of its `(j,m-1)` coefficient to its target
coefficient has absolute value

```text
|E_(j,m-1)(q)|
 =(q-j)^(m-1) binom(q,j)^m/(m-1)!.                  (4.3)
```

After primitive integral clearing, the corresponding coefficient is at
least the numerator of (4.3), and hence at least the right side itself.
For `j=floor(q/2)`,

```text
log ||g|| >= m log binom(q,floor(q/2))-log((m-1)!)
             = (log 2+o(1))mq=(log 2+o(1))T,        (4.4)
```

provided `q/log m -> infinity`, as it does actively because
`q=N^(3/20+o(1))`.  Thus the canonical fundamental-circuit/first-Krylov
Forney basis is **strictly supercritical**: its logarithmic height has power
`27/20`, not `o(N)`.  Any positive use of the convolutional structure must
perform nontrivial degree-compatible unimodular mixing/lattice reduction
among the `m` generators; merely clearing the canonical Hermite
extrapolation relations cannot work.  In the divisible case `T=mq`, all
Forney indices equal `q`.  The predictable-degree property then forces any
other reduced minimal basis to differ by a **constant** matrix in
`GL_m(Q)`: a positive construction is exactly an `m`-dimensional arithmetic
lattice reduction of the canonical generator packet, not a new
higher-degree convolutional encoder.  For nonzero remainder the admissible
change is the corresponding two-step degree-filtered parabolic matrix.

There is also an exact product constraint.  Put

```text
R=ceil(T/m)+1.                                       (4.5)
```

All translates of the primitive `g_r` which fit inside `R` form a rational
basis of the local saturated kernel `L_R`.  They span an integral sublattice
of some index `I>=1`; consequently

```text
product_(r,a)||x^a g_r||_2
 >=covol(span_Z{x^a g_r})
 =I covol(L_R)
>=covol(L_R),                                       (4.6)

covol(L_R)=sqrt(det(J_R J_R^t))/Delta_T(J_R).        (4.7)
```

Thus a proof of `(FH)` must in particular establish

```text
log covol(L_R)=o(mN),                                (4.8)
```

because (4.3) contains between `m` and `2m` factors.  The raw Gram bound has
leading scale `T^2 log(T/m)` and is far too large.  It may not be used as a
lower bound, however: the determinantal divisor `Delta_T(J_R)` can cancel a
large part of it.  The missing statement is precisely a **near-square
confluent Smith cancellation plus primitive-generator balance** theorem.
Neither the known 2-primary lower bound nor the largest-Smith-factor upper
bound currently proves (4.5), and a product bound alone would still not
bound the largest `g_r`.

This separates the outcome cleanly:

1. LDPC locality, translation generation, rank, and codimension are closed.
2. The only unresolved coding-theoretic input is the integral height of the
   balanced Forney basis.
3. A proof may use fraction-free approximant bases or integer-valued
   polynomial Smith cancellation, but it must prove `(FH)` on the literal
   ordinary-derivative lattice.

## 5. Reproduction

Run

```powershell
python computations/check_t4_translation_forney_kernel_code.py
```

The checker verifies the control-rank formula, the Forney dimension profile,
constructs canonical primitive generators in small exact cases, proves that
all fitting translates form the full rational kernel basis, checks
`det G(x)=c(x-1)^T`, and verifies the local saturated-covolume product
constraint and all active exponents.
