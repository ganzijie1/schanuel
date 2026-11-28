# T4: Roy orbit directions versus the Schanuel relation prime

Date: 2026-11-25

## 1. Verdict

The relation prime supplied by a hypothetical counterexample to Schanuel is
not a differential-orbit prime.  These are different objects.

Let

```text
S=Q[Y_1,...,Y_ell,A_1^+-1,...,A_ell^+-1]
```

and let `p=ker(ev_(y,alpha))`, where `alpha_j=exp(y_j)` and

```text
d=dim(S/p)=trdeg_Q Q(y,alpha)<ell.                  (1.1)
```

For the axis node `e_j`, transfer of Roy's jet shift to the parameter ring
uses

```text
delta_j=partial_(Y_j)+A_j partial_(A_j).             (1.2)
```

The ring `S` has no nonzero proper ideal stable under all the `delta_j`.
Consequently the nonzero prime `p` in (1.1) cannot be tangent to the full
axis packet.  In particular,

```text
SCHANUEL_RELATION_PRIME_IS_FULL_ROY_TANGENT=false;
SL_3_AS_AN_IDEAL_LEVEL_TANGENT_CONNECTION=impossible;
FULL_AXIS_DIFFERENTIAL_CORE_OF_p=0;
FULL_AXIS_DIFFERENTIAL_ENVELOPE_OF_p=S;
DIMENSION_AFTER_CORE_REPLACEMENT=2*ell.
```

This is an obstruction theorem, not a proof of Schanuel.  It invalidates a
specific proposed implementation of T4/SL-3 and identifies the non-tangent
replacement which still has to be controlled.

## 2. What Roy's operator actually acts on

Roy's 2001 criterion uses an auxiliary polynomial `P(X_0,X_1)` and

```text
D_X=partial_(X_0)+X_1 partial_(X_1).                 (2.1)
```

At a node `m=(m_1,...,m_ell)`, put

```text
L_m=sum_j m_j Y_j,       M_m=product_j A_j^m_j,
q_(m,k)=(D_X^k P)(L_m,M_m).                          (2.2)
```

For `v in Q^ell`, define

```text
delta_v=sum_j v_j delta_j.
```

The exact chain-rule identity is

```text
delta_v q_(m,k)=(v dot m) q_(m,k+1).                 (2.3)
```

Thus a unit jet shift at node `m` can be represented by a parameter
direction only after choosing `v dot m=1`.  For the actual axis packet
`m=e_j`, the canonical choice is `v=e_j`, so all coordinate derivations
`delta_1,...,delta_ell` occur.

Equation (2.3) does not say that `D_X` acts on `S/p`.  The left side descends
to `S/p` exactly when `delta_v(p) subset p`.  Roy's paper never assumes
this: its small values are obtained by applying (2.1) before numerical
evaluation.  The relation prime is an additional object introduced by the
contradiction argument.

Primary source: Damien Roy, *An arithmetic criterion for the values of the
exponential function*, Acta Arith. 97 (2001), 183--194, especially
Conjecture 2 on pp. 183--184 and the identity on p. 194; local text
`literature/roy-2001.txt` and PDF
`literature/roy-2001-arithmetic-criterion.pdf`.

## 3. Three relation objects which must not be identified

### 3.1 The single-tuple relation prime

The actual prime is

```text
p_pt=ker(S -> C),       (Y_j,A_j) |-> (y_j,alpha_j). (3.1)
```

It is the ideal of the `Q`-Zariski locus of one tuple.  Algebraic dependence
gives its dimension, but gives no first-order identities

```text
(delta_j f)(y,alpha)=0       for f in p_pt.           (3.2)
```

Even exponential compatibility does not imply (3.2).  For example, at the
actual exponential point `(Y,A)=(1,e)`, the polynomial `Y-1` is a relation,
but `delta(Y-1)=1`.

### 3.2 The orbit-core relation ideal

For a space `W` of directions, the largest differential ideal contained in
`p_pt` is

