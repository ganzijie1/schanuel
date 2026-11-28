# Dual, Poincare-biextension, tensor, and End terminal audit

Date: 2026-11-27

## 1. Verdict

Let

```text
O_c=[Z -> G_m^r],             1 |-> (c_1,...,c_r),
n=r+1.
```

The three canonical balancing operations have now been separated.

```text
H_c=O_c direct-sum O_c^vee,
K_c=T(O_c) tensor T(O_c^vee),
End(T(O_c))=T(O_c) tensor T(O_c)^*.
```

They do not give a net high-rank CommonRoy terminal.

`H_c` is the best of the three as a same-object period host.  It has balanced
weight ranks `(n,n)`, contains the original common-source object as a direct
summand, retains every logarithm, and has an exact integral hyperbolic
duality.  But the balance is obtained by adjoining `O_c^vee`, whose lattice
rank is `r`.  Thus the added directions are precisely the independent dual
character sources.  Both summands are totally isotropic.  The canonical
pairing is perfect but not a positive label-sensitive Gram.

At every good prime its Frobenius and Verschiebung have the same Smith form

```text
SNF(F_H)=SNF(V_H)=(1^n,p^n),             F_H V_H=p I_(2n).       (1.1)
```

On the middle exterior power, the factor `p^k` occurs with multiplicity

```text
binom(n,k)^2,               0<=k<=n,                            (1.2)
```

for both `Lambda^n F_H` and `Lambda^n V_H`.  The return is exactly
`p^n I`.  The apparent low-slope and high-slope halves are exchanged, not
amplified.

The Poincare tensor `K_c` is self-balanced around weight `-2`, with ranks

```text
(rank Gr_0,rank Gr_-2,rank Gr_-4)=(r,r^2+1,r).        (1.3)
```

Its F/V exponent multiplicities are

```text
(0^r,1^(r^2+1),2^r),       F_K V_K=p^2 I_(n^2).      (1.4)
```

The uncontracted tensor still contains the logarithm labels.  The canonical
Poincare evaluation contracts it to one Tate line, and on periods this
contraction is exactly multiplication by `2*pi*i`; every logarithm cancels.
A pullback biextension class or height can remain nontrivial, but it is a
specified scalar extension invariant, not an automatically supplied
rank-`r` positive frame.

The rational internal Hom has slopes

```text
(-1^r,0^(r^2+1),1^r).                                (1.5)
```

Therefore the full `End(T(O_c))` is an F-isocrystal, not an integral
F-crystal on the naive End lattice: the `r` negative-slope directions require
division by `p`.  Multiplying the Frobenius by `p` to restore integrality
shifts (1.5) to (1.4), exactly reproducing the Poincare tensor ledger and its
`p^2` return.  Its logarithmic infinitesimal action is `ad(N_log)`, of rank
exactly `2r`; its centralizer has rank `r^2+1`.  Trace, identity, evaluation,
coevaluation, and closed duality contractions lie in the label-blind part.

Hence there is an exact no-go for the **unframed canonical route**:

> Dual completion, Poincare evaluation/coevaluation, tensor powers, exterior
> powers, and integral End rescaling cannot simultaneously provide a
> positive label-sensitive rank-`r` frame and a positive F/V divisibility
> gain.  Keeping the labels means keeping open framed tensor legs; closing
> them by canonical duality removes the labels.  Keeping the open legs adds
> the `r` independent dual sources and pays the exact return ledger.

A framed analytic candidate is not logically impossible.  It needs new data
and new theorems listed in section 9.  None is supplied by duality or the
Poincare biextension alone.

