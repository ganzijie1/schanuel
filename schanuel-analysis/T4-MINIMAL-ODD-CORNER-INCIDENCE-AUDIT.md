# Minimal odd corner incidence: formal candidate and provenance no-go

Date: 2026-11-26

## Verdict

There is a unique coefficient-size-minimal way to kill the persistent
top-collar `Z/2` class at the level of bare complexes: add a generator whose
boundary is the unit coordinate

```text
e_(q+2,1,2).                                         (0.1)
```

For a family natural under growing windows, old absolute labels must remain.
The minimal cumulative candidate is therefore

```text
C_q=<c_d : 3<=d<=q+2>,
partial c_d=e_(d,1,2),
C_q -> C_(q+1), c_d |-> c_d.                         (0.2)
```

This candidate has column `l1` norm one, is evaluation-zero, is compatible
with every audited adjacent-window map, and its signed window mapping cone
has square zero.  On the five-direction top collar it changes Smith form
`diag(1,2)` to `diag(1,1)`.

The complete repaired R image contains a sharper fact hidden by the collar
projection.  If `e=e_(q+2,1,2)`, then

```text
e,2e,4e notin im_Z(P_R,q),       8e in im_Z(P_R,q),
e in im_Q(P_R,q).                                      (0.3)
```

Thus `e` has exact order eight in the complete image-lattice quotient for
every `q>=1`; the collar `Z/2` is only its projected shadow.  Sections 1.2
and 1.3 give an explicit boundary and a mod-eight character proving the
all-window statement.  The `q=1,...,6` HNF computations are retained only as
an independent regression.

However, (0.2) does **not** come from the currently emitted geometry.  Every
genuine production coefficient in a row `(t,1,2)` is even.  Relation
resolution maps factor through production; the existing four-face complex is
a product deformation retract; and a window edge has the form
`e_d-e_d(next)`.  Modulo two, total mass along the persistent absolute-label
orbit vanishes on all those generators but equals one on (0.1).  Hence no
integral combination of the existing relation/four-face/production/window
incidences can produce (0.1).

Thus the formal odd candidate passes all linear-algebra interfaces but fails
provenance.  It cannot be inserted into the Schanuel endpoint without a new
geometric operator.

## 1. Minimal formal candidate

The residual top class is represented by the colour-one, ordinary-jet-two
coordinate after the primitive colour-zero pivot is removed.  Any column
killing its projected `Z/2` class must have odd coefficient in this
coordinate.  In the full lattice, a coefficient coprime to eight is needed
to kill the order-eight refinement.  Its integer `l1` norm is therefore at
least one, and (0.1) attains both bounds.

The retained evaluation consumer is supported on `(colour,jet)=(0,0)`:

```text
epsilon_(u0=3)(t,c,j)=3^t if (c,j)=(0,0), else 0.
```

Consequently `epsilon partial c_d=0`.  Appending (0.2) to the existing
two-term production complex gives a literal complex: the degree-zero
outgoing differential is zero, so `d^2=0` exactly.

For `q=1,...,4`, the checker computes the full Smith form both before and
after appending (0.2).  The full matrix still has other two-primary factors;
the claim is only that the selected persistent top-collar factor changes

```text
(1,2) -> (1,1).                                      (1.1)
```

No claim that this formal candidate removes every R-face Ext obstruction is
made.

### 1.1 Full order-eight refinement and saturation ownership

Exact column-Hermite membership tests prove (0.3) for `q=1,...,6`.  Appending
the top unit column to the full matrix replaces its unique displayed Smith
factor `8` by a unit; it does not merely change the projected factor `2`.

Let `L_q=im_Z(P_R,q)` and `L_q^sat=(L_q tensor Q) intersect Z^(rows)`.  Since
`e` lies in the rational span, primitive saturation necessarily contains
`e`.  Saturation can therefore realize the formal unit direction, but it is
not a provenance-free construction:

```text
<L_q,e>/L_q has exact order 8.                         (1.2)
```

The factor eight is owned by the **complete repaired R image lattice in this
specific direction**.  It is not the top-collar factor two, not the common
B/R row-lattice saturation factor two, and not a free four-face unit.  Any
endpoint using saturation must charge this index once in its adjacent Smith
ledger and transport the same saturated lattice through evaluation and the
metric comparison.  Evaluation itself causes no conflict because
`epsilon(e)=0`.

### 1.2 Explicit all-window boundary for `8e`

At `q=1`, the following fourteen-term source vector has boundary
`8 e_(3,1,2)`:

```text
(0,0,0):-14   (0,0,1): 15   (0,0,2): 32
(0,1,0): 14   (0,1,1):-15   (0,1,2):-32
(1,0,1): -6   (1,0,2): 10
(1,1,1): -9   (1,1,2):  5
(0,0,4): -6   (0,0,5): -7   (0,1,3):23
(1,2,1):  1.                                         (1.3)
```

Call this vector `v`.  For general `q`, add `q-1` to the source-degree
coordinate of every label in (1.3), obtaining `tau_(q-1)v`.  Every displayed
label belongs to the repaired R source: the ordinary labels lie in the final
old layer and the four higher-mode/order labels are translations of the
literal repair template.

