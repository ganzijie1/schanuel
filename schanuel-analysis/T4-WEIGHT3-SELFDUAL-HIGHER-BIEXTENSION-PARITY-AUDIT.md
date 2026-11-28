# T4 weight-three self-dual higher-biextension parity audit

## 0. Result

A natural attempted repair of the weight-three height mismatch is to complete
the two-log path to a self-dual palindromic mixed-Tate object with graded
ranks

    (1,2,2,1)

in weights `0,-2,-4,-6`, so that the two weight-one labels pair with two
weight-two directions under a duality `M ~= M^vee(3)`.

This is a logically meaningful new owner design, but it is not supplied by
the standard biextension height theorem.  There is an exact parity reason.

1. A generalized biextension has at most three nonzero weights.
2. Self-duality with endpoints `0` and `-6` sends a middle weight `b` to
   `-6-b`; one middle piece is fixed only when `b=-3`.
3. A pure Hodge--Tate structure has even weight, so a nonzero pure
   Hodge--Tate middle piece of weight `-3` does not exist.

Therefore a nontrivial self-dual Hodge--Tate completion between `Q(0)` and
`Q(3)` needs the pair of middle weights `-2,-4`, hence four nonzero weights.
It lies outside the generalized-biextension class.

The higher-cycle literature defines signed heights for more general oriented
mixed Hodge structures, but proves continuity and comparison results, not a
positive-definite rank-two form with the required support normalization.

## 1. Generalized biextension type

Burgos Gil--Goswami--Pearlstein define a generalized biextension as an
oriented mixed Hodge structure with at most three nontrivial weights.  Its
top and bottom pieces are rank-one Tate structures and its middle piece is a
pure Hodge structure.

For the weight-three endpoint pair, use cohomological weight labels

    top = 0,    bottom = -6.

Duality followed by the Tate twist preserving these endpoints acts on an
intermediate weight by

    b |-> -6-b.

Thus a three-weight self-dual object requires `b=-3`.  Hodge--Tate pure
pieces are sums of `Q(k)` and have weights `-2k`, all even.  The only
Hodge--Tate pure structure of odd weight is zero.

This proves

    NONZERO_SELFDUAL_WEIGHT3_HODGE_TATE_GENERALIZED_BIEXTENSION: IMPOSSIBLE.

It does not rule out a four-step higher oriented mixed Hodge structure.

## 2. Minimal palindromic completion

The smallest even-weight set stable under `b |-> -6-b` is

    {0,-2,-4,-6}.

To pair the two logarithm labels without rank loss, the middle ranks must be
at least two on both sides.  The minimum palindromic rank vector is therefore

    (1,2,2,1).

This explains precisely why the ordinary `K5` primitive, whose endpoint
extension is rank one, and the classical three-weight biextension formalism
cannot provide the desired two-label polarization.  Extra dual weight-two
data are not optional.

Adding those pieces changes the owner and its cost ledger.  A proof would
need an actual algebraic-cycle or path construction, an integral lattice,
and a comparison back to the original two-log owner.  Formal rank symmetry
alone does not supply any of them.

## 3. Signed height and duality

For a generalized biextension `H`, Proposition 2.12 of the cited paper proves

    ht(H^vee) = -ht(H).

For the higher-cycle generalized biextensions in the `n=m=1` case,
Proposition 3.33 similarly gives

    ht(B_(Z,W)) = -ht(B_(W,Z)).

Hence this higher pairing is alternating in that typed case.  On a
two-dimensional label lattice its matrix has the form

    A = [[0,h],[-h,0]].

It has zero quadratic form `x^T A x`; it is not a positive polarization.
Replacing it by `A^T A=h^2 I` is Gram squaring.  If the support cost is the
operator norm of the same height map, the normalized gain is exactly one,
so this returns to the same-owner obstruction.

The dual-height sign theorem is stated for generalized biextensions.  It is
not silently extended here to arbitrary four-step oriented structures.  For
the proposed `(1,2,2,1)` object, a new positivity and arithmetic-normalization
theorem is genuinely required.

## 4. What the higher-height theorem supplies

The higher-cycle construction attaches oriented mixed Hodge structures to
pairs of properly intersecting refined higher cycles subject to explicit
codimension, boundary and intersection hypotheses.  In the `n=m=1` special
case it becomes a generalized biextension.  For longer Hodge--Tate
variations, the paper proves that the signed height extends continuously to
admissible unipotent degenerations.

These are construction and continuity theorems.  They do not assert:

- positive definiteness on a two-dimensional cycle or label space;
- a canonical self-dual `(1,2,2,1)` cycle realizing `log(2),log(3)`;
- finite-place integral indices for that object;
- a strict lower bound exceeding its comparison/support norm.

Thus the higher-height theory identifies the correct category for a possible
repair, but does not close the rank-two arithmetic polarization lemma.

## 5. Minimal next construction

A positive route must construct a four-step oriented Hodge--Tate object
`H_23` with

    gr(H_23) = Q(0) + Q(1)^2 + Q(2)^2 + Q(3),
    H_23 ~= H_23^vee(3),

and all of the following:

1. its two `Q(1)` classes are the selected unit labels;
2. its two `Q(2)` classes are integral dual owners, not duplicated rows;
3. its intrinsic higher height polarizes to an SPD form `q3`;
4. the orientation and duality fix the sign canonically;
5. `lambda_min(c^T q3 c)>C3^2` after integral comparison;
6. the strict inequality survives finite-place return and attaches to the
   theta/Roy smallness object.

No theorem or explicit object reviewed so far supplies these six clauses.

## 6. Source

- J. I. Burgos Gil, S. Goswami, G. Pearlstein, *Height Pairing on Higher
  Cycles and Mixed Hodge Structures*, Definitions 2.3 and 2.5,
  Proposition 2.12, Proposition 3.33 and Theorem B:
  https://arxiv.org/abs/2007.06036

## 7. Machine-readable status

    WEIGHT3_ENDPOINT_WEIGHTS: (0,-6)
    SELFDUAL_SINGLE_MIDDLE_WEIGHT: -3
    NONZERO_PURE_HODGE_TATE_ODD_WEIGHT: IMPOSSIBLE
    SELFDUAL_HODGE_TATE_GENERALIZED_BIEXTENSION: IMPOSSIBLE_NONTRIVIALLY
    MINIMAL_SELFDUAL_HODGE_TATE_WEIGHT_SET: (0,-2,-4,-6)
    MINIMAL_TWO_LABEL_PALINDROMIC_RANKS: (1,2,2,1)
    GENERALIZED_BIEXTENSION_DUAL_HEIGHT_SIGN: NEGATIVE
    HIGHER_CYCLE_N1_PAIRING_TYPE: ALTERNATING
    ALTERNATING_PAIRING_POSITIVE_DEFINITE: FALSE
    FOUR_STEP_HIGHER_HEIGHT_POSITIVITY_THEOREM: NOT_SUPPLIED
    RANK_TWO_ARITHMETIC_POLARIZATION_SUPPLIER_LEMMA: OPEN
    SCHANUEL_PROVED: FALSE

## 8. Reproduction

Run

    python computations/check_t4_weight3_selfdual_biextension_parity.py

The checker verifies the dual-weight involution, the parity obstruction, the
minimum palindromic rank vector and the alternating-pairing calculation.