```text
DUAL_SUM_WEIGHT_RANKS: (r+1,r+1)
ORIGINAL_COMMON_SOURCE_RETAINED_AS_SUMMAND: TRUE
ADDED_DUAL_SOURCE_RANK: r
HYPERBOLIC_PAIRING: PERFECT
ORIGINAL_AND_DUAL_SUMMANDS: TOTALLY_ISOTROPIC
POSITIVE_LABEL_SENSITIVE_GRAM_FROM_DUALITY: FALSE
F_H_SMITH: (1^(r+1),p^(r+1))
V_H_SMITH: (1^(r+1),p^(r+1))
MIDDLE_EXTERIOR_MULTIPLICITY_OF_p^k: binom(r+1,k)^2
MIDDLE_EXTERIOR_RETURN: p^(r+1)
POINCARE_TENSOR_WEIGHT_RANKS: (r,r^2+1,r)
POINCARE_TENSOR_FV_EXPONENTS: (0^r,1^(r^2+1),2^r)
CANONICAL_POINCARE_EVALUATION_LOG_SENSITIVE: FALSE
UNCONTRACTED_TENSOR_LOG_SENSITIVE: TRUE
END_SLOPES: (-1^r,0^(r^2+1),1^r)
INTEGRAL_END_RESCALING_EQUALS_TENSOR_LEDGER: TRUE
END_LOG_ADJOINT_RANK: 2r
UNFRAMED_NEAR_TIGHT_COMMONROY_FRAME: NOT_CONSTRUCTED
UNFRAMED_CANONICAL_NET_GAIN: ZERO
SCHANUEL_PROVED: FALSE
```

The excluded Masullo manuscript is not read, cited, mined, or used.

## 2. Period and Cartier-dual matrices

Write `tau=2*pi*i`, `L=(ell_1,...,ell_r)`, and choose the common-source and
toric bases in which

```text
P=[1  L  ]
  [0 tau I_r].                                             (2.1)
```

The comparison matrix of the Cartier-dual realization can be represented,
before reordering the reversed weight grades, by

```text
Q=tau P^(-T).                                               (2.2)
```

Consequently

```text
P^T Q=tau I_n.                                              (2.3)
```

Formula (2.3) is the realization of the perfect Poincare pairing.  It is
also the first exact cancellation identity: `Q` contains the same logarithm
labels, with the dual signs and positions needed to cancel them under
evaluation.

The dual has weight ranks `(r,1)`.  It is the independent-character object

```text
O_c^vee=[Z^r -> G_m],        (m_1,...,m_r) |-> product c_i^m_i. (2.4)
```

Thus dualization preserves the point and all character evaluations, but it
does not turn the one original source into `r` free copies.  It introduces
the character lattice as a new source grade.

## 3. Hyperbolic direct sum

Put

```text
P_H=diag(P,Q),              J=[0 I_n]
                              [I_n 0].                       (3.1)
```

The harmless sign change giving an alternating convention leads to the same
rank and Smith conclusions.  Direct calculation gives

```text
P_H^T J P_H=tau J.                                         (3.2)
```

Every entry of the right side is independent of `L`.  On the other hand,
`P_H` itself still contains every `ell_i`.  Therefore the object retains the
labels, while its canonical closed pairing does not measure them.

Both halves are totally isotropic:

```text
J restricted to T(O_c) x T(O_c)=0,
J restricted to T(O_c^vee) x T(O_c^vee)=0.                (3.3)
```

This distinguishes perfect hyperbolic duality from a positive self-pairing.
As an integral map `J:H_c->H_c^*` is even unimodular and perfectly
conditioned.  Calling that a tight frame, however, only frames the ambient
hyperbolic lattice.  It is label-blind by (3.2), and its quadratic value
vanishes on each entire summand.  Turning it into a positive norm requires a
choice of positive involution/Riesz map or a graded Hodge metric.  That is
additional framed analytic data, not a consequence of the Poincare pairing.

## 4. Frobenius and Verschiebung on the dual sum

For an integral extension row `a`, use

```text
F=[1 a],       V=[p -a],             FV=VF=pI_n.
  [0 pI_r]       [0  I_r]                                (4.1)
```

Cartier duality gives

```text
F_(O^vee)=V^T,                 V_(O^vee)=F^T.             (4.2)
```

