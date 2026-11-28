# Dyadic same-object block theorem: the bare O(q^2) claim is false

Date: 2026-11-28

## 0. Verdict

Let the first dyadic staircase block be

```text
S_0={(1,a):0<=a<A_1},
A_1=floor(c T/log T)                                (0.1)
```

with the fixed small safety constant `c` used in the certified short
frontier.  Let `q_0=|S_0|`, and define on the true successive saturated
kernels

```text
G_0=product_(r in S_0) g_r,
V_0=product_(r in S_0) rho_r.                      (0.2)
```

Then

```text
log(G_0/V_0)=Omega(T^2/log T),                     (0.3)
q_0^2=Theta(T^2/(log T)^2).                        (0.4)
```

Consequently

```text
log(G_b/V_b)=O(q_b^2) uniformly in dyadic blocks   (0.5)
```

is **false**.  The ratio between (0.3) and (0.4) grows like `log T`.
This is not a continuous analogy or a numerical counterexample: it follows
from the already proved prime divisibility and the explicit coefficient
height on the same successive kernels.

The corrected possible theorem is

```text
log(G_b/V_b)<=W_b+O(q_b^2),                        (0.6)
```

where `W_b` is the explicit primorial-minus-numerator baseline in block `b`.
Equivalently, one may seek `O(q_b^2)` only for the **excess** complete Smith
and angle terms after removing that baseline.  Since

```text
sum_b W_b=Theta(T^2/log T),
sum_b q_b^2=Theta(T^2/log T),                      (0.7)
```

(0.6) would still prove the desired global terminal bound.  It remains open.

```text
BARE_DYADIC_LOG_G_OVER_V_O_q2:                    FALSE
COUNTEREXAMPLE_BLOCK:                              k_EQUALS_1_ACTIVE_PREFIX
SAME_OBJECT_COUNTEREXAMPLE:                       PROVED
FIRST_BLOCK_LOG_G_OVER_V_LOWER:                   Omega(T^2/log_T)
FIRST_BLOCK_q_SQUARED:                            Theta(T^2/log_T^2)
FINITE_DIFFERENCE_NEWTON_CANCELLATION:            CANNOT_REMOVE_FORCED_BASELINE
CORRECTED_BASELINE_PLUS_q2_THEOREM:                OPEN
GLOBAL_T2_OVER_LOGT_TERMINAL:                      OPEN
SCHANUEL_PROVED:                                   FALSE
```

## 1. Same-object proof

Order the rows in `S_0` arbitrarily.  Before row `a`, let `L_a` be the
saturated kernel of the base jets and the preceding rows.  Then

```text
g_a=gcd ell_(1,a)(L_a),
rho_a=distance(ell_(1,a), previous real row space). (1.1)
```

Because `L_a` is contained in the original `L`, its image is a subgroup of
`ell_(1,a)(L)`.  Therefore

```text
g_a is divisible by gcd ell_(1,a)(L),              (1.2)
```

and hence by

```text
Pi_a=product_(p>max(m,B), p+a<T) p.                (1.3)
```

Orthogonal projection cannot increase norm, so

```text
rho_a<=||ell_(1,a)||_2.                             (1.4)
```

Uniformly for `a<A_1`, the active prime and height estimates give

```text
log Pi_a=T-o(T),
log ||ell_(1,a)||_2<=epsilon T                     (1.5)
```

after choosing the fixed frontier safety constant sufficiently small.
Thus, for one fixed `eta>0`,

```text
log(g_a/rho_a)>=eta T.                             (1.6)
```

Summing (1.6) over `q_0=A_1=Theta(T/log T)` true successive layers proves
(0.3).  No independence-to-angle inference is used; `g_a` and `rho_a` are
the exact factors in the common-kernel covolume identity.

## 2. Why Newton bases do not rescue the bare claim

The staircase together with the base monomials is a lower set in the
exponents `(a,k)`.  Replacing

```text
x^a y^k by (x)_a (y)_k                            (2.1)
```

uses a unitriangular integer Stirling transform.  On every finite lower set
its determinant is one.  Therefore it preserves

```text
the integral row lattice and all determinantal divisors;
the real row span;
the full Gram determinant of the selected rows;
the exact product G_b/V_b.                          (2.2)
```

This is useful for a corrected excess theorem, because falling factorials
are adapted to integer nodes.  But it cannot turn (0.3) into `O(q_0^2)`:
the forced primorial baseline is invariant under the same-object
unimodular change.

Column-side finite differences are also unimodular and preserve Smith data,
but they are not orthogonal and change the Euclidean metric.  Any use of
them must pay their singular-value distortion; omitting that payment would
again compare different objects.

## 3. Corrected dyadic target

For a block `b`, define the explicit baseline

```text
W_b=sum_((k,a) in S_b)
  (log Pi_(k,a)-log ||ell_(k,a)||_2)_+.             (3.1)
```

The proved frontier estimates give

```text
sum_b W_b=Theta(T^2/log T).                        (3.2)
```

A viable same-object supplier is

```text
log(G_b/V_b)-W_b<=Cq_b^2.                          (3.3)
```

More structurally, write `Pi_b` for the product of certified prime factors
and `N_b` for the product of ambient row-norm bounds.  It is sufficient to
prove

```text
log(G_b/Pi_b)<=C_1q_b^2,
-log(V_b/N_b)<=C_2q_b^2.                           (3.4)
```

Both ratios refer to the actual block after all earlier constraints.  The
first controls extra Smith factors; the second controls extra angle loss.
Neither estimate is currently proved.

The dyadic arithmetic remains useful:

```text
q_b=Theta(T/log T),
number of blocks=Theta(log T),
sum_b q_b^2=Theta(T^2/log T).                      (3.5)
```

Thus (3.3), unlike the false bare statement, has exactly the correct global
budget.

## 4. Status

The requested bare block theorem is rigorously refuted by its first block.
This does not refute the global terminal estimate

```text
sum_r log(g_r/rho_r)=O(T^2/log T).                 (4.1)
```

because its expected main term is precisely the baseline (3.2).  It changes
the remaining task: one must control only excess Smith and excess angle, not
the complete block ratio by `q_b^2`.

No `Omega(T^2)` excess has been constructed, and no proof of (3.3) is
available.  The global Archimedean terminal therefore remains open with a
corrected local supplier.

## 5. Reproduction

Run

```powershell
python computations/check_t4_dyadic_same_object_q2_false.py
```

The checker verifies the divergent first-block scale ratio, exact finite
successive Smith-versus-individual divisibility, and a unitriangular Newton
row transform preserving both Smith and Gram determinants.
