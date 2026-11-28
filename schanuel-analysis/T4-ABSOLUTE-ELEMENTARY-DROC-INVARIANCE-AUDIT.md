# T4 absolute elementary DROC invariance audit

Date: 2026-11-27

## 1. Verdict

The missing dual Roy cocycle does not have to be an old geometric label if
the final endpoint theorem is invariant under owner-preserving based
elementary expansion.  The rank-one non-split extension preserves the old
endpoint only under the primitive owner-splitting hypothesis stated below.
For an actual endpoint already carrying an integral normalized augmentation
`lambda`, that hypothesis holds and the construction supplies a normalized
dual cocycle, preserves every finite determinant and Smith owner up to one
unit factor, preserves the Roy scalar literally on the embedded old target,
and transports any supplied positive metric exactly.

Here `J` must mean the boundary block to which `lambda` is an augmentation.
It cannot mean the complete SKI endpoint `M_q`: the identity
`M_qz_q=3E_q` rules out `lambda M_q=0`, `lambda(E_q)=1`.  Applying this
theorem to a relation subblock inside `M_q` therefore additionally requires
a relative stabilization theorem carrying every complementary production
column through the same based operations.  That relative actual-labelled
theorem is not supplied by the present audit.

Let

```text
J:A -> B,                 E in B,
lambda J=0,               lambda(E)=1,
h(E)=1,                   delta=hJ.
```

If `delta=0`, take `epsilon=h`.  Otherwise put

```text
d=content(delta),         b=delta/d,
ba=-1,
C=-b,                     X=dE+Ja,
D=[[J,X],[C,0]],          epsilon=(h,d).              (1.1)
```

Then

```text
epsilon D=0,              epsilon(E,0)=1,             (1.2)
epsilon(y,0)=h(y)         for every y in B.           (1.3)
```

There are integral unimodular `U,V`, fixing `(E,0)`, such that

```text
U D V=diag(J,1),
epsilon U^(-1)=(lambda,0).                            (1.4)
```

Thus the extension is the old actual object plus a unit contractible pair in
an adapted basis.  Formula (1.3) is the decisive analytic statement: no new
Roy-small input is required, and the scalar on every embedded old analytic
column is exactly the prescribed Roy row `h`.

The `lambda` hypothesis is essential.  Without it, elementary operations
give the exact normal form

```text
D ~ diag(J_h,1),             J_h=(I-Eh)J.             (1.5)
```

The shear identifying `J_h` with `J` is `I-E(h-lambda)`.  It is unimodular
because `(h-lambda)(E)=0`, and it uses `lambda J=0`.  Replacing
`h-lambda` by `h` is the invalid unconditional generalization.

This proves the following replacement in the absolute based product-formula
category:

```text
OLD_ACTUAL_LABEL_DROC_REQUIRED                         FALSE
ABSOLUTE_BASED_ELEMENTARY_DROC                         PROVED_WITH_OWNER_SPLIT
PRIMITIVE_INTEGRAL_OWNER_SPLIT                         REQUIRED
UNCONDITIONAL_COCYCLE_BEZOUT_OWNER_INVARIANCE           FALSE
ROY_SCALAR_ON_EMBEDDED_OLD_TARGET                      IDENTICAL
FINITE_SMITH_AND_DETERMINANT_OWNER                     PRESERVED
OWNER_NORMALIZATION                                    PRESERVED
THETA_AND_CHAIN_OPERATORS                              TRANSPORTABLE_BY_CONJUGATION
METRIC_WITH_EXACT_PULLBACK                             ISOMETRIC
EXTRA_FACTOR_THREE                                     NONE
PRODUCT_FORMULA_ELEMENTARY_EXPANSION_INVARIANCE        PROVED
DROC_AFTER_UAR_GG_AND_OWNER_SPLIT                      CLOSED
UAR                                                     OPEN
FILTERED_CARRY                                          OPEN
ACTUAL_GLOBAL_GG                                        OPEN
SCHANUEL_PROVED                                         FALSE
```

The conclusion does not assert that the two new cells were already present in
the old ambient-relative label grammar.  It proves instead that this grammar
restriction is unnecessary for the coordinate-free product-formula consumer:
the old and expanded objects have identical finite valuations, identical
transported Archimedean norms, the same primitive owner and the same Roy
scalar.

## 2. Necessary and sufficient owner condition

Let `r=rank J`, let `Delta_r(J)` denote the gcd of all nonzero `r x r`
minors, and put `K=sat(im J)`.  The following conditions are equivalent:

1. there is an integral row `lambda` with `lambda J=0` and `lambda(E)=1`;
2. the class of `E` is primitive in the free lattice `B/K`;
3. `K+Z E` is saturated in `B` and `E` is nonzero modulo `K`;
4. `rank[J E]=r+1` and

```text
Delta_(r+1)([J E])=Delta_r(J).                       (2.1)
```

Under these equivalent conditions, (1.4) holds and the extra Smith factor is
one.  Conversely, any owner-fixing based equivalence satisfying (1.4)
produces such an integral `lambda`; the condition is necessary for the
strong owner-preserving statement, not merely sufficient.

The cocycle and Bezout equations alone are insufficient.  Take

```text
J=(1,2)^T,  E=(1,0)^T,  h=(1,0),  d=b=1,  a=-1.     (2.2)
```

