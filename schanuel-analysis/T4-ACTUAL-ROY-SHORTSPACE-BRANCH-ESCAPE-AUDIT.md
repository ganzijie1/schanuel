# T4 actual Roy short-space versus branch escape audit

Date: 2026-11-27

## 0. Verdict

The integer-polynomial near-kernel in
`T4-BRANCH-CELL-INTEGER-LATTICE-OBSERVABILITY-NOGO-AUDIT.md` is not, by
itself, a counterexample for the polynomial selected by Waldschmidt--Roy.
The selected bivariate polynomial obeys much more: its exponential
restriction is small on a complete disk, hence on the complete real Roy
grid and on all allowed invariant jets.  This note tests that stronger
object directly.

Put

```text
P(Z,W)=sum_(i<=A,j<=B)c_(i,j)Z^iW^j in Z[Z,W],
F(z)=P(z,exp z),
A=N^(6/5+o(1)), B=N^(3/5+o(1)), H(P)<=exp(N).       (0.1)
```

Waldschmidt's polynomial used in Roy Section 5 is nonzero and satisfies

```text
sup_(|z|<=R)|F(z)|<=exp(-2N^u),
R=1+cN^s1,
(s0,s1,u)=(32/25,33/50,27/20).                     (0.2)
```

After a unit Cauchy margin, (0.2) implies the full Roy-grid bounds for
`D^hP`, `D=partial_Z+W partial_W`, through `h<=N^s0`.  Thus it is stronger
than the premise whose extra structure was missing from the arbitrary
univariate Dirichlet construction.

Nevertheless, the actual selected `P` necessarily has a long-branch
escape in the complete Fourier phase packet.  Choose any integer `M>B`,
put `zeta=exp(2 pi i/M)`, and choose representatives
`theta_a in [-pi,pi)` with `exp(i theta_a)=zeta^a`.  Define

```text
q_a(X)=P(X,3 zeta^a),
v_(a,n)=q_a(log 3+i theta_a+2 pi i n).              (0.3)
```

There is an `a` and an integer `n` with

```text
r_cell<=n<=A,
|v_(a,n)|>=k! pi^k>1                                (0.4)
```

for some `r_cell<=k<=A`, while every `v_(a,n)` with
`0<=n<r_cell` is at most `exp(-2N^u)`.  Here

```text
r_cell=floor((R-|log 3|-pi-1)/(2pi))
      =N^(33/50+o(1)).                              (0.5)
```

The proof is exact.  Take the largest additive degree `k` having a nonzero
coefficient row.  Fourier Parseval gives

```text
(1/M)sum_(a=0)^(M-1)|sum_(j=0)^B c_(k,j)3^j zeta^(aj)|^2
       =sum_(j=0)^B c_(k,j)^2 9^j >=1.              (0.6)
```

For some `a`, the leading coefficient of `q_a` therefore has modulus at
least one.  The exact finite-difference identity is

```text
Delta^k v_(a,0)=k!(2 pi i)^k sum_j c_(k,j)3^jzeta^(aj),
max_(0<=n<=k)|v_(a,n)|>=k!pi^k.                     (0.7)
```

If `k<r_cell`, (0.7) contradicts disk smallness.  Hence `k>=r_cell`, and
the entry attaining (0.7) must lie outside the observed prefix.  This
constructs the requested escape vector using the *same* Waldschmidt--Roy
polynomial, rather than pretending that an arbitrary integer `q` was the
selected polynomial.

```text
ARBITRARY_INTEGER_q_IDENTIFIED_WITH_ROY_P:              FALSE
ACTUAL_WALDSCHMIDT_DISK_CONSTRAINT_USED:                 TRUE
FULL_REAL_ROY_GRID_AND_D_JETS_SATISFIED:                 TRUE
FOURIER_PHASE_EXTRACTION_RANK:                           B+1
ACTUAL_SELECTED_P_HAS_SOME_PHASE_BRANCH_ESCAPE:          TRUE
PREASSIGNED_SINGLE_PHASE_ESCAPE_PROVED:                  FALSE
SUBCRITICAL_PERIOD_CELL_OBSERVABILITY_FOR_ALL_PHASES:    FALSE
SCHANUEL_PROVED:                                         FALSE
```

## 1. The actual Roy constraints

For the active two-logarithm instance, Roy's grid is

```text
z_(m,n)=m log 2+n log 3,
0<=m,n<=M_Roy=N^(s1+o(1)),
0<=h<=K=N^(s0+o(1)).                                  (1.1)
```

Since `z_(m,n)` lies in the disk (0.2) with a fixed Cauchy margin,

```text
(D^hP)(z_(m,n),exp(z_(m,n)))=F^(h)(z_(m,n)),
|F^(h)(z_(m,n))|<=h! exp(-2N^u).                     (1.2)
```

The error is subcritical because

```text
log(h!)<=N^(s0+o(1))=o(N^u),       s0=32/25<u=27/20.
```

Thus (1.2) is `exp(-2N^u+o(N^u))`, in particular stronger than the
required `exp(-N^u)` after the harmless normalization used by Roy.

At the origin the values in (1.2) are integers.  They vanish exactly up to

```text
T=Theta(N^u/log(N))=N^(27/20-o(1)).                  (1.3)
```

These are genuine constraints, but they do not contradict the escape
theorem: the coefficient-space rank is much larger than `T`.

## 2. Exact rank and dimension ledger

