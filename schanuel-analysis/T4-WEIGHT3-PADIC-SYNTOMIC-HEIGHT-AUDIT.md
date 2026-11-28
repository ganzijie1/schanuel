# T4 weight-three p-adic and syntomic height audit

## 0. Result

Nekovar, Coleman--Gross and syntomic methods do not presently supply the
missing canonical rank-two positive terminal for the four-step mixed-Tate
packet

    gr(M) = Q(0) + Q(1)^2 + Q(2)^2 + Q(3).

They do identify a logically possible route, but that route starts strictly
later than the data currently constructed.

The central type distinction is

    Tate duality:             Q_p(n)^*(1) = Q_p(1-n),
    proposed weight-3 duality: Q(n)       <-> Q(3-n).

Thus ordinary Poitou--Tate duality does not directly pair a Kummer class in
`Q_p(1)` with a proposed weight-two direction in `Q_p(2)`.  It pairs
`Q_p(1)` with `Q_p(0)`, and it pairs `Q_p(2)` with `Q_p(-1)`.

There is one possible repair.  If an actual global representation `M`, not
just its graded ranks, were constructed together with a Galois-equivariant
self-duality

    M ~= M^*(3),

then `V=M(-1)` would satisfy `V ~= V^*(1)`.  A Nekovar self-height could then
be type-correct.  No such `M`, coefficient polarization, Selmer structure or
integral comparison is currently available.  In particular, a formal
palindrome of graded ranks does not imply the required self-duality.

There are four further obstructions.

1. For a good prime `p>=5`, localization of the two Kummer labels `2,3` to
   `H_f^1(Q_p,Q_p(1))` factors through the single row

       L_p = (log_p(2), log_p(3)).

   Every local quadratic form manufactured solely from this row has rank at
   most one.
2. A Nekovar height is a member of a family depending on a global p-adic
   logarithm and on Hodge-filtration splittings at primes over `p`, except in
   settings where an additional ordinary/Panchishkin theorem supplies a
   canonical splitting.  That theorem has not been verified for the proposed
   four-step object.
3. The value field is `Q_p`.  It has no order compatible with its field
   operations, so a p-adic nonzero determinant is not an SPD estimate and
   cannot by itself prove the real inequality

       lambda_min(c^T q_3 c) > C_3^2.

4. Syntomic regulators give canonical cohomology classes and linear or
   multilinear p-adic periods, but not a positive-definite height on these two
   labels.  At `p=2,3`, rational syntomic or Vologodsky theories do not repair
   the missing integral Lie lattice: the degree-at-most-three projectors have
   denominators `2` and `3`, exactly where the existing Smith argument stops.

The p-adic route is therefore a useful nonvanishing and comparison tool, not
the missing normalized positive terminal.  Schanuel's conjecture is not
proved.

## 1. The two dualities must not be conflated

Nekovar's pairing has the typed form

    H_f^1(K,V) x H_f^1(K,V^*(1)) -> Q_p.            (1.1)

On Tate objects this gives

    n     V=Q_p(n)        V^*(1)
    1     Q_p(1)          Q_p(0)
    2     Q_p(2)          Q_p(-1).

By contrast, the desired weight-three motivic palindrome sends

    Q(0) <-> Q(3),       Q(1)^2 <-> Q(2)^2.         (1.2)

Equation (1.2) is a twist-three self-duality.  It is not the twist-one Tate
duality built into (1.1).

The mismatch can be shifted, but not ignored.  From an actual isomorphism

    M ~= M^*(3)

one obtains, for `V=M(-1)`,

    V^*(1) = M^*(2) ~= M(-1) = V.                  (1.3)

This proves that p-adic self-height is not categorically impossible.  It also
states the exact missing input: construct `M` and (1.3) over the global
Galois category, with compatible local conditions.  A list of graded pieces
does not construct extension data or a self-duality.

There is also a sign condition.  Degree-one cup products are
graded-anticommutative.  If the coefficient self-pairing has sign `epsilon`,
then the induced degree-one pairing has sign `-epsilon`.  A symmetric scalar
height consequently requires an alternating coefficient polarization
(`epsilon=-1`).  Rank palindromy alone chooses neither this sign nor an
orientation.

## 2. The Kummer localization has rank one

For every prime `p`, the finite local Kummer group

    H_f^1(Q_p,Q_p(1))

is one-dimensional.  At a good prime `p>=5`, both `2` and `3` are p-adic
units, and the logarithmic realization is

    (a,b) |-> a log_p(2) + b log_p(3).              (2.1)

Write `l_2=log_p(2)` and `l_3=log_p(3)`.  The most favorable Gram form made
from (2.1) is

    G_p = L_p^T L_p
        = [[l_2^2, l_2 l_3],
           [l_2 l_3, l_3^2]],

and

    det(G_p)=0,  rank(G_p)<=1.                      (2.2)

