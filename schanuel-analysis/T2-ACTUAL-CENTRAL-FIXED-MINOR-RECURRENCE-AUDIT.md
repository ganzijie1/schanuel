# T2 actual central fixed minor: recurrence and interval audit

Date: 2026-11-26

## 1. Outcome

The fixed-minor target remains open:

```text
m_B = det((K_B U_B)[:,{0,1}]) < 0 for every B >= 5.       (1.1)
```

This audit finds a useful parity normalization and two sharp finite-search
boundaries, but no all-`B` proof.

* Exact finite computation gives `m_B<0` for `5<=B<=22`.
* For `B>=6` in that window, parity normalization makes all four entries
  positive and turns (1.1) into an order relation between two positive
  projective ratios.
* No nonzero scalar Ore recurrence is present in the tested low-order boxes
  listed in section 4, separately for `m_B` and for the ratio gap.
* A natural narrow interval centered on the apparent quadratic main term is
  false: its odd branch first fails at `B=19`, and its even branch first fails
  at `B=22`.
* A wider pair of disjoint one-sided intervals survives through `B=22`; it is
  a candidate invariant only, not a theorem.

The all-parameter sign and chart-legality statements are therefore still
unproved.

## 2. Exact parity normalization

Write

```text
K_B U_B[:,{0,1}] = [a_B b_B]
                    [c_B d_B].                            (2.1)
```

For `B>=6`, put `s_B=(-1)^(B+1)` and define

```text
A_B =  s_B a_B,       B_B = -s_B b_B,
C_B =  s_B c_B,       D_B = -s_B d_B.                    (2.2)
```

On the exact discovery window `6<=B<=22`,

```text
A_B,B_B,C_B,D_B > 0.                                    (2.3)
```

The determinant and ratio gap become

```text
m_B = B_B C_B - A_B D_B,
g_B = D_B/B_B - C_B/A_B,
m_B = -A_B B_B g_B.                                     (2.4)
```

Thus, once (2.3) is proved uniformly, the target is exactly

```text
C_B/A_B < D_B/B_B.                                      (2.5)
```

This is a smaller positive-quadrant Riccati target.  It is not a positive
Grassmannian claim about all ambient minors.  The exceptional value `B=5`
has `m_5<0`, but its unnormalized ratio gap is negative and must be discharged
as an initial case.

## 3. Finite interval experiment and its exact failure boundary

Use `B=2j-1` on the odd branch and `B=2j` on the even branch.  The observed
quadratic centers are

```text
L_odd(j)  = 2j^2-3j,
L_even(j) = 2j(j+1).                                    (3.1)
```

The tempting lower inequalities

```text
L_odd(j)  < C_B/A_B,
L_even(j) < C_B/A_B                                     (3.2)
```

are false.  Exact rational comparison shows:

```text
odd:  (3.2) holds for B=7,9,...,17 and first fails at B=19 (j=10);
even: (3.2) holds for B=6,8,...,20 and first fails at B=22 (j=11).  (3.3)
```

Therefore no proof may use the center as a persistent lower barrier.

The following asymmetric separation survives every exact sample tested:

```text
odd B=2j-1, j>=4:
    C_B/A_B < L_odd(j)+1,
    D_B/B_B > L_odd(j)+2;

even B=2j, j>=3:
    C_B/A_B < L_even(j)+1/2,
    D_B/B_B > L_even(j)+3/4.                             (3.4)
```

If (2.3) and (3.4) were proved for all parameters, they would give
`g_B>1` on the odd branch and `g_B>1/4` on the even branch.  At present (3.4)
is **FINITE CANDIDATE ONLY** on `6<=B<=22`.  In particular, fitting the
quadratic centers is not a derivation of their all-`B` relevance.

## 4. Low-order recurrence falsification

For one parity, write the sequence as `y_j`.  The tested Ore template is

```text
sum_(i=0)^r p_i(j) y_(j+i) = 0,       deg p_i <= d,       (4.1)
```

with rational polynomial coefficients.  Nine exact terms are used on each
parity branch:

```text
odd:  B=5,7,...,21;
even: B=6,8,...,22.                                     (4.2)
```

For both `y_j=m_B` and `y_j=g_B`, the coefficient matrices have full column
rank in all of the following boxes:

| order `r` | degree bound `d` | equations | unknown coefficients | result |
|---:|---:|---:|---:|---|
| 1 | 0 | 8 | 2 | no nonzero recurrence |
| 1 | 1 | 8 | 4 | no nonzero recurrence |
| 1 | 2 | 8 | 6 | no nonzero recurrence |
| 1 | 3 | 8 | 8 | no nonzero recurrence |
| 2 | 0 | 7 | 3 | no nonzero recurrence |
| 2 | 1 | 7 | 6 | no nonzero recurrence |
| 3 | 0 | 6 | 4 | no nonzero recurrence |
| 4 | 0 | 5 | 5 | no nonzero recurrence |

This is a finite exact nonexistence statement for the displayed ansatz, not a
claim that the sequence is non-holonomic.  For example, order two and degree
two has nine unknowns but only seven equations in (4.2), so the system is
underdetermined and cannot be falsified by this window.  Likewise a guessed
recurrence with poles, a larger order/degree, or additional state variables is
not excluded.

In particular, the first-order hypergeometric/Ore mechanism that proved the
local odd terminal bundles does not reappear for this actual top-cap orbit in
degree at most three.

## 5. Why a direct `B -> B+2` one-step proof is not yet available

The pre-defect four-plane for `B+2` is not obtained from the one for `B` by
one naive regular local step in the common ten-dimensional chart: exact tests
on `B=5,...,13` give rank eight for the juxtaposed candidate image and target
planes.  Changing `B` also changes the top cap and the number and labels of
intervening transfers.  Hence a Riccati proof must propagate a larger
top-cap-to-defect state or derive a genuine parity transfer; it cannot simply
reuse the local bulk step as the parameter recurrence.

This observation explains why the scalar terms are more complicated than the
known local Ore determinants.  It is finite structural evidence and does not
exclude a conjugated, augmented, or nonlocal `B -> B+2` transfer.

## 6. Exact next target

The smallest surviving route is a parity-separated interval theorem for the
actual normalized two-column state:

```text
FixedMinorRiccatiInterval

For every odd j>=4 and even j>=3:
  (i)  the fixed graph chart is legal;
  (ii) A_B,B_B,C_B,D_B are strictly positive;
  (iii) the corresponding two inequalities in (3.4) hold.
```

A proof should derive (iii) from an augmented rational transfer whose cone
contains the actual top-cap initial state.  Its leading denominators must be
shown nonzero on the full integer range.  The quadratic center may be used as
an upper barrier for `C/A`, but section 3 proves that it cannot be used as the
lower barrier suggested by the early data.

An alternative scalar recurrence remains possible only outside the exact
low-order boxes of section 4.  Any discovery search there must reserve more
exact terms than unknown coefficients and validate on held-out terms.

## 7. Evidence boundary

```text
Proved exactly for each computed B:
  graph identity, parity normalization, rational ratio comparisons,
  determinant factorization, and the finite recurrence-matrix ranks.

Not proved:
  fixed-chart legality for all B,
  sign normalization for all B,
  candidate intervals (3.4) for all B,
  any scalar recurrence outside the tested boxes,
  or m_B<0 for all B.
```

Current status: `ALL-B SIGN TARGET: OPEN`.

