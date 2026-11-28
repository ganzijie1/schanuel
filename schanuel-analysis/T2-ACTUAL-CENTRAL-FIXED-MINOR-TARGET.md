# T2 actual central transversality: fixed-minor target

Date: 2026-11-26

## 1. Outcome

The actual central condition has already been reduced exactly to

```text
D_B tau_B != 0  <=>  rank(K_B U_B)=2.
```

There is now a still smaller candidate certificate.  Put

```text
M_B=K_B U_B,                 m_B=det(M_B[:,{0,1}]).       (1.1)
```

Exact computation on the discovery interval `5<=B<=24` gives

```text
m_B<0.
```

Consequently the sharp all-parameter target is

```text
ALL-B SIGN TARGET: OPEN:  m_B<0 for every integer B>=5.   (1.2)
```

If (1.2) is proved, then `rank(M_B)=2`, hence the first actual central
nonvanishing condition follows for every `B`.  The computation on
`5<=B<=24` is FINITE DISCOVERY ONLY.  A fixed minor does not prove itself,
and no interpolation or eventual-sign claim is made here.

## 2. Exact graph-coordinate formula

Whenever the actual four-plane is in the chart used by the canonical frame,

```text
U_B = [ I_4 ]
      [ X_B ],                       X_B in Mat_(6 x 4)(Q),
```

split the two defect covectors as

```text
K_B=[K_B^L | K_B^R]
```

with widths four and six.  Then, without approximation,

```text
K_B U_B = K_B^L+K_B^R X_B,                           (2.1)
m_B=det((K_B^L+K_B^R X_B)[:,{0,1}]).                 (2.2)
```

Thus the previous moving-Grassmannian problem is reduced to two columns of
one rational graph transform.  A uniform proof must also establish that this
chart remains legal, or replace (2.2) by its homogeneous Pluecker version at
any possible chart boundary.

Writing the first two columns of `M_B` as

```text
[a_B b_B]
[c_B d_B],
```

one has the exact factorization, when `a_B b_B` is nonzero,

```text
m_B=a_B b_B (d_B/b_B-c_B/a_B).                       (2.3)
```

For `B>=6` in the discovery interval, `a_B b_B<0` and the ratio gap in
(2.3) is positive.  The exceptional initial value `B=5` still has `m_5<0`
but uses the opposite pair of factor signs.  This points to a parity-aware
interval invariant for the graph/Riccati orbit, not a global positive
Grassmann cone.

## 3. What remains to be proved

Any one of the following would close (1.2):

1. a parity-separated rational/Ore recurrence for `m_B`, together with a
   proof that its leading coefficients never vanish and a sign invariant;
2. an interval cone for the two projective ratios in (2.3), propagated by
   the actual graph transforms from the top cap to the defect;
3. a subtraction-free or sum-of-squares formula for `-m_B` after extracting
   explicit positive gauge factors.

The known full-compound signed-cone obstruction does not refute these
possibilities: (1.2) asks for one scalar pairing on the actual orbit, not
one-signedness of every ambient minor.  Conversely, ambient rank, local odd
Ore determinants, and finite sign stability do not imply (1.2).

The first direct search is recorded in
`T2-ACTUAL-CENTRAL-FIXED-MINOR-RECURRENCE-AUDIT.md`.  It excludes, on exact
finite data with held-out capacity, the displayed low-order scalar Ore
templates and refutes the tempting narrow quadratic lower barriers.  It also
isolates wider parity-separated projective intervals that survive the tested
window.  These are candidate invariants only.  Because changing `B` changes
both the top cap and the intervening transfers, the next derivation must use
an augmented or nonlocal parity state rather than treating `B -> B+2` as one
ordinary local transfer.

## 4. Reproducer

Run

```text
python computations/t2_actual_central_fixed_minor_target.py
```

The default checker repeats only `5<=B<=12` to keep memory and runtime
bounded.  It verifies (2.1), (2.3), the negative fixed minor on that finite
window, and explicitly records that the all-`B` sign is unproved.
