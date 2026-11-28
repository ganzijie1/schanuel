# Depth-two unipotent Kummer and Heisenberg audit

Date: 2026-11-27

## Verdict

Consider the minimum four-dimensional filtered module

```text
M=Z<g,u,v,q>,
F=diag(1,p,p,p^2),
N(u)=g,  N(q)=u,  N(g)=N(v)=0.
```

It has `N^2(q)=g`, `N^3=0`, and `N F=p F N`.  Consequently
`exp(tau N)` contains the quadratic term `tau^2 N^2/2`.  Exact integral
cohomology nevertheless shows that no new mixed resonant free class is
created.  Every surviving free class is represented by the pure toric
direction complementary to the monodromy chain.

There is also a structural distinction.  If the intended depth-two object
is the Heisenberg Lie algebra with `[u,v]=q` and central common source `g`,
the derivation law and `N(u)=g,N(v)=0` force `N(q)=0`.  The linear chain
`N(q)=u` therefore is not a strict Heisenberg or two-label commutator
realization.  Its quadratic exponential term is a repeated monodromy term,
not the antisymmetric iterated-log class.

```text
DEPTH2_LINEAR_MODEL_FROBENIUS: diag(1,p,p,p^2)
DEPTH2_LINEAR_MODEL_NILPOTENCE: N^3=0_AND_N^2_NONZERO
TORIC_RESONANCE_FREE_RANKS: (1,1,0)
DEPTH2_RESONANCE_FREE_RANKS: (0,1,1)
MIXED_DEPTH2_RESONANT_FREE_CLASS: ABSENT
QUADRATIC_EXPONENTIAL_TERM: tau^2*N^2/2
DIVIDED_POWER_DENOMINATOR: 2
LINEAR_CHAIN_IS_STRICT_HEISENBERG_SUPPLIER: FALSE
F_V_DEPTH2_POST_RETURN_NET: ZERO
GENUINE_NONCOMMUTATIVE_GEOMETRIC_SUPPLIER: NOT_CONSTRUCTED
SCHANUEL_PROVED: FALSE
```

## Filtered model

Use weights `0,-2,-2,-4` on `g,u,v,q`.  The displayed Frobenius is the
minimum slope pattern compatible with the length-three monodromy chain.
Solving `N F=p F N` in upper-triangular filtered matrices and then requiring
the two Kummer labels to have equal toric weight reduces the diagonal data,
up to a common Tate twist, to `diag(1,p,p,p^2)`.  The extra depth adds a
weight-minus-four graded piece; it does not create an independent
common-source extension parameter.

## Integral total cohomology

For `f_r=F-p^r I`, use

```text
C_r^0=M --(f_r,N)--> M+M --(N,-p f_(r-1))--> M=C_r^2.
```

At toric resonance `r=1`, the nonzero Smith factors are

```text
SNF(d_1^0)=(1,1,p-1),
SNF(d_1^1)=(1,1,p(p-1),p(p^2-1)),
```

and

```text
H_1^0 = Z,
H_1^1 = Z + Z/(p-1),
H_1^2 = Z/[p(p-1)] + Z/[p(p^2-1)].
```

At depth-two resonance `r=2`,

```text
SNF(d_2^0)=(1,1,p-1,p(p^2-1)),
SNF(d_2^1)=(1,1,p^2(p-1)),
```

and

```text
H_2^0 = 0,
H_2^1 = Z + Z/(p-1) + Z/[p(p^2-1)],
H_2^2 = Z + Z/[p^2(p-1)].
```

Tracing the explicit kernel bases shows that the free direction is the
toric label `v`, complementary to the chain `q -> u -> g`.  The class of
`q` is killed by monodromy.  Thus the free ranks do not certify a new mixed
source--toric--depth-two relation.

## Quadratic period versus commutator

The exponential identity

```text
exp(tau N)=I+tau N+(tau^2/2)N^2
```

requires a divided-power lattice or an index-two correction to treat the
quadratic term integrally.  More importantly, it represents repeated action
of one nilpotent operator.  For two independent logarithms, genuine depth-two
periods distinguish the ordered iterated integrals and their antisymmetric
commutator.  A single `N^2` does not provide that distinction.

In a strict Heisenberg model with `[u,v]=q` and central `g`, a derivation
satisfies

```text
N(q)=N([u,v])=[N(u),v]+[u,N(v)]=[g,v]=0.
```

This contradicts the linear candidate `N(q)=u`.  A true commutator class
therefore needs a larger noncommutative geometric source, such as a suitable
unipotent fundamental group, together with new comparison and label theorems.

## Return ledger

With

```text
V=diag(p^2,p,p,1),
F V=p^2 I_4,
```

the determinant valuations are `4` for both `F` and `V`, while the scalar
return owns `8`.  Hence the corrected valuation is `4+4-8=0`.  The depth-two
graded piece does not change the F/V cancellation.

## Reproduction

Run:

```powershell
python check_t4_depth2_unipotent_kummer.py
```

The checker verifies both total complexes, all Smith factors and free ranks,
the Heisenberg derivation obstruction, and the F/V return ledger.