```text
Core_W(p_pt)
 ={f in p_pt: Delta f in p_pt for every word Delta in delta_v, v in W}.
                                                               (3.3)
```

It is the ideal of the Zariski closure of the corresponding exponential
orbit.  It is stable by construction, but it is smaller than `p_pt`, so its
quotient is larger.  For the full axis space `W=Q^ell`, Section 5 proves

```text
Core_(Q^ell)(p_pt)=0.                                (3.4)
```

### 3.3 Coefficient, multiplier, and labelled-jet objects

The coefficient Koszul row, Laurent multiplier ideals, and the labelled
family `{q_(m,k)}` are not ideals of algebraic relations among `(y,alpha)`.
The shift

```text
e_(m,k) |-> e_(m,k+1)                               (3.5)
```

is a valid operation on a free labelled jet module before folding.  It does
not become a derivation of `S/p_pt` merely because (2.3) holds in `S`.
Likewise, stability of a coefficient-chart ideal or a top-symbol Koszul row
does not establish tangency of `p_pt`.

## 4. Strict counterexamples

In `Q[Y,A^+-1]`, let `delta=partial_Y+A partial_A` and

```text
f=A-Y,       p=(f).                                  (4.1)
```

Then `p` is prime, while

```text
delta f=A-1 notin (f),
delta^2 f=A,
delta^2 f-delta f=1.                                 (4.2)
```

Therefore the smallest differential ideal containing `p` is the unit ideal.
This also shows that neither primeness nor a length-one free resolution
produces a Roy connection.

For a point ideal, the failure is even more immediate:

```text
delta(Y-a)=1.                                        (4.3)
```

By contrast, one common direction can preserve nontrivial relations.  For
`ell=2` and `delta_diag=delta_1+delta_2`,

```text
delta_diag(Y_2-Y_1)=0,
delta_diag(A_2-2A_1)=A_2-2A_1.                       (4.4)
```

But `delta_1(Y_2-Y_1)=-1`.  Thus diagonal stability cannot be promoted to
the axis packet.  The actual Roy box contains all `e_j`, and the projective
cover in `T4-ROY-DIRECTION-COVER-AUDIT.md` explicitly uses them all.

## 5. Differential simplicity for the full axis packet

**Theorem.**  The only ideals of

```text
S=Q[Y_1,...,Y_ell,A_1^+-1,...,A_ell^+-1]
```

stable under every `delta_j` are `0` and `S`.

**Proof.**  Let `I` be a nonzero stable ideal and choose `0!=f in I`.
Regard `f` as a finite Laurent sum in `A_1`,

```text
f=sum_n A_1^n p_n(Y_1; other variables).
```

If the `Y_1` degrees are at most `r`, then, for a selected exponent `n`,
apply

```text
product_(m!=n) (delta_1-m)^(r+1).                    (5.1)
```

All `A_1^m` components with `m!=n` vanish.  The selected component remains
nonzero because every operator `partial_(Y_1)+(n-m)` with `n-m!=0` is
injective on a polynomial ring in `Y_1`.  Applying a sufficient power of
`delta_1-n` then removes `Y_1`.  Since `A_1` is a unit, `I` contains a
nonzero element independent of `(Y_1,A_1)`.

Repeat this argument for `j=2,...,ell`.  At the end `I` contains a nonzero
rational constant, hence `I=S`.  This proves the theorem.

Since (1.1) makes `p_pt` a nonzero proper prime, it follows immediately
that it is not stable under all axis directions.

## 6. Orbit closure and dimension cost

The analytic flow of `delta_j` is

```text
(Y_j,A_j) |-> (Y_j+t,A_j exp(t)).                    (6.1)
```

Its Zariski closure is the algebraic action

```text
(s,lambda):(Y_j,A_j) |-> (Y_j+s,lambda A_j)
```

of `G_a x G_m`.  The product action for all `j` is transitive on
`A^ell x G_m^ell`.  Consequently the orbit closure of every nonempty locus
under the full axis packet is the whole ambient variety, agreeing with
(3.4).

Replacing the actual relation prime by its full differential core changes
the quotient dimension from `d` to