Therefore

```text
F_H=diag(F,V^T),               V_H=diag(V,F^T),
F_H V_H=pI_(2n).                                            (4.3)
```

The Smith forms are (1.1).  On `Lambda^n`, choose `k` of the `n` p-slopes
and `n-k` of the `n` unit slopes.  This gives (1.2).  Since the same formula
holds for `V_H`,

```text
(Lambda^n F_H)(Lambda^n V_H)=p^n I_binom(2n,n).            (4.4)
```

The spectrum is symmetric under `k |-> n-k`.  No one-sided exterior sector
can be counted without its complementary return sector.

The induced middle-exterior pairing satisfies the exact analogue of (3.2):

```text
(Lambda^n P_H)^T (Lambda^n J) (Lambda^n P_H)
 =tau^n Lambda^n J.                                        (4.5)
```

The matrix `Lambda^n P_H` has logarithmic entries.  They cancel from (4.5).
Thus the canonical exterior pairing is not a hidden label-sensitive Gram.

## 5. Poincare tensor and biextension

The tensor realization

```text
K_c=T(O_c) tensor T(O_c^vee)                              (5.1)
```

has the weight ranks (1.3).  Its period matrix is `P tensor Q`, and it
contains terms linear and quadratic in the `ell_i`.  Hence tensor formation
does not itself forget the logarithms.

Let

```text
ev=sum_i e_i^* tensor e_i^*.                              (5.2)
```

Using (2.3),

```text
ev (P tensor Q)=tau ev.                                   (5.3)
```

This is an exact statement about the canonical Poincare evaluation.  It is
not a claim that every pullback of the Poincare biextension is trivial.  A
pullback along chosen lattice sections can encode `ell_i` and its real
biextension height can be nonzero.  The point is its type:

```text
chosen pair of sections -> one biextension line -> one scalar invariant.  (5.4)
```

To obtain `r` labelled outputs from (5.4), one must choose the `r` source
basis vectors of (2.4).  Those are exactly the independent dual sources
already charged in the hyperbolic completion.  Poincare theory supplies no
automatic positive `r x r` Gram on the original one-source production
lattice and no least-singular-value estimate for a growing CommonRoy map.

The integral F/V operators are

```text
F_K=F tensor V^T,              V_K=V tensor F^T,
F_K V_K=p^2 I_(n^2).                                      (5.5)
```

Their common Smith exponent distribution is (1.4).  It is palindromic and
has exact return cost two.

## 6. Internal End

The rational internal Hom differs from the Poincare tensor by a Tate twist:

```text
End(T(O_c))=T(O_c) tensor T(O_c)^*
            =K_c(-1)                                    (6.1)
```

up to the standard variance convention.  On the isocrystal its Frobenius is

```text
X |-> F X F^(-1).                                        (6.2)
```

The source and toric slopes of `F` are `0` and `1`, so (6.2) has the exact
distribution (1.5).  The maps from the slope-one block to the slope-zero
block have slope `-1`; hence the full naive integral End lattice is not
stable under (6.2).  Replacing (6.2) by

```text
X |-> p F X F^(-1)                                      (6.3)
```

restores nonnegative slopes, but its distribution is exactly (1.4).  The
corresponding return is `p^2`, not `p`.  Thus End is not an integral shortcut
around the tensor ledger.

For the logarithmic unipotent

```text
N_L=[0 L]
    [0 0],                                               (6.4)
```

the infinitesimal action is `ad(N_L)`.  For nonzero `L`, `N_L` has Jordan
type `(2,1^(n-2))`.  Therefore

```text
rank ad(N_L)=2r,
rank ker ad(N_L)=r^2+1.                                  (6.5)
```

The checker verifies (6.5) directly.  End has many more coordinates, but
most lie in the logarithmic centralizer.  The identity and trace are in this
kernel.  Spectral or trace contractions cannot be counted as new independent
logarithm consumers.

