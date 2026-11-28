# T4 weight-three third-S-unit Q(2) dual-owner audit

## 0. Result

Let

    x = log(2),  y = log(3),  u = log(5)

be formal weight-one labels, and try to fill the two missing `Q(2)` slots of
the palindromic rank vector `(1,2,2,1)` with

    v_x = [x,u],  v_y = [y,u].

There are two different verdicts.

1. The free-Lie rank repair succeeds.  The vectors `v_x,v_y` are independent,
   span a saturated integral rank-two sublattice, and the four brackets
   `[x,v_x],[x,v_y],[y,v_x],[y,v_y]` are independent and saturated in degree
   three.  An integral functional on degree three can therefore be chosen so
   that the induced `2 x 2` matrix is the identity.
2. The arithmetic-polarization repair fails.  The functional producing that
   identity matrix is exactly the choice of a bilinear form on the original
   label plane; the free Lie, CE, and bar structures do not select it.  The two
   proposed `Q(2)` directions are decomposable brackets, their CE cup classes
   are exact, and `K_3(Z[1/30]) tensor Q` has rank zero, so there is no primitive
   weight-two motivic extension behind either one.  Killing the auxiliary
   label kills both directions.  Keeping it charges the same bracket/support
   operator (and introduces the prime 5), for which the normalized least
   eigenvalue is at most one.

Thus the third S-unit supplies the missing *formal dimensions*, but not the
missing independent positive arithmetic owner.  It does not establish the
strict terminal inequality and does not prove Schanuel's conjecture.

## 1. Exact free-Lie inventory

For the free Lie algebra on three generators, Witt's formula gives

    dim L_1 = 3,
    dim L_2 = (3^2-3)/2 = 3,
    dim L_3 = (3^3-3)/3 = 8.

An integral basis of `L_2` is

    [x,y], [x,u], [y,u].

In this basis, the inclusion of the candidate dual plane is

            [x,u] [y,u]
    [x,y]     0     0
    [x,u]     1     0
    [y,u]     0     1,

so its Smith factors are `(1,1)`.  There is no torsion index and no determinant
amplification.

Use the following integral Hall-type basis in degree three:

    h1=[x,[x,y]],  h2=[x,[x,u]],
    h3=[y,[x,y]],  h4=[y,[x,u]],
    h5=[y,[y,u]],  h6=[u,[x,y]],
    h7=[u,[x,u]],  h8=[u,[y,u]].

Jacobi gives

    [x,[y,u]] = [y,[x,u]] - [u,[x,y]] = h4-h6.

Consequently the four columns of the bracket map

    U_Z tensor V_Z -> L_3,Z,
    U_Z=Z<x,y>,  V_Z=Z<[x,u],[y,u]>,

have coordinates

    h2, h4-h6, h4, h5.

Their rank is four and their Smith factors are `(1,1,1,1)`.  This proves the
strongest favorable algebraic statement: no rank or integral-saturation
obstruction occurs in this four-dimensional one-`u` sector.

## 2. Why an identity pairing can be written down

For an integral functional `ell in L_3,Z^*`, define

    B_ell(a,b) = ell([a,[b,u]])       (a,b in U_Z).

The four words in Section 1 are independent.  Hence restriction of `ell` to
their span can prescribe an arbitrary integral `2 x 2` matrix.  In particular,
one may impose

    B_ell = [[1,0],[0,1]].

Symmetry has a transparent condition.  Jacobi gives

    B_ell(x,y)-B_ell(y,x) = -ell([u,[x,y]]).

Thus `B_ell` is symmetric precisely when `ell` kills the alternating summand.
Positive definite symmetric choices exist.

This is not yet a polarization theorem.  The one-`u` degree-three component
is naturally isomorphic, as a `GL(U)` module, to `U tensor U`.  Selecting
`ell` is therefore the same data as selecting an element of
`U^* tensor U^*`, i.e. the bilinear form one wanted to derive.  No canonical
`GL(U)`-invariant nonzero functional exists without already adding a metric,
orientation, regulator, or height owner.  The identity above is a valid
coordinate choice, not an arithmetic output.

## 3. CE and bar audit

Let `x^*,y^*,u^*` be the three degree-one CE cochains, and let
`phi_xu,phi_yu` be the cochains dual to `[x,u],[y,u]`.  In internal weight two,
the CE differential satisfies, up to the global sign convention,

    d phi_xu = -x^* wedge u^*,
    d phi_yu = -y^* wedge u^*.

Indeed, in the matching bases the full map

    L_2^* -> wedge^2 L_1^*

is `-I_3`.  Both proposed cup products are exact.  More globally, the
universal enveloping algebra of a free Lie algebra is the tensor algebra
`T(x,y,u)`, and the trivial module has the length-one resolution

    0 -> T tensor <x,y,u> -> T -> Z -> 0.

Therefore the higher bar/Tor groups vanish in degrees at least two.  The
brackets are real noncommutative path coordinates, but they are not two new
cohomological weight-two owners.

This distinction matches the mixed-Tate inventory.  Deligne--Goncharov
identify primitive extensions over an S-integer base by

    Ext^1(Q(0),Q(n)) = K_(2n-1)(O_S) tensor Q.

For `O_S=Z[1/30]`, the weight-one group is the rank-three S-unit lattice
generated rationally by `2,3,5`.  In weight two, localization at the finite
primes does not change the rational `K_3` rank: the K-groups of the finite
residue fields are finite in the relevant degrees.  Borel's rank theorem gives

    rank K_3(Z[1/30]) tensor Q = rank K_3(Z) tensor Q = 0.

Hence `[x,u]` and `[y,u]` are necessarily decomposable Lie words rather than
primitive `Q(2)` extension generators.  A representation may use them as two
graded path directions, but it cannot cite them as two independent motivic
extension or regulator classes.

