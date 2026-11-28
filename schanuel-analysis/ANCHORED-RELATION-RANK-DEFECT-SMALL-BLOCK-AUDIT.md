# Anchored relation-rank defect: exact small-block audit

Date: 2026-11-26

## 0. Verdict

The ordinary exact-relation interpretation of a positive anchor-rank defect
is impossible on the actual scalar residual module.  Put

```text
x=log 2,   M_N subset Q[U].
```

Since `x` is transcendental, evaluation at `x` is injective on `Q[U]`.
Consequently, for every finite labelled family of norm-Hasse/Sylvester
residuals, the rational based relations between their coefficient vectors
are exactly the rational based relations between their anchored values.
Quotienting by exact based relations lowers the coefficient rank and the
anchored rank by the same amount.  Its anchor-rank defect is therefore zero.

An explicit six-row norm-Hasse block below has three exact integral
relations.  They survive unchanged at the formal anchor, the quotient has
rank three on both sides, and a selected nonzero Sylvester endpoint remains
nonzero.  Thus endpoint compatibility does not create the missing defect.

This does not rule out a nonlinear exterior or saturated determinant-line
cancellation.  It does rule out counting Roy-small numerical values as extra
exact relations.  Any surviving `AnchoredAdelicComparison` must produce a
metric/torsion defect in the same exterior endpoint, not an ordinary
rational rank defect in the scalar residual polynomials.

## 1. General zero-defect lemma

Let `f_1,...,f_s` be the labelled residual polynomials emitted by the fixed
relation, selected Roy polynomial, invariant Hasse deformation and literal
Sylvester construction.  Define

```text
C: Q^s -> Q[U],       a |-> sum_i a_i f_i(U),
E_x: Q^s -> R,        a |-> sum_i a_i f_i(x).
```

The second map is viewed as a map of rational vector spaces; its image lies
in the finite-dimensional rational span of `1,x,...,x^D`.  Since `x` is
transcendental,

```text
ev_x: Q[U]_(<=D) -> R
```

is injective.  Hence

```text
ker_Q C = ker_Q E_x,
rank_Q C = rank_Q E_x.                         (1.1)
```

The same equality holds after any integral unimodular row mixing and after
saturating the common rational relation lattice.  If `K=ker_Q C`, then

```text
Q^s/K  ~= im C ~= im E_x.                      (1.2)
```

Thus the number of exact based relations is not an independently reusable
source of anchored gain.  Each relation removes one coefficient direction
and the same anchored direction.

The statement is deliberately about exact rational/integral relations.
Relations with coefficients chosen after evaluating at `x`, or approximate
relations such as `|f_i(x)| << 1`, are not based algebraic relations and
cannot be used in an adelic determinant quotient without paying their
precision.

## 2. A small relation-conditioned norm-Hasse/Sylvester block

To expose the matrices, take the fixed irreducible model

```text
G(U,V)=V^2-(U+1),       P(Z,W)=Z+W.
```

This model is not asserted to be the hypothetical relation through
`(log 2,log 3)` and `P` is not asserted to be Roy-small.  It uses exactly the
same norm-Hasse/Sylvester construction and tests its algebraic rank
mechanism.  For `m=0,1,2`, put `w_m=3*2^m` and

```text
F_m(U,t)=Res_V(G(U,V),mU+V+t+w_m exp(t)),
f_(m,k)(U)=partial_t^k F_m(U,t)|_(t=0),  k=0,1.
```

In row order `(0,0),(0,1),(1,0),(1,1),(2,0),(2,1)`, the block is

```text
8-U,
24,
U^2+11U+35,
14U+84,
4U^2+47U+143,
52U+312.
```

Its coefficient matrix in columns `1,U,U^2` is

```text
[  8  -1  0 ]
[ 24   0  0 ]
[ 35  11  1 ]
[ 84  14  0 ]
[143  47  4 ]
[312  52  0 ],                                  (2.1)
```

of rank three.  A saturated rational relation basis may be represented by
the three integral rows

```text
( 84,-49,  0, 6,0,0),
( 24, -9,-32, 0,8,0),
(156,-91,  0, 0,0,3).                           (2.2)
```

