# GIT/operator-capacity audit for the missing exterior inequality

Date: 2026-11-28

## 0. Target and verdict

The remaining Archimedean-arithmetic target, after the universal determinant
bound closes the high ranks, is

```text
||wedge^q Pi_F Y||
 >=covol(L)^(-q/d) exp(-q o(N)),                    (0.1)
q<=N^(17/10+o(1)),
```

for every primitive rank-`q` family in the same Roy lattice.

Operator scaling and quiver capacity are structurally relevant: positivity of
capacity is equivalent to absence of a rank-decreasing subspace, and quiver
capacity is equivalent to King/GIT semistability.  Integer data also give an
effective positive lower bound.  However the published generic bit-complexity
bound does not improve (0.1) in the active low/medium-rank range.

```text
QUIVER_CAPACITY_POSITIVITY_EQUALS_SEMISTABILITY:    PROVED_IN_LITERATURE
INTEGER_OPERATOR_GENERIC_CAPACITY_LOWER_BOUND:     EXP(-O(n log(Mmn)))
FULL_JET_GENERIC_CAPACITY_LOSS_POWER:               27/10
GENERIC_CAPACITY_CLOSES_GAMMA_GREATER_THAN_17/10:  YES
GENERIC_CAPACITY_CLOSES_LOW_MEDIUM_RANKS:           NO
STRUCTURED_FILTERED_JET_CAPACITY_FACTORIZATION:     OPEN
MISSING_EXTERIOR_INEQUALITY:                        OPEN
SCHANUEL_PROVED:                                    FALSE
```

## 1. Exact exponent audit

Garg--Gurvits--Oliveira--Wigderson prove for an integral rank-nondecreasing
operator a capacity lower bound of the form

```text
cap(T)>=exp(-4 n log(M m n)),                       (1.1)
```

where `M` bounds the integer Kraus entries.  Any faithful full-jet encoding
has matrix dimension at least

```text
n>=T=N^(u+o(1)),                 u=27/20.           (1.2)
```

The ordinary-derivative entries include Pochhammer factors and powers of
nodes, so even before row-basis saturation

```text
log M=O(T log B)=N^(u+o(1)).                        (1.3)
```

Putting (1.2)--(1.3) into (1.1) gives loss power

```text
2u=27/10.                                           (1.4)
```

For `q=N^(gamma+o(1))`, (0.1) permits loss power strictly below
`gamma+1`.  Thus the generic capacity theorem becomes sufficient only when

```text
gamma>2u-1=17/10,                                  (1.5)
```

exactly the range already closed by the primitive Schur-complement bound.
Generic GIT non-nullness therefore does not solve the remaining inequality.

## 2. What a useful capacity theorem would have to add

The useful new object would be a **filtered jet capacity** attached directly
to the node/derivative blocks and the saturated residue lattice.  It must have
all three properties below.

1. Its Hilbert--Mumford inequalities must be equivalent to every primitive
   low/medium-rank exterior inequality in (0.1), not merely to full rank of
   the jet map.
2. Its arithmetic lower bound must charge a structured complexity
   `o(qN)`, rather than the ambient `T log M=N^(27/10+o(1))`.
3. Its scaling operations must preserve the Roy metric, Smith saturation and
   mod-16 marked class.  Real operator scaling alone does not preserve these
   integral data.

A plausible construction is a quiver with node vertices, derivative-filtration
vertices and one primitive-quotient vertex, with weights chosen from the
rank-proportional HN target.  The exact adjacent residue relation supplies
arrows, but its nonunimodular index `n^(m^2)` shows that ordinary quiver
capacity must be enhanced by finite-place saturation weights.  No such
capacity factorization is proved here.

## 3. Relation to the arithmetic-geometry catalogue

This route gives a precise role to four catalogue families:

* Hermitian/adelic vector bundles and Bost slopes formulate (0.1).
* Arithmetic invariant theory or Arakelov intersections could bound the
  height of a nonzero semi-invariant.
* Fargues--Fontaine Harder--Narasimhan theory could organize the finite-place
  slopes only after a Frobenius-bearing realization of the jet module.
* Prismatic/Nygaard filtrations could encode the Bockstein saturation debt,
  but do not themselves supply the Archimedean capacity bound.

Perfectoid, diamond, motive, Chabauty and anabelian tools have no direct map
to (0.1) until such a geometric/quiver realization is constructed.

## 4. Primary sources

* A. Garg, L. Gurvits, R. Oliveira, A. Wigderson, *Operator scaling: theory
  and applications*, Theorem 2.20 and the capacity lower-bound discussion:
  <https://arxiv.org/abs/1511.03730>.
* A. Garg, L. Gurvits, R. Oliveira, A. Wigderson, *Algorithmic and
  optimization aspects of Brascamp--Lieb inequalities, via operator scaling*:
  <https://arxiv.org/abs/1607.06711>.
* C. Chindris, H. Derksen, *The capacity of quiver representations and
  Brascamp--Lieb constants*:
  <https://arxiv.org/abs/1905.04783>.
* E. Gaudron, G. Remond, *Minima, pentes et algebre tensorielle*:
  <https://arxiv.org/abs/1109.2812>.

## 5. Reproduction

Run:

```powershell
python computations/check_t4_git_operator_capacity_exterior_inequality.py
```

The checker verifies the active exponent comparison and the exact threshold
in (1.5).  It does not treat the open structured-capacity factorization as a
theorem.
