# The balanced middle line is canonical and PGL-linearized

Status: THEOREM for the determinant-line construction, scalar invariance,
transition law, and DVR degree.  Note 987 corrects the global reading: the
common line type does not identify the finite and complex coefficients.

Let `E` be a rank `r=2k` vector bundle and let `S` be a rank-`k` direct
summand.  Define its balanced determinant line by

    B_S=(det S)^tensor 2 tensor (det E)^(-1).            (1.1)

For two direct summands `S,T`, choose a complement to `T`, let
`f_(T,S):S -> T` be the corresponding projected block of an endomorphism
`f:E->E`, and assume `det f` and `det f_(T,S)` are nonzero.  Then

    b_(T,S)(f)=det(f_(T,S))^2/det(f)                    (1.2)

is the coordinate of the induced rational line morphism

    B_S -> B_T.                                         (1.3)

The apparent quotient in (1.2) is therefore a determinant-line matrix
coefficient, not an ad hoc scalar division.

## 1. Central weights cancel exactly

For every scalar `a`,

    b_(T,S)(a f)
      =a^(2k-r)b_(T,S)(f)=b_(T,S)(f).                   (1.4)

Equivalently, the centre of `GL(E)` acts trivially on (1.1).  Thus the
balanced line is naturally `PGL(E)`-linearized.  This is the conceptual
form of the order cancellation in Note 984 and of the product-formula
neutrality warning in Note 965.

More generally, if local bases on the target, source, and ambient bundle
are changed, (1.2) transforms by precisely the transition functions of
`B_T tensor B_S^(-1)`.  Hence no scalar Smith generator or place-dependent
principalization is required.  Integral unimodular changes contribute
zero local degree.

## 2. The DVR degree is twice the middle surplus

In a common-frame model over a DVR put

    f=diag(pi^a_1,...,pi^a_r),       a_1<=...<=a_r,

and take `S=T` to be the top `k` Smith summand.  If

    A=sum_i a_i,       A_top=sum_(i=r-k+1)^r a_i,

then (1.2) has valuation

    v_pi(b_(S,S)(f))=2A_top-A=2S_(r,k).                (2.1)

For the complete p=7 Katz ordering this is

    (7/24)r^2+O(r log r),                               (2.2)

exactly the finite term in Note 984.  A common shift of every `a_i`
changes `2A_top` and `A` by the same amount, so (2.1) is invariant.

For the cross-Fitting application it is better to read the same formula
as an asymmetric source/target metric statement.  The source is the
primitive Pade channel lattice, the target carries the Smith filtration
of `K`, and the cross map is a unit on the selected top block.  The degree
of

    B_(target top) tensor B_(source plane)^(-1)          (2.3)

is again `2A_top-A`.  The Katz gain is carried by the balanced target
line; the Pade cross map itself is not being identified with `K`.

## 3. The complex coordinate is the Pade balanced quotient

Trivialize `E` by the quotient-Pade row and column frames.  For the
coordinate planes indexed by `I,J`, the projected block of `f=P_r(x)` is
`P_r[I,J]`.  Therefore (1.2) becomes exactly

    b_(I,J)(P_r(x))=det(P_r[I,J])^2/det(P_r(x)).        (3.1)

For the lowest-row/highest-column middle sets of Note 984, (3.1) has
zero `x`-order and the MacMahon leading value.  Thus the p-adic middle
Newton line and the complex balanced Pade quotient have the same
determinant-line type.

## 4. What remains global

Equations (1.1)--(3.1) close the line-bundle typing problem.  They do not
yet prove that the primitive finite cross frame and the Pade matrix at the
complex place are local frames/norms of one algebraic morphism.
The remaining statement is now precise:

> **BALANCED ADELIC REALIZATION.**  Construct rank-`2k` algebraic source
> and target bundles, with the target carrying the Katz Smith filtration,
> and one rational cross morphism `f_r` such that its selected 7-adic top
> block is a unit, its selected complex balanced coefficient is (3.1), and
> the sum of every other transition and specialization height is `o(r^2)`.

If this holds for one counterexample-dependent algebraic section, Note 984
gives a strict product-formula window and forces that section to vanish.
It cannot hold as an identity for the nonzero universal Pade coefficient;
Note 987 proves this numerically and conceptually.  Note 970
already supplies a candidate basis-free bundle and an `O(r log r)` descent
budget, but it has not proved that the finite endpoint and the complex
Pade remainder arise from one algebraic cross morphism.  That comparison,
not construction of the balanced line itself, is the remaining global
gate.

The checker `tools/check_balanced_middle_line.py` verifies scalar
invariance, the basis transition identity, the Smith-degree formula, and
the Pade coordinate identity in exact finite models.