Production is translation covariant in source and target degree.  Moreover,
the source offsets in (1.3) are only zero and one, and target jet is at most
two.  Hence translating the `q=1` identity creates no output below degree
`q-1` or above degree `q+2`.  It follows exactly that

```text
P_R,q (tau_(q-1)v) = 8 e_(q+2,1,2)                 (1.4)
```

for every `q>=1`.  The preimage has fixed support 14 and fixed `l1` norm
`189`; no growing-window solve is used.

### 1.3 Mod-eight character excluding `e,2e,4e`

Define a row functional on the complete repaired R target by

```text
lambda_q
 =3 e^*_(q+1,1,1) + e^*_(q+2,1,2)    modulo 8.     (1.5)
```

A source of degree below `q` cannot reach either row in (1.5), because their
target jets are respectively one and two.  For a final-layer source
`(q,m,k)`, the production formula gives

```text
lambda_q Phi(q,m,k)
 =3*2^m*m + 2^m*m^2
 =2^m m(m+3).                                       (1.6)
```

This is divisible by eight: check `m=0,1,2`, while `m>=3` contains the
factor `2^m`.  The result is independent of `k`, so (1.6) covers old columns,
every added repair column and every Spencer-closure column.  Therefore

```text
lambda_q P_R,q =0 modulo 8,
lambda_q(e_(q+2,1,2))=1 modulo 8.                   (1.7)
```

If `a e` were an integral boundary, (1.7) would force `8|a`.  Together with
(1.4), this proves that the residual unit has exact order eight for every
window.

## 2. Adjacent-window naturality and the corner sign

The actual repaired target transition sends every old active label by
identity:

```text
T_q e_(d,1,2)=e_(d,1,2),  3<=d<=q+2.                (2.1)
```

Let `I_q:C_q->C_(q+1)` be the coordinate inclusion.  Exact matrices give

```text
T_q partial_q = partial_(q+1) I_q.                   (2.2)
```

Equation (2.2) is the mixed square needed for the signed mapping-cone
totalization, so the adjacent-window total differential squares to zero.
The new window contributes only `c_(q+3)`.  This is why a single moving
top generator is not natural: it would send the old top label to a different
absolute label.

The checker verifies (2.1)-(2.2) for `q=1->2,2->3,3->4`, together with the
already established naturality of the literal production differential.

## 3. Exact production parity obstruction

For a production source `(s,m,k)` and target `(t,1,2)`, the entry is

```text
2^m binom(2,t-s) m^(t-s) (k)_(2-t+s).                (3.1)
```

Every nonzero value of (3.1) is even:

* if `m>=1`, it contains `2^m`;
* if `m=0` and `t-s>0`, it vanishes;
* if `m=0` and `t=s`, it is `k(k-1)`.

Therefore the projection of the entire integral production image to every
`(t,1,2)` row is contained in `2 Z`.  Adding more genuine production labels,
larger modes, larger Euler orders, or more translated cells cannot change
this conclusion.

Every currently emitted relation-resolution or Koszul corner first maps to
the production source and then through (3.1).  Its projected coefficient is
also even.  Hence the odd unit (0.1) is not a missing column within the
existing production-label pool.

## 4. Window and product-face no-go

Reduce modulo two and follow one persistent absolute label through all later
windows.  Define `mu` to be the sum of its coordinates over those window
copies.  Then:

```text
mu(production/relation boundary)=0,
mu(e_d-e_d(next))=0,
mu(e_d)=1.                                           (4.1)
```

The existing product four-face complex does not evade (4.1).  Its integral
deformation retraction onto the production complex sends every product-face
boundary to an existing production boundary.  Thus it also has zero `mu`.

Equation (4.1) is an exact provenance obstruction: the singleton unit column
is outside the integral geometric closure generated by

```text
production + relation resolution + product four-face + window differences.
```

A terminal-window cap could create a singleton endpoint, but it moves when
the window grows and violates (2.2); it is not an all-window natural
supplier.

## 5. Consequence

The smallest possible new supplier must change the geometry, not merely add
more cells of the existing types.  It must include an operator whose
projection to `(t,1,2)` has odd parity and whose second face supplies the
anticommuting correction required by (2.2).  Possible sources would be a
non-product divided-power/Bockstein corner or an odd comparison map not
factoring through the present production matrix.  Neither is presently
constructed.

```text
minimal formal odd candidate                         PROVED;
candidate evaluation compatibility                   PROVED;
candidate adjacent-window naturality                 PROVED (q=1..4 regression);
candidate signed mapping-cone d^2=0                  PROVED (q=1..4 regression);
top-collar Smith (1,2)->(1,1)                        PROVED (q=1..4);
full residual unit has exact order 8                 PROVED for all q>=1;
explicit 14-term boundary for 8e                     PROVED for all q>=1;
mod-eight character excludes e,2e,4e                 PROVED for all q>=1;
saturation contains the unit but owns index 8        PROVED;
production/relation parity no-go                     PROVED for all labels;
product-face/window geometric-closure no-go          PROVED;
typed non-product corner provenance                  OPEN;
CRC-1, Gate I, Schanuel conjecture                    OPEN.
```

## Verification

Run

```text
python computations/t4_minimal_odd_corner_incidence_audit.py
```

It emits `T4_MINIMAL_ODD_CORNER_INCIDENCE_AUDIT=PASS`.
