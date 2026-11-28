# T2 odd central-defect Ore theorem

Date: 2026-11-26

## 1. Theorem

Put `B=2j-1`, `j>=3`, and use the fixed charts

```text
m_A(j)  = det [K;A]_(0,1,6,7),
m_C(j)  = det [K;C]_(0,1,8,9),
m_AC(j) = det [K;A;C]_(0,1,6,7,8,9).               (1.1)
```

Define

```text
S=48j^6-144j^5+186j^4-132j^3+54j^2-12j+1,
H=18j^4-36j^3+18j^2-1,
E=84j^2-84j+17.                                    (1.2)
```

Then the following are exact identities in `Q(j)`:

```text
m_A = -64 (8j^2-4j+1) E S
      / [9 j^3 (j-1)^2 (8j^2-12j+5) H],            (1.3)

m_C = -64 (4j-1) (6j^2-3j+1) E S
      / [9 j^4 (j-1) (4j-3) (6j^2-9j+4) H],        (1.4)

m_AC = -64 (4j-1) (6j^2-3j+1) (8j^2-4j+1) E S
       / [9 j^2 (j-1)^3 (4j-3) (6j^2-9j+4)
          (8j^2-12j+5) H].                         (1.5)
```

All factors in (1.3)--(1.5), apart from the displayed minus sign, are
positive for every real `j>=3`.  Hence all three fixed minors are strictly
negative for every admissible integer `j`.  The stack ranks are therefore

```text
rank[K;A]=4,       rank[K;C]=4,       rank[K;A;C]=6,                 (1.6)
```

and the odd central defect activates the terminal `C_1 wedge C_3` bundle
with rank four for every odd `B>=5`.

## 2. Fraction-free proof

Let

```text
X_j=-L_j^(-1)R_j,
L_j=[A(j,2j-2),A(j,2j-1)],       R_j=A(j,2j).        (2.1)
```

The moving frame `[section, kernel flag]` has determinant `4`; its four
inverse rows belonging to `C_1,C_3` are constant.  Write each minor as
`det(H_j X_j G_j)`, where `H_j` selects the two compatibility rows and the
required constant terminal rows, while `G_j` contains only the chart columns
of the gauged source frame.

After clearing the explicit powers of `j` and the section denominator

```text
d(e)=9e^4-36e^3+36e^2-8,                            (2.2)
```

Schur complementation gives the fraction-free identity

```text
det [[L_j,R_j G_j],[H_j,0]]
 = det(L_j) det(H_j X_j G_j).                       (2.3)
```

The two four-row charts produce sparse `24 x 24` bordered matrices; the
six-row chart produces a sparse `26 x 26` matrix.  Exact domain elimination
factors their determinants and, after division by `det L_j` and the clearing
factors, gives exactly (1.3)--(1.5).  No symbolic `10 x 10` coordinate
transfer and no interpolation are used in the proof.

For example, the three bordered determinants factor as

```text
N_A  = -1024/6561 j^47 (j-1) (2j-1)^3 (4j-3)^2
       (4j^2-6j+3)(6j^2-9j+4)(8j^2-4j+1)
       (24j^2-36j+13) E H^3 S,

N_C  = -1024/6561 j^46 (j-1)^2 (2j-1)^3 (4j-3)(4j-1)
       (4j^2-6j+3)(6j^2-3j+1)(8j^2-12j+5)
       (24j^2-36j+13) E H^3 S,

N_AC = -65536/6561 j^56 (2j-1)^3 (4j-3)(4j-1)
       (4j^2-6j+3)(6j^2-3j+1)(8j^2-4j+1)
       (24j^2-36j+13) E H^5 S.                     (2.4)
```

These identities are the characteristic-zero certificates that were missing
from the earlier interpolation audit.

## 3. Ore form and initial values

Write the reduced right side of (1.3), (1.4), or (1.5) as `p_i(j)/q_i(j)`.
Each minor satisfies the explicit first-order Ore identity

```text
q_i(j+1) p_i(j) m_i(j+1)
 - p_i(j+1) q_i(j) m_i(j) = 0.                     (3.1)
```

The nonzero initial values are

```text
m_A(3)  = -6078052688/6446061,
m_C(3)  = -100835890496/131593977,
m_AC(3) = -1537747330064/599483673.                 (3.2)
```

Equations (3.1)--(3.2) are a complete order-one recurrence certificate.
There are no singularities on `j>=3`, by the positivity used in Section 1.

## 4. Scope

This proves all-parameter terminal nonvanishing for the odd defect branch.
It does not treat the even defect-plus-recovery branch, prove full
28-dimensional image matching, identify a minimum lattice denominator or a
BIR index, or close Gates E and H.

## 5. Checker

Run

```text
python computations/t2_defect_odd_ore_identity.py
```

The checker constructs only the three sparse bordered determinants, verifies
(1.3)--(1.5), checks (3.1)--(3.2), and proves factor positivity after the
shift `j=t+3`.
