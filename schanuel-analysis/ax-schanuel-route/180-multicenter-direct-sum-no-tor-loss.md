# Multicenter direct sums do not require disjoint supports

## 1. The actual auxiliary map

For each center `k`, let

```text
J_k:A_L -> Q_(k,T)                              (1.1)
```

be the radial jet restriction along `[k]W`.  The multicenter map is

```text
J_(N,T)=direct_sum_(k=1)^N J_k.                 (1.2)
```

Therefore

```text
ker J_(N,T)=intersection_(k=1)^N ker J_k.       (1.3)
```

This definition is valid whether or not the supports intersect.

### THEOREM 1.1 -- NO TOR LOSS IN THE KERNEL COUNT

One always has

```text
rank J_(N,T)<=sum_(k=1)^N rank J_k.             (1.4)
```

Any relation caused by an intersection `[k]W intersect [l]W` lowers the
left side and hence enlarges the auxiliary kernel.  No Chinese-remainder
isomorphism and no Tor correction are required for the existence estimate.

### Proof

Equation (1.4) is the elementary rank bound for a map to a direct sum.
The kernel identity (1.3) is immediate.  QED.

## 2. Height is also a direct-sum estimate

Equip every `Q_(k,T)` with its quotient arithmetic lattice and take their
orthogonal direct sum.  The slope/absolute Siegel argument bounds the
operator height block by block.  Intersections among supports do not create
new denominators because no scheme-theoretic union quotient is formed.

Combining notes 176--177 gives the corrected per-target-rank cost

```text
O_W(NL+T log N+T log(L+T+1)+L log N).          (2.1)
```

Dependencies between blocks can only improve the rank-to-kernel ratio.  A
CRT decomposition would be useful for describing the exact cokernel, but
is unnecessary for the upper rank and height bounds used here.

## 3. Analytic zeros only require distinct centers

Let `P in ker J_(N,T)` and put

```text
f(t)=P(tc,exp(tc)).                             (3.1)
```

Since

```text
[k]p=(kc,exp(kc)) in [k]W,                     (3.2)
```

the `k`-th block gives

```text
ord_(t=k) f>=T.                                 (3.3)
```

Theorem 5.1 of note 179 proves that the algebraic supports `[k]W` are
pairwise distinct; the analytic nodes `1,...,N` are of course distinct
regardless.  Intersections of the supports elsewhere do not merge or
remove any of the zeros (3.3).

### COROLLARY 3.1 -- MULTICENTER GENERIC GATE

The one-center generic rank and height theorems of notes 175--177 extend to
the `N`-center auxiliary kernel with no additional leading Tor term.  The
only remaining multicenter questions are:

1. whether the identity anchor lies on one of the supports;
2. bounded-degree pointed separation when it does not;
3. radial-coefficient descent when it does.

These are exactly the anchor alternatives of notes 44 and 164.

## 4. Scope

Proper intersections may matter if one seeks an exact determinant formula
for the combined cokernel or a minimal free resolution of the union.  The
Schanuel auxiliary-function argument needs only a nonzero kernel vector,
its height, and the zeros (3.3).  For those purposes, direct sums are the
correct construction and proper intersections are harmless.