```text
2ell,       dimension loss in the contradiction =2ell-d>=ell+1. (6.2)
```

The inequality uses `d<ell`.  This erases more than the entire codimension
which the Schanuel contradiction is meant to exploit.

For one rational direction, the Zariski closure of the graph flow generally
contains an additive and a multiplicative parameter and can add up to two
dimensions.  Nontrivial invariants such as (4.4) may survive.  This does not
help the current axis construction, whose directions span `Q^ell`.

The opposite replacement is equally unusable.  The differential envelope

```text
Env_W(p)=ideal(Delta f: f in p, Delta a word in W)    (6.3)
```

is the smallest stable ideal containing `p`.  Differential simplicity gives
`Env_(Q^ell)(p)=S` for every nonzero `p`; its quotient is zero.

## 7. Consequence for ideal-level and Schreyer connections

A derivation `delta` descends to `S/p` if and only if

```text
delta(p) subset p.                                   (7.1)
```

The same condition is necessary for a connection on a free resolution of
`S/p` which induces `delta` on `H_0`.  Indeed any chain connection descends
to its zeroth homology, so failure of (7.1) is already an obstruction before
Schreyer lifting or height estimates enter.

For generators `g` and a presentation differential `d_1`, the familiar
matrix equation

```text
delta(d_1)+Gamma_0 d_1=d_1 Gamma_1                 (7.2)
```

therefore cannot exist with the required augmentation for the full axis
operator on a nonzero Schanuel relation prime.  Localization, monic
Groebner bases, and acyclicity do not change this `H_0` obstruction.

The non-tangency is measured canonically by the conormal map

```text
kappa_delta:p/p^2 -> S/p,
[f] |-> delta(f) mod p.                              (7.3)
```

It is well-defined because `delta(p^2) subset p`.  A tangent connection is
equivalent to `kappa_delta=0`.  For the full packet one obtains the combined
map to `(S/p)^ell`; it is necessarily nonzero when `p!=0`.

## 8. Correct replacement for SL-3

SL-3 must not demand a tangent derivation on the actual relation quotient.
The viable target is a **non-tangent ambient Roy comparison**:

1. keep `D_X` and the labelled shift (3.5) in the ambient auxiliary/jet
   complex before quotienting by `p`;
2. use the relation resolution only as a static coefficient resolution;
3. expose every occurrence of the conormal defect (7.3) in an explicit
   mapping-cone or returned-face block;
4. prove those blocks cancel literally in the common adjacent bulk, or map
   to already available Roy-small columns;
5. require evaluation compatibility on the same integral labels.

The fourth condition is essential.  At the selected point,
`ev(delta f)` need not vanish and has no Roy small-value estimate merely
because `ev(f)=0`.  Moving `kappa_delta` to an endpoint without exact
cancellation is not a solution.

Accordingly, the corrected status is

```text
SL-3a tangent ideal/Schreyer connection on p:       IMPOSSIBLE in general;
SL-3b ambient labelled Roy shift:                   EXACT before quotient;
SL-3c non-tangent conormal mapping-cone cancellation: OPEN;
SL-3d four-face/evaluation compatibility:           OPEN.
```

The recursive localized lift in `T4-LOWER-ORDER-SPENCER-LIFT.md` can only be
used as evidence for SL-3c after literal matrices are emitted and their
induced `H_0` map is checked.  It cannot be described as a tangent
connection on `S/p`.

## 9. Exact checker

`computations/t4_roy_orbit_differential_prime.py` verifies exactly:

1. the chain-rule identity (2.3) for a nontrivial two-node polynomial;
2. the prime counterexample (4.1)--(4.2) by Groebner reduction;
3. diagonal invariance and failure of both axis directions in (4.4);
4. a constructive one-variable instance of the proof in Section 5;
5. full rank of the algebraic axis action and the dimension bound (6.2).

The finite checks validate the displayed identities.  Differential
simplicity and the arbitrary-`ell` conclusion are proved symbolically in
Section 5, not inferred from the finite test range.
