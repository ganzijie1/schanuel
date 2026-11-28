# T4 fixed-anchor long-memory stabilization audit

## 0. Outcome

For fixed `q,T`, the consecutive-node Hasse lattice and its global
difference-image lattice stabilize after finitely many nodes.  A uniform
elementary bound is

```text
P_k=P_(T+1),  W_k=W_(T+1) for every k>=T+1.          (0.1)
```

Thus a fixed-anchor memory quotient

```text
E_(b,k)=W_b/W_k                                     (0.2)
```

cannot grow indefinitely with `k`.

In the first audited positive-residual family

```text
(q,b,T,p)=(8,7,27,2),                               (0.3)
```

stabilization is much earlier:

```text
P_k=P_8,  W_k=W_8 for every k>=8.                   (0.4)
```

Consequently

```text
E_(7,k)=W_7/W_8 congruent (Z/2)^8,  k>=8.           (0.5)
```

The long memory remains nontrivial but has no further growth.  The current
terminal character lifts strictly and uniquely to every quotient in (0.5):
the lattice being quotiented is literally unchanged.

## 1. Finite stabilization theorem

Let

```text
P_k=I_k^q(T+1)
   ={f in Q_p[x]_(<=T): f^[i](a) in Z_p,
                         0<=a<k, 0<=i<q}.            (1.1)
```

For `f in P_(T+1)`, fix `0<=i<q` and put `g_i=f^[i]`.  Then

```text
deg(g_i)<=T-i.                                      (1.2)
```

The values of `g_i` at `0,...,T` are `p`-integral.  In particular its first
`T-i+1` consecutive values are integral.  The Newton expansion is

```text
g_i(x)=sum_(j=0)^(T-i) Delta^j g_i(0) binom(x,j).   (1.3)
```

Every coefficient `Delta^j g_i(0)` lies in `Z_p`, and `binom(n,j)` is an
integer for every integer `n`.  Hence `g_i(n)` is `p`-integral at every
integer node.  This proves

```text
P_(T+1)=P_(T+2)=... .                               (1.4)
```

Since

```text
W_k=sum_(r=1)^T Delta^r P_k,                         (1.5)
```

equation (1.4) immediately gives (0.1).  This is a genuine equality of
`Z_p` lattices, not only equality of rational spans or bounded index.

The bound `T+1` is sufficient, not claimed sharp.

## 2. Exact first-family sequence

For (0.3), exact HNF/SNF computations give the adjacent indices

```text
[P_7:P_8]=2,        [W_7:W_8]=2^8,                  (2.1)
[P_k:P_(k+1)]=1,    [W_k:W_(k+1)]=1,  8<=k<=28.     (2.2)
```

The scan in (2.2) reaches the uniform boundary `T+1=28`; Section 1 then
proves equality for every later `k`.  Therefore `k=8` is the exact first
stable node count in this sequence.

The checker is sequential: after computing the inclusion from level `k` to
`k+1`, it discards level `k`.  It never stores the whole tower.

## 3. Long-memory quotient

For `k>=8`, (0.4) makes the natural projection

```text
E_(7,k+1)=W_7/W_(k+1) -> E_(7,k)=W_7/W_k           (3.1)
```

the identity after the literal identification `W_(k+1)=W_k=W_8`.  Thus

```text
Smith_2(E_(7,k))=1^8,  k>=8.                        (3.2)
```

There is persistence without growth: the order is always `2^8`, rather than
tending to infinity with `k`.

This also identifies the limitation of the fixed-anchor repair.  It stores
the original `B=7` edge indefinitely but does not manufacture new independent
endpoint classes at later nodes.

## 4. Strict terminal lift

Let the existing terminal character be represented by

```text
w:W_7->Z/2,
w(W_8)=0.                                           (4.1)
```

It also satisfies the first-difference terminal equation and the cleared-log
annihilation equation.  From (0.4),

```text
w(W_k)=0,  k>=8.                                    (4.2)
```

Hence the same row, with no correction or rescaling, gives

```text
psi_(7,k):E_(7,k)->Z/2.                             (4.3)
```

The terminal and log equations remain literally unchanged, so this is a
strict lift.  Because all the quotients in (0.5) are the same quotient, the
lift is unique under the requirement that it restrict to the original
character on `E_(7,8)`.

## 5. Consequences

The fixed-anchor route solves persistence in the first family but cannot
supply unbounded rank, order, or a sequence of fresh terminal lines.  Any
argument requiring such growth must vary `T` or `q`, change the anchor, or
retain additional edge data beyond the single lattice quotient (0.2).

No claim is made that stabilization always occurs as early as `ceil(T/q)` or
at the first half-rank node.  Only the uniform `T+1` theorem and the exact
first-family value `8` are asserted.

## 6. Status

```text
FIXED_Q_T_HASSE_NODE_LATTICE_EVENTUALLY_STABLE: PROVED
UNIFORM_STABILIZATION_BOUND: k>=T+1
FIRST_FAMILY_EXACT_STABLE_NODE: k=8
FIXED_ANCHOR_MEMORY_NONTRIVIAL_FOR_ALL_k>=8: PROVED
FIXED_ANCHOR_MEMORY_HAS_UNBOUNDED_GROWTH: FALSE
STRICT_TERMINAL_LIFT_FOR_ALL_k>=8_IN_FIRST_FAMILY: PROVED
FRESH_LATER_ENDPOINT_CLASSES_FROM_FIXED_ANCHOR: NOT_SUPPLIED
GENERAL_SHARP_STABILIZATION_INDEX: OPEN
SCHANUEL_PROVED: FALSE
```

## 7. Reproduction

```powershell
python computations/check_t4_fixed_anchor_long_memory_stabilization.py
```
