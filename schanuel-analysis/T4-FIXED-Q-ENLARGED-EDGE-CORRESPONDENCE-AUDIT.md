# T4 fixed-q enlarged-edge correspondence audit

## 0. Outcome

For the first audited positive-residual family

```text
(q,B,T,p)=(8,7,27,2),                               (0.1)
```

retaining the endpoint boundary before quotienting gives a precise partial
repair.  The current terminal character propagates uniquely to the two-edge
relative quotient

```text
E_7=W_7/W_9.                                        (0.2)
```

It does not propagate into the adjacent new edge `S_8=W_8/W_9`, because that
edge has trivial `2`-primary homology.  Thus:

```text
TWO_EDGE_MEMORY_LIFT: POSITIVE AND UNIQUE AT p=2
LITERAL_EDGE_7_TO_EDGE_8_TRANSFER: ZERO ON p-HOMOLOGY.
```

The positive statement retains the old edge as memory; it is not a new
terminal class owned by the `B=8` edge.

## 1. Edge complexes and the three-level filtration

Put

```text
W_b=sum_(1<=k<=T) Delta^k I_b^q(T+1),
S_b=W_b/W_(b+1).                                    (1.1)
```

Equivalently, `S_b` is the degree-zero homology of the two-term edge complex

```text
C_b=[W_(b+1) -> W_b].                               (1.2)
```

For three consecutive levels there is a canonical exact sequence

```text
0 -> S_(b+1) -> E_b -> S_b -> 0,
E_b=W_b/W_(b+2).                                    (1.3)
```

The right map is induced by quotienting `W_b/W_(b+2)` further by
`W_(b+1)/W_(b+2)`.  This is the correct enlarged relative object before the
intermediate endpoint boundary is forgotten.

## 2. Exact Smith data in the first family

Using exact HNF bases for the three global lattices gives

```text
Smith_2(S_7)=1^8,
Smith_2(S_8)=empty,
Smith_2(E_7)=1^8.                                   (2.1)
```

If `X_78`, `X_89`, and `X_79` are the three inclusion matrices, then

```text
X_79=X_78 X_89                                      (2.2)
```

over the integers.  Moreover `X_89` is invertible modulo `2`.  Therefore

```text
col_F2(X_79)=col_F2(X_78),                           (2.3)
```

and the character spaces agree exactly:

```text
Hom(E_7,Z/2)=Hom(S_7,Z/2).                           (2.4)
```

Both spaces have dimension eight.  In contrast,

```text
Hom(S_8,Z/2)=0.                                      (2.5)
```

These statements use the full relative edge quotients, before adding the
logarithmic relation or taking the `Delta`-stable closure.

## 3. Exact lift of the terminal character

Let

```text
psi_7:S_7->Z/2                                      (3.1)
```

be the existing moving terminal character, represented in `W_7` coordinates
by a row `w`.  It satisfies

```text
w X_78=0 mod 2,    w Delta(P_7)=rho_7,
w L_27 D_der(P_7)=0.                                (3.2)
```

Define

```text
psi_tilde_7:E_7->Z/2,
psi_tilde_7([x] mod W_9)=psi_7([x] mod W_8).         (3.3)
```

This is well-defined because `W_9 subset W_8`.  In coordinates,

```text
w X_79=w X_78 X_89=0 mod 2.                         (3.4)
```

It is still surjective and still satisfies the terminal and cleared-log
equations, since its row on `W_7` is unchanged.  Equation (2.3) makes this
lift unique among mod-`2` characters on the enlarged relative quotient.

Thus retaining the intermediate endpoint boundary does preserve the current
terminal class through one adjacent enlargement.

## 4. Why literal edge-to-edge propagation fails

Any chain map

```text
C_7=[W_8->W_7]  ->  C_8=[W_9->W_8]                 (4.1)
```

induces a homomorphism `S_7->S_8` on degree-zero homology.  By (2.1), its
`2`-primary target is zero.  Hence the induced map kills every current
terminal class.  A reverse chain map cannot surject from `S_8` onto the
nonzero marked line of `S_7` for the same reason.

This obstruction is independent of bandwidth, Pascal naturality, or whether
the chain map is a polynomial in `Delta`.  It is a homology obstruction.

The enlarged object evades it only because `E_7` still has `W_7` as its
upper lattice.  Passing to the genuinely new edge discards that memory.

## 5. Consequence for a tower strategy

A viable positive tower would need a memory filtration such as

```text
E_(7,k)=W_7/W_k,   k>=8,                             (5.1)
```

or a comparable edge-state extension, rather than replacing `S_b` by
`S_(b+1)` at every step.  When each intervening edge is `p`-trivial, the
current `p`-primary character lifts uniquely along (5.1).  This observation
is conditional on checking those later edges and does not establish a
uniform tower theorem.

For the requested first example, only the step through `W_9` is claimed and
proved.  No general statement about all `B`, all primes, or all half-rank
families is inferred.

## 6. Status

```text
THREE_LEVEL_EDGE_EXACT_SEQUENCE: PROVED
FIRST_EDGE_SMITH_2: (Z/2)^8
NEXT_EDGE_SMITH_2: ZERO
TWO_EDGE_MEMORY_SMITH_2: (Z/2)^8
CURRENT_TERMINAL_CHARACTER_LIFTS_TO_TWO_EDGE_MEMORY: PROVED
MOD2_MEMORY_LIFT_UNIQUE: PROVED
LITERAL_ADJACENT_EDGE_TRANSFER_PROPAGATES_TERMINAL_CLASS: FALSE
FIXED_ANCHOR_LONG_MEMORY_TOWER: OPEN
GENERAL_EDGE_CORRESPONDENCE_THEOREM: OPEN
SCHANUEL_PROVED: FALSE
```

## 7. Reproduction

```powershell
python computations/check_t4_fixed_q_enlarged_edge_correspondence.py
```
