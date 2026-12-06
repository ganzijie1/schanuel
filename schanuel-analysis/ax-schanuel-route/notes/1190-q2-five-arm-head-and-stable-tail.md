# The `q=2` five-arm head and its stable tail

Put `q=s-v`.  The relative Ferrers stage at level `k` has

\[
  4m_k,\qquad m_k=\min(k,2q+1),
\]

rows.  Thus for `q=2` the expected sizes are

\[
  4,8,12,16,20,20,\ldots .                         \tag{1}
\]

The local obstruction recursion was run without using a global dimension
formula: at each stage it first intersects the source with the kernels of
all preceding stages and only then tests the new restriction map.

## 1. Exact and modular audits

For `(s,v)=(3,1)` the exact rational recursion gives

| stage | rows | rank | selected pivot determinant |
|---:|---:|---:|---:|
| 1 | 4 | 4 | `12545505946614375/7870403799592` |
| 2 | 8 | 8 | `-491919031296/2809665115` |
| 3 | 12 | 12 | `849600/22231` |
| 4 | 16 | 16 | `-240/59` |
| 5 | 20 | 20 | `-1` |

For `(s,v)=(4,2)`, at both primes `1000003` and `1000033`, all nine
successive obstruction maps are surjective.  Their sizes are

\[
  4,8,12,16,20,20,20,20,20,                         \tag{2}
\]

and the selected pivot determinant is `-1` at stages `5,6,7,8,9` at
both primes.  In particular, no loss of rank occurs after saturation of
the five arm positions.

These computations are evidence, not an all-order proof.  The early
non-unit determinants also depend on the RREF chart and should not be
mistaken for invariant discriminants.

## 2. The precise decomposition suggested by the audit

The data identify two logically separate assertions.

### Finite arm-head lemma

For `1 <= k <= 2q+1`, construct relation-compatible packet lifts whose
stage matrix is

\[
 D_k=U_{v,k}(I_2\otimes G_{q,k}).                    \tag{3}
\]

This is a finite family of packet shapes for each fixed `q`, but a uniform
proof must work for all `q`; checking one determinant for every page does
not suffice.

### Saturated-tail transport lemma

Once `k >= 2q+1`, the entire arm is present.  A section at one saturated
stage should transport to the next stage under radial translation.  The
zero-excess part restricts as the same complete arm flag, whereas every
positive Hermite excess lands in a strictly later Ferrers stage.  In the
transported packet basis the transition therefore has the form

\[
  \varepsilon_q I_{4(2q+1)}+N_k,
  \qquad N_k\text{ strictly stage-raising},           \tag{4}
\]

where the `q=2` chart has `epsilon_2=-1`.  On a finite Ferrers board the
stage-raising operator is nilpotent, so (4) has the explicit inverse

\[
  \varepsilon_q^{-1}
  \sum_{j\ge0}(-\varepsilon_q^{-1}N_k)^j.             \tag{5}
\]

Formula (5) proves all later stages at once **provided** radial transport
preserves the exact common-image relation and kills the predecessor defect
set left by the growing Ferrers head.  Note 1191 proves the first condition
exactly, including finite terminal truncation; only predecessor-defect
vanishing remains in the tail.

## 3. What this changes in the main proof target

The general local problem is no longer an undifferentiated determinant of
page size.  It reduces to:

1. a uniform corrected lift for the first `2q+1` arm-head stages;
2. predecessor-defect vanishing at the first saturated stage;
3. the exact radial transport identity of Note 1191 (now proved);
4. the filtered-overlap dimension identity from Note 1146.

For `q=0` the closed-spine factorization proves these items.  For `q=1`
the head has three positions and is reduced to the canonical `2 x 2`
unit flag.  The present `q=2` audit verifies the predicted five-position
geometry and shows a genuinely stable unit tail, but items 1--4 above are
not yet proved uniformly in `q`.
