# T4 multiaxis conormal return versus the scalar Roy packet

Date: 2026-11-27

## 1. Verdict

The generic conormal geometry returns a degree-`h` symmetric block of rank
`binom(h+r-1,r-1)` when the normal rank is `r`.  The current scalar Roy
auxiliary polynomial does not supply that many independent analytic rows.

For

```text
q_(m,k)=(D_X^k P)(L_m,M_m),
delta_j=partial_(Y_j)+A_j partial_(A_j),
```

the exact chain rule is

```text
delta^alpha q_(m,k)=m^alpha q_(m,k+|alpha|).          (1.1)
```

At a fixed node `m` and fixed total order `h`, every multi-index row is a
scalar multiple of the single value `q_(m,k+h)`.  Its analytic rank is at
most one.  At an axis node `m=e_j`, (1.1) vanishes unless `alpha` is supported
only on `j`; all mixed symmetric coordinates disappear.

Therefore the multiaxis conormal rank theorem is a genuine algebraic rank
provider but cannot be attached directly to the existing single-polynomial,
axis-node Roy packet.  Recovering the full symmetric rank requires a new
analytic object, such as tensor products across independently labelled
nodes or a genuinely multivariable auxiliary polynomial, with its height,
smallness, integrality and same-owner exterior estimates proved anew.

```text
MULTIAXIS_ROY_CHAIN_RULE:                             EXACT
FIXED_NODE_TOTAL_ORDER_ANALYTIC_RANK:                AT_MOST_ONE
AXIS_NODE_MIXED_DERIVATIVES:                         ZERO
GENERIC_SYMMETRIC_CONORMAL_RANK_AUTOMATICALLY_ROY:   FALSE
TENSORIZED_OR_MULTIVARIABLE_ROY_PROVIDER:             OPEN
SCHANUEL_PROVED:                                     FALSE
```

## 2. Proof of the chain rule

Write

```text
L_m=sum_j m_jY_j,        M_m=product_j A_j^m_j.
```

Then

```text
delta_j L_m=m_j,         delta_j M_m=m_j M_m.
```

The ordinary chain rule gives

```text
delta_j F(L_m,M_m)=m_j(D_X F)(L_m,M_m).              (2.1)
```

The axis derivations commute, so iteration proves (1.1).  For `|alpha|=h`,
the right side always belongs to the one-dimensional span of
`q_(m,k+h)`.  No genericity assumption on `P` changes this rank bound.

For `m=e_j`, one has `m^alpha=0` whenever some `alpha_i>0` with `i!=j`.
Hence the axis packet sees only pure powers of its own derivation.

## 3. Why multiple nodes do not automatically repair it

Using `s` labelled nodes gives at most `s` scalar rows at each fixed total
order before accounting for relations between their evaluations.  More
importantly, the values live in a direct sum indexed by nodes, whereas a
mixed conormal monomial records a product of transverse directions in one
symmetric grade.  A direct sum of pure-axis jets is not the symmetric tensor
block.

Tensoring node evaluations would create the required mixed labels:

```text
q_(e_1,k_1)...q_(e_r,k_r).                            (3.1)
```

But (3.1) is nonlinear in the coefficient vector of `P`.  Linear rank and
Minkowski arguments for one auxiliary coefficient lattice do not transfer
unchanged.  Independent auxiliary polynomials or a multivariable coefficient
lattice would increase source dimension and height and would need a new Roy
small-value theorem on the same exterior owner.

Thus neither direct summation nor formal tensor notation closes the analytic
attachment.

## 4. Exact remaining interface

`MultiaxisRoySymmetricProvider(N)` must provide:

1. a linear integral source lattice whose image contains enough mixed
   symmetric conormal labels;
2. independent Roy-small analytic coordinates through the required depth;
3. a based map to the integral multiaxis conormal quotient, including the
   Jacobian-minor powers;
4. the same finite-good and boundary exterior minor used in the terminal
   product formula;
5. total coefficient height and inverse-angle loss below the active budget.

Without this provider, only the one-axis principal-return rank may be
attached to the existing scalar Roy jet family.

## 5. Reproduction

Run:

```powershell
python computations/check_t4_multiaxis_roy_attachment_collapse.py
```

The checker verifies (1.1) symbolically, the fixed-total-order rank-one
factorization, the axis-node mixed vanishing, and the report contract.