## 4. Elimination of the auxiliary direction

There are only two honest ways to return to the original two-label problem.

First, apply the free-Lie quotient

    L(x,y,u) -> L(x,y),  u |-> 0.

It sends

    [x,u], [y,u], [x,[x,u]], [x,[y,u]],
    [y,[x,u]], [y,[y,u]]

all to zero.  The proposed dual plane and its pairing disappear.  Thus no
nonzero form descends functorially after forgetting 5.

Second, retain `u` as a fixed auxiliary parameter.  Then the map

    F_u: U -> V,  a |-> [a,u]

is the same operator that creates both dual directions.  If `G` is a positive
metric on `V`, the pulled-back form is

    Q_U = F_u^t G F_u.

Charging the support/comparison norm of this same map gives

    C^2 = ||G^(1/2) F_u||_op^2 = lambda_max(Q_U),

and therefore

    beta^2 = lambda_min(Q_U)/C^2 <= 1.             (4.1)

For the unimodular identity construction, equality holds: `beta^2=1`, not a
strict gain.  Any anisotropic integral change of basis replaces `Q_U` by
`S^t Q_U S` and can only leave the general inequality (4.1); for example
`S=[[1,1],[0,1]]` gives `[[1,1],[1,2]]`, whose condition number is strictly
larger than one.  Scaling by the numerical value `log(5)` multiplies both
`Q_U` and `C^2` by the same square and cancels from (4.1).

If one embeds the construction in a positive `3 x 3` form and optimizes over
the auxiliary coordinate, the effective two-label form is a Schur complement

    Q_eff = A - b c^(-1) b^t <= A.

Elimination subtracts a positive semidefinite rank-one matrix; it cannot create
a missing strict eigenvalue surplus.  Restricting to coefficient zero for `u`
uses the principal block `A` and is no better under the same operator-norm
charge.

There is also a finite-place cost: keeping `u=5` enlarges the ramification set
from `{2,3}` to `{2,3,5}`.  Any all-place height or iterated-integral return
must now construct the local model and return at 5.  The Smith computations in
Section 1 show no compensating integral index.

## 5. Consequence for the four-step proposal

The third-unit construction answers a precise question:

    CAN_TWO_Q2_GRADED_PATH_DIRECTIONS_BE_WRITTEN: YES
    ARE_THEY_INTEGRALLY_INDEPENDENT_AND_SATURATED: YES
    CAN_AN_SPD_2_BY_2_MATRIX_BE_CHOSEN_FORMALLY: YES
    IS_THAT_MATRIX_CANONICALLY_DERIVED_BY_FREE_LIE_CE_BAR: NO
    PRIMITIVE_WEIGHT2_EXT_RANK_OVER_Z_INVERT_30: 0
    AUXILIARY_FORGETFUL_DESCENT_RANK: 0
    SAME_OWNER_NORMALIZED_STRICT_GAIN: NO
    NEW_BAD_PRIME_INTRODUCED: 5

Thus this candidate is useful as a model of the *minimum algebraic shape* of a
four-step self-dual object, but not as its positive arithmetic polarization.
A surviving route would have to attach an independent owner-specific height
or regulator to the rank-two decomposable plane, prove that it canonically
selects an SPD `ell`, and normalize that owner at all places independently of
`F_u`.  None of the free-Lie, CE, bar, Smith, Borel, or localization facts does
that.

## 6. Sources

- P. Deligne and A. B. Goncharov, *Groupes fondamentaux motiviques de Tate
  mixte*, Ann. Sci. ENS 38 (2005), especially the mixed-Tate category over
  S-integers and its K-theoretic extension inventory:
  https://archive.numdam.org/articles/10.1016/j.ansens.2004.11.001/
- C. Reutenauer, *Free Lie Algebras*, for the tensor-algebra realization,
  Witt ranks, Hall bases, and integral free-Lie structure:
  https://doi.org/10.1093/oso/9780198536796.001.0001
- A. Borel, *Stable real cohomology of arithmetic groups*, Ann. Sci. ENS 7
  (1974), for the rational ranks of K-groups of rings of integers:
  https://www.numdam.org/item/ASENS_1974_4_7_2_235_0/
- D. Quillen, *Higher algebraic K-theory I*, for localization and the finite
  field calculations used to compare `Z` with `Z[1/30]`:
  https://doi.org/10.1007/BFb0067053

## 7. Machine-readable status

    FREE_LIE_RANKS_DEGREES_1_2_3: (3,3,8)
    AUXILIARY_Q2_SUBLATTICE_SMITH: (1,1)
    AUXILIARY_DEGREE3_BRACKET_SMITH: (1,1,1,1)
    CE_WEIGHT2_CUP_CLASSES: EXACT
    BAR_TOR_DEGREE_GE_2: ZERO
    K3_Z_INVERT_30_RATIONAL_RANK: 0
    AUXILIARY_QUOTIENT_Q2_RANK: 0
    SAME_OWNER_BETA_STRICTLY_GREATER_THAN_ONE: FALSE
    THIRD_SUNIT_FORMAL_RANK_REPAIR: PASS
    THIRD_SUNIT_ARITHMETIC_POLARIZATION_SUPPLIER: FAIL
    SCHANUEL_PROVED: FALSE

## 8. Reproduction

Run

    python computations/check_t4_weight3_third_sunit_q2_dual_owner.py

The checker verifies the Witt ranks, tensor-word Jacobi identity, both Smith
computations, the weight-two CE differential, the tensor-algebra length-one
resolution by word concatenation, auxiliary quotient, same-owner eigenvalue
normalization, and Schur-complement loss.
