# T4 global zero-window bridge: multifamily audit

## 0. Outcome

The global zero-window moving-character construction survives every audited
positive-residual family, including the current extremal residual of length
three.  Fifteen exact families were tested, with `2<=eta<=3` included, and
the complete compatibility system was solvable in every case.

One proposed structural bound is false: the global quotient need not have at
most `q-1` nontrivial Smith factors.  The smallest audited counterexample has
eight factors with `q-1=7`; the extremal family has twenty factors with
`q-1=11`.  The successful object is therefore a possibly larger boundary
module equipped with one moving cyclic character, not a uniformly
`q-1`-generated module.

This audit supplies an exact finite construction and strong evidence for a
corrected `GlobalZeroWindowAntidifferenceBridge`.  It does not prove that
bridge for all parameters.

## 1. General global owner

For adjacent windows put

```text
P_-=I_B^q(T),                 P_+=I_(B+1)^q(T),
M_k^-=Delta^k P_-,           M_k^+=Delta^k P_+,
W^-=sum_(k=1)^T M_k^-,       W^+=sum_(k=1)^T M_k^+,
S_(q,B,T,p)=W^-/W^+.                                 (1.1)
```

Every image is padded into the zero-window coefficient space
`Q_p[x]_(<=T-1)`.  Since `M_1^-` has full rational rank, `W^+ subset W^-`
are full lattices and `S` is finite.  This definition includes all `k>=B`
without inventing a negative-size node window.

Let `O` and `N` be HNF bases of `W^-` and `W^+`.  The integral inclusion
matrix

```text
X=O^(-1)N                                               (1.2)
```

is a Smith presentation of `S`.  If `A_k` is the coordinate matrix of
`Delta^k:P_->W^-`, then all relevant maps are finite integer matrices.

## 2. Moving cyclic character equations

Let

```text
eta=alpha_B(T)-alpha_(B+1)(T)
    -v_p(floor(T/B)!/floor(T/(B+1))!)>0,
C_T=Z/p^eta,                                           (2.1)
```

and let `r:P_->C_T` be the canonical leading-coefficient residual row.  Put
`L=L_T=lcm(1,...,T)` and

```text
A_log=sum_(k=1)^T (-1)^(k-1)(L/k) A_k.                (2.2)
```

A global moving character is a row `w` solving

```text
wX=0,
wA_1=r,
wA_log=0                                      mod p^eta. (2.3)
```

The three equations mean respectively:

```text
- w descends from W^- to S=W^-/W^+;
- the first difference recovers the terminal cyclic class;
- the exact cleared logarithm is killed.
```

The checker constructs `w`, rather than merely testing ranks.  It adjoins
`p^eta I` to the transpose of (2.3), computes HNF with its transformation
matrix, solves in the HNF basis, and pulls the solution back to the original
unknowns.  Substitution verifies every congruence.

## 3. Exact multifamily scan

For each row below, `Smith_p(S)` lists all positive `p`-Smith exponents,
`d_p(S)` is their count, and `bridge` records solvability of (2.3).

```text
(q,B,T,p;eta)       Smith_p(S)                         d_p(S) bridge
(8,7,27,2;1)        1^8                                8      YES
(9,6,22,2;1)        1^7                                7      YES
(9,7,23,2;1)        1^8                                8      YES
(9,7,27,2;1)        2^8                                8      YES
(9,8,28,2;1)        1^9                                9      YES
(10,5,25,2;2)       2^6                                6      YES
(10,7,27,2;1)       1^8                                8      YES
(10,7,33,2;1)       2^8                                8      YES
(10,7,34,3;2)       2^8                                8      YES
(10,8,40,2;2)       2^9                                9      YES
(10,8,35,3;2)       2^9                                9      YES
(11,6,30,2;2)       2^7                                7      YES
(11,10,46,3;2)      2^11                               11     YES
(12,8,47,3;1)       1^9                                9      YES
(12,10,55,3;3)      1^9,3^11                          20     YES
```

Here `e^m` means `m` Smith factors of exponent `e`.  The last row is the
known floor-log extremal terminal residual:

```text
eta=3=floor(log_3 55).                               (3.1)
```

The exact system (2.3) remains solvable modulo `27`, even though the ambient
global state has twenty nontrivial invariant factors.

## 4. The q-1 generator bound is false

Already

```text
(q,B,T,p)=(8,7,27,2)
```

has

```text
d_2(S)=8>7=q-1.                                     (4.1)
```

The stronger failure

```text
(q,B,T,p)=(12,10,55,3)
```

has

```text
d_3(S)=20>11=q-1.                                   (4.2)
```

Thus the equality `d_p(S)=q-1` in the first `(9,7,23,2)` model was an
accidental parameter coincidence.  Neither rational antidifference-state
dimension nor the number of terminal generators bounds the number of
torsion factors created after summing nonnested integral image lattices.

No replacement rank formula is claimed.  In the audited table the coarse
bound `d_p(S)<=q+B-2` holds and is sharp in (4.2), but this is evidence only.

## 5. Exponent evidence

The global state can be larger than the terminal residual.  For example,
`(9,7,27,2)` has `eta=1` but `S=(Z/4)^8`.  Therefore one cannot replace the
moving-character problem by identifying `S` with `C_T`.

In all audited families,

```text
max Smith_p(S) <= floor(log_p T),                   (5.1)
```

and the moving character exists.  Relation (5.1) is not promoted to a
theorem: previous audits already show that larger boundary-state exponents
can occur under half rank for other finite-state owners.  The useful target
is solvability of (2.3), which only controls one cyclic character and permits
irrelevant oversized torsion in its kernel.

## 6. Corrected bridge conjecture

### GlobalZeroWindowAntidifferenceBridge

Under the half-rank hypothesis, after quotienting the Newton-paid subgroup,
form `S` by (1.1).  Then the congruence system (2.3) has a solution over
`Z/p^eta`.

Equivalently, there is a character

```text
psi:S->C_T
```

that recovers the terminal residual from `Delta` and kills `L_TD`.

This corrected conjecture imposes no `q-1` generator bound and does not ask
the separate difference-image quotients to carry identical characters.
The fifteen exact solutions support it, but a uniform construction of `w`
from the half-rank geometry remains open.

## 7. Status

```text
GLOBAL_SUM_SMITH_PRESENTATION: PROVED
MOVING_CHARACTER_CONGRUENCE_SYSTEM: PROVED
EXACT_MOVING_CHARACTERS_IN_15_POSITIVE_FAMILIES: CONSTRUCTED
Q_MINUS_1_GENERATOR_BOUND: FALSE
SMALLEST_Q_MINUS_1_COUNTEREXAMPLE: (8,7,27,2)
EXTREMAL_ETA_3_GLOBAL_BRIDGE: PASS
GENERAL_GLOBAL_ZEROWINDOW_ANTIDIFFERENCE_BRIDGE: OPEN
GENERAL_ONE_LCM_ANNIHILATOR: OPEN
SCHANUEL_PROVED: FALSE
```

## 8. Reproduction

Run:

```powershell
python computations/check_t4_global_zerowindow_bridge_multifamily.py
```