## 7. Where the labels live

The three constructions give a clean open-leg/closed-leg dichotomy.

```text
open O_c leg:                 one common source, r log labels;
open O_c^vee leg:             r independent character sources;
uncontracted O_c tensor O_c^vee: labels retained, n^2 coordinates;
canonical evaluation:         one Tate line, labels cancel;
closed exterior pairing:      labels cancel;
End trace/identity sector:     labels cancel;
End commutator sector:         labels visible, but only after choosing an
                               open operator/basis and paying End integrality.
```

This is stronger than a dimension objection.  Equations (2.3), (4.5), and
(5.3) are exact cancellation identities.  The label-bearing terms survive
only before the natural dual legs are closed.

## 8. Near-tight-frame decision

There are three notions that must not be conflated.

1. `J` is an exact unimodular pairing and, after declaring external Euclidean
   norms on a basis and its dual, its analysis map has condition number one.
   This is a legal ambient hyperbolic frame but is independent of `L`.
2. A mixed Hodge metric obtained from graded polarizations and a selected
   splitting is positive.  Its pullback to a branch-framed certificate space
   is a legal analytic Gram, but neither the splitting nor a uniform lower
   singular bound follows from duality.
3. A Poincare biextension height is a legal scalar invariant of a specified
   biextension class.  It is not, by type alone, a growing matrix frame.

Accordingly, none of the three constructions supplies a legal
label-sensitive near-tight frame for the actual CommonRoy returned
certificate lattice.  The hyperbolic pairing is too label-blind; the Hodge
metric needs a framed coordinate map and quantitative theorem; the
biextension height has scalar output unless `r` dual sections are separately
chosen.

## 9. Minimum unclosed candidate fields

A surviving framed candidate would need one record containing all of:

```text
branch_frame:
  explicit paths/lifts ell_i, with controlled monodromy change;

dual_character_frame:
  the r selected source vectors in O_c^vee, with basis-change invariance;

certificate_map:
  an integral map from the actual returned CommonRoy certificate lattice,
  not from the full Roy coefficient box, into the open tensor/End legs;

positive_metric:
  a declared graded Hodge/Riesz metric whose pullback is label-sensitive;

near_tight_bound:
  a uniform lower singular-value estimate in the certificate basis;

finite_integral_model:
  F/V-stable lattices at every prime, including bad-prime monodromy;

return_map:
  an integral label-preserving return to the original common-source owner;

net_budget:
  proof that the gain exceeds the p^n middle-exterior or p^2 tensor return,
  plus every determinant/Vandermonde and height cost;

nonvanishing:
  proof that the selected open tensor component does not land in the
  r^2+1-dimensional End centralizer or another contracted kernel.
```

No current field above is supplied automatically by Cartier duality,
Poincare biextension theory, or internal End.  Thus the framed route is an
open research interface, not a constructed terminal.

## 10. Exact scope of the no-go

The conclusion is exact for constructions generated functorially from
`O_c`, `O_c^vee`, direct sum, tensor/exterior powers, canonical
evaluation/coevaluation, and integral F/V return, without new branch framing
or a new positive metric theorem.

It does not assert that no future mixed-Hodge, automorphic, stochastic, or
derived construction can use the open tensor legs.  Such a construction must
explicitly add the fields in section 9 and beat the displayed return ledger.
It also does not prove any case of Schanuel's conjecture.

## 11. Reproduction

Run

```text
python computations/check_t4_kummer_dual_biextension_end_terminal.py
```

The checker verifies, for symbolic low ranks sufficient for the closed
formulas:

```text
P^T Q=tau I and hyperbolic period similitude;
total isotropy of the two summands;
F/V Smith forms and exact products;
middle-exterior binomial Smith multiplicities;
logarithms present in the compound period but absent from its paired form;
Poincare evaluation cancellation;
tensor Smith distribution and p^2 return;
End negative slopes, integral rescaling, and ad(N_log) rank 2r.
```