Each row annihilates (2.1).  Replacing `U` by a formal transcendental `X`
does not alter the coefficient matrix, so the anchored values have the same
rank and exactly the same relation kernel.  This is a literal low-cutoff
instance of (1.1), not a floating-point rank test.

## 3. Endpoint compatibility

Choose the literal zeroth endpoint

```text
A_0(U)=f_(0,0)(U)=8-U.
```

It is nonzero as a polynomial and `A_0(x)!=0` by transcendence of `x`.
Under the quotient by the exact relation kernel, the class of the first
label maps to `8-U`, hence is nonzero.  The endpoint is therefore retained,
while both coefficient and anchored ranks remain three:

```text
six labels / three exact relations
       -> coefficient quotient rank 3
       -> anchored quotient rank    3
       -> anchor-rank defect         0.          (3.1)
```

The same endpoint conclusion holds generally: a labelled nonzero residual
cannot enter `ker C`, and its value at `x` cannot vanish.  Endpoint retention
does not turn (1.1) into a strict inequality.

## 4. Numerical smallness is not an exact relation

For a concrete separation, let

```text
q=693147/1000000,       h(U)=U-q.
```

Then `h(log 2)` is numerically small, but `h` is a nonzero polynomial and is
rationally independent from the constant polynomial `1`.  The coefficient
rank of `(1,h)` and its formal-anchor rank are both two.  Making a better
rational approximation makes the value smaller without changing either
rank.  Declaring this small value to be a relation would silently replace an
Archimedean estimate by an exact algebraic quotient, precisely the invalid
step excluded by the conservation audit.

Roy smallness is much stronger and highly structured, but it remains
numerical smallness until a separate exact theorem emits a kernel.  If such
a theorem emits a rational kernel inside `Q[U]`, (1.1) says that it still
cannot yield a positive ordinary anchor-rank defect.

## 5. Smallest surviving structure

The rank target must therefore be replaced by a strictly more structured
one.  A viable next statement would have to live before scalar coefficient
directions are separated and after common determinantal content is
cancelled.  One precise form is:

> On the fixed-Roy adjacent exterior endpoint, construct a saturated
> mapping-cone coordinate whose selected Archimedean wedge contains more
> Roy-small branch factors than the logarithmic height of its primitive
> other-place Pluecker coordinate, while retaining the labelled nonzero
> Sylvester endpoint.  Bound every saturation index, denominator and
> complementary direction by `o(N^u)`.

This is a **metric/exterior defect**, not a rank defect of the scalar map
`span_Q{f_i}->Q[U]`.  Natural places to seek it are the finite-cutoff adjacent
determinantal quotient

```text
I_(r+1)(M_N) / (m I_r(B_N))
```

after primitive-content cancellation, or a relation-curve mapping cone
before taking the norm.  Either route must exhibit an exact same-object map;
ordinary direct sums, rational row relations, and evaluation at `log 2`
cannot supply it.

## 6. Status

```text
EXACT BASED RELATIONS = ANCHORED RATIONAL RELATIONS   PROVED
ORDINARY SCALAR ANCHOR-RANK DEFECT                    ZERO
SIX-ROW NORM-HASSE BLOCK RELATION KERNEL              COMPUTED EXACTLY
SELECTED SYLVESTER ENDPOINT SURVIVES RELATION QUOTIENT PROVED
NUMERICAL ROY SMALLNESS IS AN EXACT RELATION           FALSE
POSITIVE METRIC/EXTERIOR DEFECT                        OPEN
ANCHORED ADELIC COMPARISON                             OPEN
TWO-LOGARITHM SCHANUEL CASE                            OPEN
SCHANUEL                                                NOT CLAIMED
```

## 7. Reproduction

Run

```powershell
python computations/check_anchored_relation_rank_defect_small_block.py
```

The checker uses exact symbolic/rational arithmetic.  It verifies the
resultant-Hasse construction, all six polynomials, the coefficient rank, the
three integral relations, formal-anchor rank equality, endpoint survival,
the rational-approximation nonrelation, and the status anchors.
