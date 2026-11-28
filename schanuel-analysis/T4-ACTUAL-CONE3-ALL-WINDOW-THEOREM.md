# Actual conormal `Cone(3)` for every production window

Date: 2026-11-26

## 1. Theorem

For every integer `q>=0`, let

```text
d_2,q -> d_1,q : Tot_2(q) -> Tot_1(q) -> Tot_0(q)
```

be the actual labelled conormal/four-face totalization for
`I=(V-U^2,W-UV)` at `(U,V,W)=(3,9,27)`, with the existing production
labels.  Let `rho_0,q` be scalar evaluation at the node `3`, supported on
the constant four-face component.  Then there is a primitive integral row
`rho_1,q` such that

```text
rho_0,q d_1,q = 3 rho_1,q,
rho_1,q d_2,q = 0.                                  (1.1)
```

Thus every window has the same unique minimal primitive target

```text
G: Z --3--> Z.                                      (1.2)
```

The rows are natural under literal low-degree window inclusions.  Under
diagonal translation `(s,t)->(s+1,t+1)`, both target degrees scale by three.

## 2. Formula proof

The first specialized conormal cell is

```text
c_1=(3,-9,0,0,-3,9)
   =3 eta,       eta=(1,-3,0,0,-1,3).               (2.1)
```

Every degree-one conormal block of `d_1,q` is a genuine production column
multiplied by `c_1`.  Define

```text
rho_1,q|_(s,m,k)=lambda_q Phi_(s,m,k) eta            (2.2)
```

on the constant four-face component and zero on the other degree-one
component.  Equations (2.1)--(2.2) prove the first identity in (1.1) entry
by entry for arbitrary `q`.  The conormal identity `c_1 c_2=0` and signed
tensor totalization prove the second.  Equivalently, use `d_1,q d_2,q=0`
and cancel three in the torsion-free target.

The row is primitive: on `(s,m,k)=(0,0,0)`, the production evaluation is
one and the first entry of `eta` is one.  The row `rho_0,q` is primitive as
well.  Since `rho_0,q d_1,q` has content three, every primitive rank-one
factorization has differential `3`, up to signs.  This proves minimality and
uniqueness of (1.2).

## 3. All-window naturality

Production locality leaves old labelled columns unchanged when `q` grows,
while (2.2) is cutoff-independent.  Hence restriction to old labels gives
literal inclusion naturality for every `q`, without extrapolating from a
bounded scan.

Simultaneous translation preserves production coefficients because they
depend on `t-s`.  Evaluation at node three gains a factor three, so both
`rho_0` and `rho_1` gain that factor.  Multiplication by three in both
degrees of `Cone(3)` is therefore the translated target map.

## 4. Boundary

This closes the outer `for every q` quantifier only for the scalar evaluated
chain.  It does not construct the torsion-free coordinate map
`C_0/B^sat -> L_q`, the arbitrary-prime `P_N,C_N,R_N`, or the weighted T2
Gram.  `UniversalActualSaturatedEndpoint`, CRC-1, Gate I and Schanuel remain
open.

## 5. Verification

`computations/t4_actual_cone3_all_window.py` checks the cutoff-independent
local formulas, primitive contents, representative literal inclusions and
diagonal translations.  The all-window proof is the formula argument above.

