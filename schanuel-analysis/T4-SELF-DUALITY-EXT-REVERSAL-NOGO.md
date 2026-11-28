# Self-duality cannot presently reverse the matched-core extension

Date: 2026-11-26

## Verdict

Dualizing the canonical class

```text
[C_lower] in Ext^1(P,K)
```

produces a reversed extension of the dual complexes.  Returning it to a
class in `Ext^1(K,P)` requires explicit integral chain self-dualities, with
the appropriate degree shift, for the particular `P` and `K`.  The current
matched cores fail a necessary Euler-class test already at `q=1,2`.

For a two-term homological complex `C=[C1 -> C0]`, the shifted dual
`D(C)[1]` reverses the two degree ranks.  Thus

```text
C ~= D(C)[1]  implies  chi(C)=rank(C0)-rank(C1)=0.       (1.1)
```

This condition is unchanged by adjoining contractible pairs.  Hence ordinary
elementary stabilization cannot repair a nonzero Euler class.

## Exact packets

The canonical labelled packets give:

| face, q | `rank(P1),rank(P0)` | `chi(P)` | `rank(K1),rank(K0)` | `chi(K)` |
|---|---:|---:|---:|---:|
| B, 1 | `(12,12)` | `0` | `(22,6)` | `-16` |
| B, 2 | `(18,16)` | `-2` | `(38,8)` | `-30` |
| R, 1 | `(12,13)` | `1` | `(22,11)` | `-11` |
| R, 2 | `(18,17)` | `-1` | `(38,13)` | `-25` |

Even the exceptional square packet `P_B(q=1)` cannot supply the required
pair of self-dualities because its companion `K` has Euler class `-16`.
For every checked B/R packet, simultaneous shifted self-duality is therefore
impossible on the current objects.

This is an object obstruction, not a choice of Gram matrix.  A positive
Euclidean metric gives a real Riesz isomorphism between a vector space and
its linear dual, but it does not:

1. reverse the chain degrees with the required ranks;
2. preserve the integral labelled lattices;
3. intertwine the differentials and evaluation;
4. identify the particular dual Ext class with the requested coupling.

Consequently the Euclidean tensor-geometry tools cannot by themselves
reverse this extension.

## Minimal valid repair

A duality route would first need an explicit complementary complex `W` such
that the stabilized objects have zero and opposite Euler classes, followed
by integral perfect pairings

```text
P direct-sum W_P  ~= D(P direct-sum W_P)[1],
K direct-sum W_K  ~= D(K direct-sum W_K)[1].           (2.1)
```

The complements cannot be contractible, because contractible stabilization
does not change Euler class.  Their finite homology, determinant line,
evaluation and window transitions would be new data and new costs.  No
current endpoint emits such complements.  The direct construction of the
opposite extension, rather than metric dualization, remains the smaller
target.

This audit is exact only for B/R and `q=1,2`; it makes no all-`q` claim and
does not change CRC-1, Gate I or Schanuel.

## Verification

Run

```text
python computations/t4_self_duality_ext_reversal_nogo.py
```

The checker reconstructs the canonical packets, verifies all displayed
ranks and Euler classes, and confirms that no checked pair passes the
necessary simultaneous shifted-self-duality test.