The coefficient space has rank

```text
nu=(A+1)(B+1)=N^(9/5+o(1)).                          (2.1)
```

Three different ranks must not be conflated.

### 2.1 Full real Roy collocation

Already the one-dimensional real slice

```text
z_m=log 3+m log 2,       0<=m<=M_Roy,
0<=h<=K                                                     (2.2)
```

is a Hermite collocation map for the extended complete Chebyshev family

```text
{z^i exp(jz):0<=i<=A,0<=j<=B}.
```

It has full column rank once `(M_Roy+1)(K+1)>=nu`.  On the active tuple,

```text
s0+s1=97/50>9/5=t0+t1.                               (2.3)
```

The complete two-dimensional real grid has row-count exponent
`s0+2s1=13/5`, so it is even more redundant.  Full rank only excludes an
exact kernel.  The polynomial (0.2) is an integer near-kernel of this very
map.  Consequently its inverse in the numerical Roy norm has logarithmic
cost at least `N^u-o(N^u)`, not `o(N^u)`.

### 2.2 Origin filtration

The first `T` rows at one point have exact rank `T` as long as `T<=nu`;
this is the one-point confluent form of the same Chebyshev statement.  Here

```text
u=27/20<9/5,                                         (2.4)
```

so the exact origin filtration leaves dimension `nu-T`.  It cannot force
the top additive coefficient row to vanish.

### 2.3 Fourier phase extraction

For a fixed additive degree `i`, the map

```text
(c_(i,0),...,c_(i,B))
  |-> (sum_j c_(i,j)3^jzeta^(aj))_(0<=a<M)            (2.5)
```

has exact rank `B+1` for `M>B`.  Formula (0.6) is its weighted isometry.
Thus all `M` phase polynomials can vanish only if the complete coefficient
row vanishes.  Applying this to the largest nonzero row is what binds the
escape to the actual `P`.

The value-only observed branch packet has at most

```text
M r_cell=N^(t1+s1+o(1))=N^(63/50+o(1))              (2.6)
```

rows, far below `nu`.  Adding all `D`-jets produces many more numerical
rows, but (0.2) proves that those rows still admit an integral near-kernel;
counting them cannot produce a lower singular-value bound.

## 3. The Waldschmidt short space does not repair the inverse

Retaining all vectors in the affine-box proof gives a disk-small integer
space of dimension at least

```text
nu-O(U^2/Delta)
 =N^(9/5+o(1))-O(N^(2u-1+o(1)))
 =N^(9/5+o(1))-O(N^(17/10+o(1))).                   (3.1)
```

The strict capacity inequality is

```text
2u-1=17/10<9/5=t0+t1.                               (3.2)
```

This is compatible with full collocation rank: a full-rank matrix may have
an asymptotically large lattice of vectors whose images are exponentially
small.  It also explains why replacing the arbitrary `q` by the true Roy
short space does not create observability.

More quantitatively, let `S_Roy(P)` be the vector of normalized real-grid
jets and let `V_long(P)` be the complete phase/branch packet through
`n<=A`.  For the selected `P`,

```text
||S_Roy(P)||_infinity<=exp(-N^u),
||V_long(P)||_infinity>=1.                            (3.3)
```

Therefore any linear propagation inequality

```text
||V_long(P)|| <= C_N ||S_Roy(P)||                    (3.4)
```

valid on the actual Roy short space must have

```text
log C_N>=N^u-o(N^u).                                 (3.5)
```

The desired period-cell theorem allows only `log C_N=o(N^u)`.  It is
therefore false for the complete Fourier phase packet, not merely absent
from the literature.

## 4. Height and target-size budget

No hidden supercritical height is used in the escape proof.

```text
log H(P)<=N,
M=B+1=N^(3/5+o(1)),
log(k!pi^k)=O(A log A)=N^(6/5+o(1))=o(N^u).          (4.1)
```

The DFT is exact and introduces no denominator.  Taking all phases is
essential: Parseval proves escape for some phase depending on `P`, not for
a phase fixed in advance.  Conversely, a consumer requiring uniform
smallness at every Fourier angle is refuted by one escaping phase.

The argument also does not claim that every later cell is large.  It gives
one `a` and one `n` in the exact range `r_cell<=n<=k<=A`, which is already
enough to invalidate all-phase propagation.

## 5. Consequence for the Schanuel route

The interface stated in
`T4-ARITHMETIC-LONG-IMAGINARY-ORBIT-PROPAGATION-AUDIT.md`, requiring the
same selected `P_N` to remain `exp(-N^u+o(N^u))`-small for every Fourier
angle and every `|ell|<=CA`, cannot hold.  Its failure is witnessed by the
actual Waldschmidt polynomial and survives all of its real-grid,
derivative, origin-filtration, integrality and height constraints.

A surviving strategy must avoid asking for scalar smallness of the whole
long branch packet.  Possibilities must instead use a signed/exterior
combination in which the forced large cell cancels against a finite-place
gain, or recover the needed Euler information locally without evaluating
all `A+1` cells.  Neither alternative is proved here.

This audit does not close Gate I and does not prove Schanuel's conjecture.

## 6. Reproduction

Run

```text
python computations/check_t4_actual_roy_shortspace_branch_escape.py
```

The checker verifies the active exponent ledger, exact Fourier Parseval,
the finite-difference leading term and escape on finite integer examples,
the phase-map rank, and every scope/status anchor above.
