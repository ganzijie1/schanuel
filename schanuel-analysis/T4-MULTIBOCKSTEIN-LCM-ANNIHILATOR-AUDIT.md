# T4 multi-Bockstein and lcm-annihilator audit

## 0. Outcome

The statement that all Newton-filtration non-strictness is carried by one
incomplete Hermite block is false.  One half-rank degree filtration can have
several distinct positive residual degrees.

The correct invariant is not the number or sum of those Bocksteins.  Their
residual module has a finite diagonal presentation, and its annihilator is
controlled by the maximum residual Smith exponent.  Proving that this maximum
is at most `ceil(log_p T)` is exactly the remaining local theorem.  The
stronger one-lcm annihilator remains open; no counterexample was found in the
declared finite range.

## 1. Degreewise cyclic connecting quotient

For every degree `t`, deletion-contraction gives the cyclic group

```text
Q_t=J_(B+1)(t)/J_B(t),
length(Q_t)=g_B(t).                                   (1.1)
```

Let

```text
beta_t=v_p(floor(t/B)!/floor(t/(B+1))!).              (1.2)
```

Because `Q_t` is cyclic, it has a unique subgroup `N_t` of length
`min(beta_t,g_B(t))`.  This is the invariant-factor realization of the
Newton-paid part.  Define the residual connecting group

```text
C_t=Q_t/N_t,
eta_t=length(C_t)=max(0,g_B(t)-beta_t).               (1.3)
```

In suitable cyclic generators, `C_t` has the one-entry presentation

```text
[p^eta_t].                                            (1.4)
```

Equation (1.4) is an explicit finite connecting matrix.  It is canonical up
to multiplication by units.  What remains nontrivial is to identify `N_t`
with the image of strict complete Newton steps, rather than merely with the
unique subgroup of the correct length.

## 2. One incomplete block is false

At

```text
(q,B,p)=(9,7,2),                                      (2.1)
```

the whole window `t<=B floor(q/2)=28` is half-rank.  Exact integer Smith
normal forms give two distinct positive residual degrees:

```text
t=23:
(D_7(23),D_7(24),D_8(23),D_8(24))=(12,17,12,16),
(alpha_7,alpha_8,g,beta,eta)=(5,4,1,0,1);             (2.2)

t=27:
(D_7(27),D_7(28),D_8(27),D_8(28))=(38,46,37,44),
(alpha_7,alpha_8,g,beta,eta)=(8,7,1,0,1).             (2.3)
```

Thus a filtration through degree 28 has at least two nonzero residual
connecting pieces.  They cannot be one unique incomplete block.

This is the first such family in the checker's declared lexicographic search
`q<=9`, `B<=7`, `p<=B`.  The statement of minimality is limited to that finite
range.

## 3. Multiple Bocksteins do not add their exponents

For a cutoff `T`, assemble

```text
C_(<=T)=direct_sum_(2<=t<=T) C_t.                     (3.1)
```

It has finite presentation

```text
partial_(B,p,<=T)=diag(p^eta_2,...,p^eta_T),          (3.2)
```

with zero-length summands omitted.  Therefore

```text
exponent_p(C_(<=T))=E_(B,p,T)=max_(2<=t<=T) eta_t.    (3.3)
```

For (2.1)-(2.3), the nontrivial part of (3.2) is `diag(2,2)`.  Its order has
valuation two, but its exponent is only two, with `p`-exponent one.  Counting
the two connecting events would overcharge.

This is the precise multi-level analogue of the earlier `+1,-1,+1` warning:
annihilator accounting uses the largest invariant factor, not total length.

## 4. Exact annihilator criteria

The `p`-part of `lcm(1,...,T)` is `p^floor(log_p T)`.  Hence

```text
lcm(1,...,T) kills C_(<=T)
 iff E_(B,p,T)<=floor(log_p T).                        (4.1)
```

Likewise,

```text
p^ceil(log_p T) kills C_(<=T)
 iff E_(B,p,T)<=ceil(log_p T).                         (4.2)
```

For a single terminal degree, (4.2) is exactly

```text
g_B(T)<=beta_T+ceil(log_p T).                         (4.3)
```

Thus constructing (3.2) does not by itself prove the estimate; it identifies
the precise annihilator that must be bounded.  A one-lcm proof would establish
the stronger floor-log form.

In the bounded half-rank scan

```text
2<=q<=12, 2<=B<=10, p<=B, t<=B floor(q/2),            (4.4)
```

every terminal residual satisfies the floor-log bound.  The extremal residual
is

```text
(q,B,t,p)=(12,10,55,3), eta_t=3=floor(log_3 55).      (4.5)
```

This is finite evidence only.  It is not a proof of (4.1).

## 5. Corrected sufficient lemma

### Half-rank Newton multi-Bockstein exponent lemma

Construct the actual falling-factorial/Hermite filtered comparison so that:

1. its degree-`t` residual homology is the cyclic group `C_t` in (1.3);
2. the strict complete Newton pieces identify the subgroup `N_t` with the
   factorial diagonal of length `min(beta_t,g_B(t))`;
3. the total residual presentation is chain-equivalent over `Z_p` to (3.2);
4. every nonzero invariant factor of (3.2) divides `p^ceil(log_p T)` for
   degrees `t<=T` in the half-rank window.

Items 1 and the invariant-factor model are proved by the kernel-lattice
description.  Item 2 is the unresolved filtered strictness identification.
Item 4 is the unresolved annihilator bound.  This corrected lemma permits
several incomplete-degree connecting maps but prevents their costs from being
summed.

An equivalent stronger target replaces item 4 by divisibility by
`lcm(1,...,T)`.  The finite scan supports it, but no general proof is claimed.

## 6. Status

Proved or disproved:

```text
- explicit degreewise cyclic residual matrices (1.4);
- the unique-Bockstein assertion is false;
- the total residual annihilator is the maximum eta_t, not their sum;
- the p^ceil and one-lcm criteria are exactly (4.1)-(4.3).
```

Open:

```text
- realization of the Newton-paid subgroup by strict filtered steps;
- the p^ceil annihilator in general;
- the stronger one-lcm annihilator in general;
- Schanuel's conjecture.
```

## 7. Reproduction

Run:

```powershell
python computations/check_t4_multibockstein_lcm_annihilator.py
```

