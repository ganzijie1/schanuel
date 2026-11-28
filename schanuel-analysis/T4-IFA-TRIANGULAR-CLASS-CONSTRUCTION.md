# T4/IFA construction for a weighted monic triangular class

Date: 2026-11-25

## 1. Exact scope and result

This note constructs the relation part of IFA-1--IFA-5 for a verifiable
class strictly larger than coordinate ideals.  It does not claim the
construction for an arbitrary fixed prime.

Let

```text
S=Z[U_1,...,U_d,V_1,...,V_r]
```

carry a positive integral weight.  Consider a triangular sequence

```text
g_i=V_i-f_i(U,V_1,...,V_(i-1))                       (1.1)
```

such that every `g_i` is weight homogeneous and monic in `V_i`.  Assume the
full Roy operator `D`, including its lower-weight terms, is tangent to the
ideal and comes with an emitted integral matrix

```text
D(g_j)=sum_i a_(ij) g_i,                              (1.2)
```

where the fixed polynomials `a_(ij)` have the filtration degrees required by
(1.2).  Call this the **weighted monic triangular tangent class** (WMTT).

This is a special operator--ideal pair.  It is not a model for the actual
nonzero Schanuel relation prime with all Roy axis directions at once.  The
full-axis differential-simplicity theorem in
`T4-ROY-ORBIT-DIFFERENTIAL-PRIME-AUDIT.md` shows that no such prime can be
simultaneously tangent to every `delta_j`.  WMTT remains useful as a checked
local pattern for one supplied tangent operator and its resolution.

For WMTT, the relation complex has an explicit integral Koszul resolution.
Every weighted truncation is a direct sum of complete homogeneous strands;
the lower terms of `D` map a strand only to lower strands.  Consequently:

```text
IFA-1 relation saturation ledger             constructed;
IFA-2 degreewise integral Rees resolution    constructed;
IFA-3 lower-filtered Roy chain lift          constructed;
IFA-4 adjacent relation extension            functorial and primitive;
IFA-5 relation endpoint                      zero (no new relation torsion).
```

The last two statements are stability statements: tensoring an already
constructed relation-free adjacent/four-face package with this Koszul object
adds no relation endpoint and preserves its snake consumer.  They do not
construct the relation-free T4/T2 package which remains required separately.

## 2. IFA-1: canonical saturated normal form

Successive substitution `V_i=f_i` gives

```text
S/(g_1,...,g_r) ~= Z[U_1,...,U_d].                   (2.1)
```

Because each eliminated variable is monic, division uses no denominator.
The normal monomials in the `U` variables are an integral basis and contain
the primitive constant `1`.  Weight homogeneity makes substitution preserve
the window.  Thus in every retained weighted window the normal-form rows
have unit lifts, and the raw-to-saturated inclusion has only unit Smith
factors.

This is materially stronger than primeness.  The obstruction
`(Y-2X^2)` under the ordinary total-degree filtration disappears only after
choosing the compatible weights `wt(X)=1, wt(Y)=2`; without such compatibility
the WMTT theorem does not apply.

## 3. IFA-2: degreewise exact integral Rees resolution

The monic triangular sequence is regular: after quotienting by the first
`i-1` relations, `g_i` is still monic in the new variable `V_i`, hence is a
non-zero-divisor.  Its Koszul complex

```text
K_Z(g_1,...,g_r) -> Z[U]                              (3.1)
```

is therefore exact over `Z`, not only over `Q`.  Homogeneity splits (3.1)
into exact weight strands.  Taking the direct sum of strands of weight at
most `T` proves literal strictness

```text
d(F_T K_q)=im(d) intersect F_T K_(q-1).               (3.2)
```

and gives a forward-closed finite based window.  This emits the integral
kernel/image objects required by IFA-2; no generic-freeness or localized
contraction is used.

## 4. IFA-3: the full tangent Roy lift

Equation (1.2) defines the degree-one lift by the Leibniz rule:

```text
D_1(h)=D(h)+A h.                                      (4.1)
```

On higher Koszul degrees use the induced exterior connection.  The identity