This does not say that a genuinely nonabelian depth-three local period has
rank one.  It says that the two Kummer inputs alone cannot supply the two
dual directions required by a bilinear height.  Those directions would have
to come from the unconstructed `Q(2)^2` part of the full object.

For `p=2` or `p=3`, the standard branch `log_p(p)=0` makes the displayed row
respectively

    L_2=(0,log_2(3)),       L_3=(log_3(2),0),

so the same rank bound remains.

## 3. Product formula and all-place bookkeeping

For the cyclotomic idelic logarithm at a good prime, global reciprocity makes
the sum of local characters vanish on a rational number.  On the labels
`2,3`, the three relevant rows have the schematic form

                 label 2    label 3
    place p        l_2        l_3
    place 2       -l_2         0
    place 3         0         -l_3.                (3.1)

The column sums are zero.  Thus simply summing the local linear regulators
annihilates both global principal labels.  Keeping the three rows separately
does have generic rank two, but it is an idelic observation matrix, not a
Nekovar height pairing.

Squaring the rows of (3.1) gives

    G_all = [[2 l_2^2, l_2 l_3],
             [l_2 l_3, 2 l_3^2]],
    det(G_all)=3 l_2^2 l_3^2.                      (3.2)

Equation (3.2) is sometimes visually tempting.  It is not a canonical
height: it discards the signs forced by reciprocity, squares a chosen p-adic
character, and still takes values in an unordered field.  If it is charged
by the norm of the same observation map, its least singular gain cannot
exceed its total/operator support cost.  It therefore supplies no strict
same-owner discount.

The product formula does not force every genuine p-adic height to vanish.
Such heights use a second, Tate-dual Selmer class and local splittings.  The
point is narrower: the product formula prevents a sum of the two units'
linear local logarithms from being promoted directly to the desired global
rank-two form.

## 4. Choice dependence

Nekovar's construction explicitly gives a family of pairings depending on

- a global p-adic logarithm, essentially a choice of a `Z_p`-extension of the
  base number field;
- splittings of Hodge filtrations at all places above `p`.

Under Panchishkin-type hypotheses a canonical splitting can exist.  No such
hypothesis and no compatible splitting theorem has been established for the
proposed four-step non-semisimple mixed-Tate representation.

Coleman--Gross makes the same issue concrete: the local height at `p` uses a
branch of the p-adic logarithm and a complementary subspace to the Hodge
filtration.  Besser proves agreement with Nekovar after matching these data;
the comparison theorem does not remove the choices.

Rescaling the global logarithm rescales the resulting height.  Any terminal
inequality must therefore normalize both gain and cost under exactly the same
choice.  Rescaling cannot create a strict normalized surplus.

## 5. Global mixed-Tate rank inventory

In mixed Tate motives over `Z[1/6]`,

    Ext^1(Q(0),Q(n)) = K_(2n-1)(Z[1/6]) tensor Q.

The localization sequence and the finiteness of positive K-groups of finite
fields show that in degrees `n>=2`, inverting `2,3` does not change the
rational rank.  Borel's ranks therefore give

    n=2: rank K_3(Z[1/6]) tensor Q = 0,
    n=3: rank K_5(Z[1/6]) tensor Q = 1.             (5.1)

Hence the two proposed `Q(2)` directions cannot be two independent primitive
global extension classes.  They must be decomposable/iterated directions
inside a four-step object.  Ordinary linear Selmer height theory does not
automatically turn such iterated directions into the dual Selmer group in
(1.1).  This agrees with the already established inventory: the weight-three
primitive `K_5` owner has rank one.

## 6. Syntomic regulators: what they do and do not add

Nekovar--Niziol construct a canonical graded-commutative syntomic cohomology
and identify its relative-dimension-zero groups with potentially semistable
Selmer groups.  This provides the correct p-adic realization and cup-product
formalism.  It does not add an ordered positivity notion.

Besser--de Jeu compute weight-three syntomic regulators using p-adic
polylogarithms, Coleman integration and a trilinear triple index.  These are
valuable candidates for detecting whether a closed `K_5` or depth-three
class is nonzero.  The regulator is linear (or is evaluated through a typed
multilinear index); it is not a theorem constructing an SPD `2 x 2` height
on the Kummer labels.

Accordingly, the productive use of syntomic data here is:

1. test nonvanishing of a separately constructed closed four-step class;
2. compare its p-adic realizations at several good primes;
3. certify compatibility with Selmer local conditions;
4. contribute an arithmetic determinant after an integral lattice is fixed.

It cannot replace the missing construction or the real gain-cost estimate.

## 7. Compatibility with the depth-three Smith packet

The existing ordered-word path lattice has, for every `p>=5`, Smith profile

    (1, p[2], p^2[4], p^3[8]).                     (7.1)

Syntomic realization at such a prime is compatible in principle with this
good-prime carrier.  But (7.1) only supplies an integral ambient lattice.  It
does not provide the self-duality (1.3), an alternating coefficient
polarization, or a nondegenerate height matrix.

