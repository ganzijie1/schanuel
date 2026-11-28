# T4 actual multinode Vandermonde return audit

Date: 2026-11-27

## 1. Verdict

Multinode coefficient evaluation removes the scalar rank obstruction at the
finite linear-algebra level.  For any `r` distinct integer nodes
`tau_0,...,tau_(r-1)`, the actual T4 packet from
`T4-ACTUAL-SIMULATED-MULTIPLICITY-PACKET-AUDIT.md` satisfies

```text
Lambda_tau M [z_0 ... z_(r-1)] = 3 V_tau,
(V_tau)_(i,s)=tau_i^s.                                (1.1)
```

Thus

```text
det(3V_tau)=3^r product_(i<j)(tau_j-tau_i) != 0.       (1.2)
```

Every leading prefix is nonzero when the nodes are introduced without
repetition.  This is an honest finite multinode determinant, not a sum of
scalar bounds.

It does **not** currently give the simulated-multiplicity return required by
Gate I.  There are two independent gaps.

1. Existing production formulas make every fixed integer `tau` a legitimate
   coefficient-evaluation row, but the current Common--Roy record declares
   the single node `tau=3`.  No all-window theorem places a growing set of
   distinct `tau_i` in the same Waldschmidt small-value box, through the same
   arbitrary-relation descent and weighted endpoint.
2. Even if such nodes are granted, interpolation back to the coefficient
   endpoint has top-exterior/resultant index `det V_tau`.  This need not be
   the smallest common denominator of all inverse coordinates, but removing
   it on the determinant line removes precisely the Vandermonde valuation.
   Retaining it produces a new
   rank-`r` determinant certificate, not the original rank-one common integer
   `a_q=3`.  No based map sends this determinant to that same integer while
   retaining rank `r`.

```text
FINITE_MULTINODE_MATRIX_3V: PROVED
FINITE_PREFIX_NONVANISHING: PROVED
GROWING_NODES_IN_SAME_COMMONROY_BOX: OPEN
ARBITRARY_RELATION_MULTINODE_DESCENT: OPEN
VANDERMONDE_TOP_EXTERIOR_RETURN_INDEX: EXACT
RETURN_TO_ORIGINAL_A_Q_EQUALS_3: IMPOSSIBLE AT RANK R_GE_2
NEW_RESULTANT_CERTIFICATE_CONSUMER: OPEN
GATE_I: OPEN
SCHANUEL_PROVED: FALSE
```

The excluded Masullo manuscript is not used, cited or mined.

## 2. Exact finite theorem on the actual endpoint

For `0<=s<r<=q+1`, the actual shifted certificate vectors satisfy

```text
M_q z_s=3E_s.
```

For any integer `tau`, the already proved production-evaluation row is

```text
lambda_tau(E_s)=tau^s.
```

Stacking the rows gives (1.1).  No model matrix has been substituted: both
`M_q`, the labelled vectors `z_s`, and all evaluation rows are the literal
actual production/four-face endpoint.  Formula (1.2) proves the all-finite-`r`
statement whenever those rows are admitted.

For the arithmetic-progression model `tau_i=i`,

```text
det V=product_(k=1)^(r-1) k!,
SNF(V)=diag(0!,1!,..., (r-1)!),
SNF(3V)=diag(3*0!,3*1!,...,3*(r-1)!).                 (2.1)
```

This family is an exact height benchmark; it is not asserted to be the
declared Roy orbit.

For the natural geometric-orbit candidate

```text
tau_i=3*2^i,
```

equation (1.2) gives

```text
v_3(det(3V))
 = r + binom(r,2)
   + sum_(d=1)^(r-1) (r-d) v_3(2^d-1).               (2.2)
```

The first two terms already grow quadratically.  The checker computes exact
Smith forms for `r<=7`.  This proves only the finite matrix claim.  Whether
the nodes `3*2^i` are simultaneously legal on the same relation-descended
Common--Roy object is not supplied by the fixed-row formula.

## 3. Exact return/resultant dichotomy

Let `V=V_tau`.  Since the nodes are distinct,

```text
adj(V) (3V)=3 det(V) I_r.                             (3.1)
```

There are only two ways to read (3.1).

* Use the adjugate and divide by `det(V)` to return to the based coefficient
  directions.  This common denominator need not be coordinate-minimal, but
  its top-exterior comparison has exactly the Vandermonde/resultant index,
  so that part of (1.2) is a determinant-line return cost, not net
  multiplicity gain.
* Keep the integral adjugate identity.  Its endpoint certificate is then the
  rank-`r` determinant `det(3V)`.  It is a new resultant certificate.  It is
  not the oriented rank-one ideal
  `M_q(S_q) intersect Q E_0=3 Z E_0`.

Collapsing the `r` evaluation outputs to the original scalar evaluation has
rank at most one.  Its `r`-th exterior power vanishes for `r>=2`, exactly as
in the scalar audit.  Therefore no integral or rational source mixing can
both retain (1.2) and return it to the same rank-one integer `a_q=3`.

This does not rule out changing the final consumer to a genuinely rank-`r`
resultant/product-formula certificate.  Such a change needs a new theorem:
one common nonzero determinant formed from Roy-small samples, its finite
content and weighted metric, and a product-formula budget.  None follows
from the present rank-one CommonRoyCertificate.

## 4. Height ledger

If `|tau_i|<=T`, then

```text
log |det(3V_tau)|
 <= r log 3 + binom(r,2) log(2T),                    (4.1)
log ||lambda_tau||_infinity
 <= q log max(1,T)                                   (4.2)
```

on the full degree-`q` window.  The same determinant in (4.1) clears the
interpolation inverse.  Hence it cannot be counted as gain and omitted from
the return height.

For consecutive integer nodes, (4.1) has the sharp scale
`Theta(r^2 log r)`.  For `tau_i=3*2^i`, `log T=Theta(r)` and

```text
log |det V_tau|=Theta(r^3),
full-window row height=Theta(qr).                     (4.3)
```

On the current production tuple

```text
(t0,s1,u)=(6/5,33/50,27/20),
```

taking all `r=N^(s1+o(1))` geometric nodes would cost exponents

```text
3s1=99/50 > u,
t0+s1=93/50 > u.                                     (4.4)
```

Thus the full geometric-node repair is supercritical even before the open
relation and weighted-metric comparisons.  A thinner family
`r=N^(rho+o(1))` satisfies these two raw acceptance tests only if

```text
rho < min(u/3,u-t0)=3/20.                             (4.5)
```

This is an acceptance condition, not a proof of net gain.  In the geometric
family the fixed-prime valuation is at least quadratic in `r`, while the
Archimedean/resultant return height is cubic; raw multinode interpolation
therefore does not reproduce the favorable once-paid theta-chain accounting.

Randomly choosing distinct nodes can make `V_tau` nonsingular with high
probability, but it neither changes (3.1) nor creates a map from the new
determinant certificate to `a_q=3`.  Random analysis may help choose a
well-conditioned legal minor only after the same-object multinode consumer
has been constructed.

## 5. Reproduction and boundary

`computations/check_t4_actual_multinode_vandermonde_return.py` rebuilds the
actual endpoints, checks (1.1) for geometric nodes through `r=7`, computes
their Smith forms and valuations, verifies the adjugate return identity, and
checks the exact exponent inequalities in (4.4)--(4.5).

The checker verifies finite identities.  It deliberately does not mark the
growing nodes as Common--Roy legal and does not claim a resultant consumer.

```powershell
python computations/check_t4_actual_multinode_vandermonde_return.py
```