```text
D_{q-1} d_q=d_q D_q                                  (4.2)

follows directly from (1.2) and the derivation rule.  Lower-weight entries
of `A` and lower-weight terms of `D` give the required strictly lowering
blocks rather than an unspecified recursive preimage.  Since the ideal and
operator are fixed, their local coefficients have polynomial growth under
bounded multiplier/jet prolongation.  Evaluation at any integral relation
point kills every `g_i`, so the same augmentation is a chain map and fixes
`1`.

The coefficient-bound conclusion depends on the explicit fixed formulas in
(1.1)--(1.2).  It is not inferred from support or nilpotence alone.

## 5. IFA-4: functorial adjacent windows

Let `K_<=T` be the direct sum of complete weight strands through `T`.  Then

```text
K_<=T = K_<=T-1 direct_sum K_T                         (5.1)
```

as ordered based groups, and both summands are subcomplexes for the
homogeneous relation differential.  Thus adjacent windows are obtained by
deleting the primitive coordinate subcomplex `K_T`.  Their retained
relation bulk is literally the same ordered complex, not merely rationally
quasi-isomorphic.  Tensoring (5.1) with the single relation-free adjacent
object preserves primitive inclusions and produces the common
`Cone(id_bulk)` required by IFA-4.

Lower Roy terms can connect `K_T` to lower strands, but those arrows are
retained in the forward differential halo.  They are explicit blocks of the
same matrix (4.1), so they do not require a second choice of resolution or
basis.

## 6. IFA-5: endpoint and snake consumer

Every complete relation strand in (3.1) is integrally exact with unit Smith
factors.  Hence the relation-derived endpoint group is

```text
T_rel=0,        D_p=1,        L_p=0.                 (6.1)
```

Tensoring the signed four-face exact couple with this based exact Koszul
factor preserves the existing short exact sequences and their snake map.
The relation component of

```text
T_rel -> Z/a_N Z -> T_0 -> 0                         (6.2)
```

is the zero map, so WMTT contributes no new finite divisor.  Equation (6.2)
still needs the same relation-free endpoint consumer and annihilator for
`T_0`; this theorem does not manufacture them.

## 7. Exact non-coordinate regression test

The checker `computations/t4_ifa_triangular_class.py` uses

```text
(g_1,g_2)=(V-X^2, W-XV),       wt(X,V,W)=(1,2,3),    (7.1)
```

whose quotient is `Z[X]`.  It includes the filtered tangent operator

```text
D=E+g_1 partial_V+g_2 partial_W+g_1 partial_W,        (7.2)
```

where the last term strictly lowers weight.  Exactly over `Z`, the checker
verifies:

1. unit Smith saturation of every normal-form row at cutoff `T=10`;
2. `H_2=H_1=0`, saturated `H_0`, and only unit nonzero Smith factors;
3. `D(g_1)=3g_1` and `D(g_2)=(1-X)g_1+4g_2`;
4. both chain identities through Koszul degree two;
5. the cutoff `T-1` matrices are literal ordered restrictions of cutoff
   `T` matrices;
6. evaluation at `(X,V,W)=(2,4,8)` is the same augmentation;
7. the relation endpoint torsion is zero.

The finite computation is a regression test for the formulas.  General
exactness follows from monic triangular regularity and the strandwise Koszul
argument above.

## 8. Maximum proved class and first arbitrary-prime failure

The corpus now has three levels of evidence:

```text
WMTT relation extensions:       IFA-1--IFA-5 relative stability proved;
homogeneous toric/Hilbert-Burch prototype: IFA-1--IFA-2 checked in one window;
arbitrary fixed prime:          IFA construction open.
```

The Hilbert--Burch prototype does not enter WMTT because it has no displayed
triangular monic normal form or full tangent Roy lift.  It remains valuable
evidence that integral higher syzygies can work, but it does not supply
IFA-3--IFA-5.

For an arbitrary fixed prime, the first missing emitted object is already
IFA-1:

```text
for every actual Roy window, bases of F_raw and F_sat,
the inclusion matrix F_raw -> F_sat, and its Smith ledger.              (8.1)
```

The intrinsic definition of `F_sat` is not such a construction.  The prime
`(Y-2X^2)` with ordinary total degree shows that the inclusion in (8.1) may
have factor `2`.  Until (8.1) is emitted and its nonunit quotient is placed
in the actual endpoint, there is no valid input for the degreewise integral
Rees resolution of IFA-2.  Therefore neither this note nor the existing T4
resolution proves arbitrary-prime BIR applicability.

## 9. Status

```text
WMTT_RELATION_IFA_STABILITY=PROVED
WMTT_ADDS_RELATION_TORSION=FALSE
RELATION_FREE_ENDPOINT_PACKAGE=REQUIRED
HILBERT_BURCH_FULL_IFA=OPEN
ARBITRARY_FIXED_PRIME_IFA=OPEN
ARBITRARY_FIXED_PRIME_BIR=OPEN
```