At `p=2,3`, two separate problems remain.

- The endpoint packet has bad reduction/non-unit boundary behavior.
- Passing from ordered words to primitive Lie coordinates uses projectors
  with degree-two and degree-three denominators.  These denominators are not
  units at `2` and `3`.

Semistable syntomic cohomology and Vologodsky integration can define rational
p-adic regulators at bad reduction.  They do not prove that the projected
lattice is saturated, and therefore do not determine the missing integral
Smith factors or their index cost.  Treating rational definability as an
integral return would erase exactly the bad-prime cost that must be charged.

## 8. Minimal p-adic supplier lemma

A successful p-adic contribution would need all of the following.

1. Construct a global four-step representation `M` realizing the two labels
   and the claimed two weight-two directions.
2. Construct a Galois-equivariant `M ~= M^*(3)` and an alternating
   polarization on `V=M(-1)`.
3. Specify Bloch--Kato/Nekovar local conditions and prove the two selected
   classes lie in mutually dual Selmer groups.
4. Fix or canonically construct the global logarithm and every Hodge
   splitting; prove independence after the required normalization.
5. Compute a rank-two p-adic height determinant and prove it is nonzero.
6. Construct saturated integral comparison lattices at `p=2,3` and reconcile
   them with (7.1).
7. Supply a separate archimedean comparison theorem converting the p-adic
   nonvanishing into the strict real support-normalized inequality.

Items 1--7 are not supplied by the standard theories cited below.  Even a
nonzero p-adic determinant would close only item 5, not item 7.

## 9. Sources

- J. Nekovar, *On p-adic height pairings*, especially the introduction and
  the construction of
  `H_f^1(K,V) x H_f^1(K,V^*(1)) -> Q_p`:
  https://webusers.imj-prg.fr/~jan.nekovar/pu/height.pdf
- A. Besser, *The p-adic height pairings of Coleman--Gross and of Nekovar*:
  https://arxiv.org/abs/math/0209006
- A. Besser, *p-adic heights and Vologodsky integration*:
  https://arxiv.org/abs/1711.06957
- A. Besser, R. de Jeu, *The syntomic regulator for K4 of curves*:
  https://arxiv.org/abs/1208.0516
- J. Nekovar, W. Niziol, *Syntomic cohomology and p-adic regulators for
  varieties over p-adic fields*:
  https://arxiv.org/abs/1309.7620
- P. Deligne, A. Goncharov, *Groupes fondamentaux motiviques de Tate mixte*:
  https://arxiv.org/abs/math/0302267

## 10. Machine-readable status

    NEKOVAR_PAIRING_TYPE: H1_F(V)_X_H1_F(V_DUAL(1))
    TATE_DUAL_OF_QP1: QP0
    TATE_DUAL_OF_QP2: QP_MINUS1
    WEIGHT3_MOTIVIC_DUAL_OF_Q1: Q2
    DIRECT_GRADEWISE_POITOU_TATE_MATCH: FALSE
    FULL_M_TWIST_REPAIR: V=M(-1)_IF_M_EQ_M_DUAL(3)
    FULL_GLOBAL_SELFDUAL_REPRESENTATION: NOT_CONSTRUCTED
    ALTERNATING_COEFFICIENT_POLARIZATION: NOT_CONSTRUCTED
    GOOD_PRIME_KUMMER_LOCALIZATION_RANK: 1
    KUMMER_ONLY_LOCAL_GRAM_DETERMINANT: 0
    GLOBAL_LINEAR_IDELIC_LOG_ON_RATIONAL_LABELS: ZERO_BY_RECIPROCITY
    PADIC_HEIGHT_CANONICAL_WITHOUT_CHOICES: FALSE_IN_GENERAL
    QP_VALUED_HEIGHT_SUPPLIES_REAL_SPD_ORDER: FALSE
    EXT1_Q0_Q2_OVER_Z_ONE_SIXTH_RANK: 0
    EXT1_Q0_Q3_OVER_Z_ONE_SIXTH_RANK: 1
    SYNTOMIC_WEIGHT3_REGULATOR: NONVANISHING_TOOL_NOT_SPD_HEIGHT
    DEPTH3_SMITH_COMPATIBILITY_FOR_P_GE_5: AMBIENT_ONLY
    SATURATED_LIE_LATTICE_AT_P_2_3: OPEN
    PADIC_RANK_TWO_POLARIZATION_SUPPLIER: OPEN
    SCHANUEL_PROVED: FALSE

## 11. Reproduction

Run

    python computations/check_t4_weight3_padic_syntomic_height.py

The checker verifies the two Tate-twist involutions, the unique twist repair,
the cup-product sign rule, the local rank-one Kummer Gram matrix, the
all-place reciprocity matrix, and the degree-two/three bad-prime denominator
support.