All equations except the integral owner split hold.  The completed matrix is

```text
[ 1   0 ]
[ 2  -2 ]
[-1   0 ],                                           (2.3)
```

with Smith factors `(1,2)`, whereas `diag(J,1)` has `(1,1)`.  Here
`Delta_2([J E])=2 != 1=Delta_1(J)` and the only rational row killing `J`
and taking `E` to one has denominator two.

## 3. Exact analytic attachment

Let `i_B:B -> B+Z` be `y |-> (y,0)`.  The extended row satisfies

```text
epsilon i_B=h.                                        (2.1)
```

Hence if the old actual Roy theorem gives

```text
|h(y_N)| <= exp(-N^(u+o(1))),                         (2.2)
```

the identical estimate holds for `epsilon(i_B y_N)`.  The added target
coordinate is zero on every analytic input.  It is a correction coordinate
for the chain differential, not another analytic value that must separately
be made small.

For the active six-term row the coefficient norm of `h` is ten.  In the
general fixed-relation family the non-split growth audit proves that the
comparison matrices and their inverses have logarithmic height `o(N^u)`.
Thus (2.1) has no determinant-rank interpolation cost.

This differs from the failed graph completion.  The graph differential
changes the old relation quotient.  The non-split `D` is integrally equivalent
to `diag(J,1)` and therefore changes neither old homology nor its Smith data.

## 4. Finite and theta transport

Any old chain operator `T` compatible with `J` extends on `diag(J,1)` by the
identity, zero, or the declared unit-pair action appropriate to its degree.
Transport it to the non-split basis by `U,V`.  All commutative squares remain
commutative because this is conjugation by based isomorphisms.

At every finite place, `U,V` are unimodular.  The extra Smith factor is one,
so determinant valuations, primitive content and the once-paid finite owner
are unchanged.  The constant owner is fixed exactly by `U`; it is not merely
identified after tensoring with `Q`.  The separate `Cone(3)->Cone(1)`
comparison therefore remains the unique factor-three isogeny.

If the endpoint family is nested in `N`, choose the short Bezout vector on
the declared leading prefix and extend it by zeros.  In the active parabola
model the same two entries work at every prefix.  For a general primitive
defect row the rank-free short Bezout theorem gives a subcritical based
comparison at each cutoff.  A coherent all-cutoff choice is still part of
`UAR`; the present theorem says that no additional geometric target label is
needed after such a compatible actual family is available.

## 5. Exact metric transport

Suppose strong typed `GG` supplies positive target and source Grams
`G_B,G_A` on the actual based endpoint.  On the stabilized diagonal object
use

```text
G_B^0=diag(G_B,1),       G_A^0=diag(G_A,1).
```

Transport them to the non-split coordinates by

```text
G_B^ext=U^T G_B^0 U,
G_A^ext=V^(-T) G_A^0 V^(-1).                         (4.1)
```

Then the target map `U` and source map `V^(-1)` are exact isometries to the
stabilized object.  Determinants are unchanged because `det U=det V=+-1`.
Every quotient minimum and determinant-line norm is consequently identical.

If one insists on comparing (4.1) with a literal fixed-coordinate Gram, the
rank-one shear spectrum gives the exact distortion and strong `GG` makes it
subcritical.  Exact pullback is the cleaner contract.  This audit does not
construct the missing global Gram; it proves that the non-split DROC creates
no new metric gate once that Gram exists.

## 6. Revised conditional assembly logic

Let `AEI` denote invariance of the final Roy/product-formula criterion under
owner-preserving based elementary expansion with exact metric pullback.  The
previous conditional closure formula was

```text
FC and GG and UAR and (DROC or (FFB3 and AEO)).       (5.1)
```

The construction above proves `AEI`: at each finite place the comparison
determinants are units, at the infinite place (4.1) is an exact isometry, and
the scalar to which the product formula is applied is unchanged by (2.1).
It also proves

```text
GG and UAR and primitive owner split  =>  DROC.       (6.2)
```

provided the prescribed Roy row `h` is already among the actual analytic
rows on the embedded target and the defect family has the proved subcritical
height.  Under those typed hypotheses, (5.1) reduces to

```text
FC and GG and UAR and primitive owner split.          (6.3)
```

This is a real reduction of logical gates, not a proof of (5.3).  In
particular:

- `FC` still requires the compatible p-ordering minor theorem;
- `GG` still requires the actual linearized global source and joint frame;
- `UAR` still requires the arbitrary-relation, all-window actual family;
- that family must carry the integral normalized augmentation, equivalently
  the primitive owner split (2.1);
- the prescribed row `h` must still be the actual Roy-small row on the old
  embedded target; elementary expansion does not manufacture analytic
  smallness.

The remaining global content belongs to `GG` and `UAR`, namely compatibility
with the not-yet-emitted actual all-window assembly.  It is not a further
elementary-expansion or DROC label gate.

## 7. Reproduction

Run

```powershell
python computations/check_t4_absolute_elementary_droc_invariance.py
```

The checker verifies the non-split cocycle and unit Smith extension under the
integral augmentation hypothesis, literal Roy scalar restriction, exact owner
fixing, conjugation of a compatible chain operator, exact source/target metric
pullback, the determinantal-divisor criterion, and the rank-one Smith
counterexample when the owner split is absent.
