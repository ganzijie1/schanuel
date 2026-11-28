# Anchored adelic comparison: precision-cost conservation audit

Date: 2026-11-26

## 0. Verdict

On the actual finite residual module, coefficient embedding closes zero
reflection and preservation of the nonzero Sylvester endpoint.  It does not
close distinguished domination.  Conversely, an Archimedean norm can encode
evaluation at `x=log 2` exactly, but encoding precision `exp(-lambda)` adds
exactly `lambda` to its determinant-line degree.  Polarity and integer
transference return the same amount in the dual direction.

This gives a method-independent conservation law for the standard candidates:

```text
anchored gain at one place <= determinant/other-place cost
```

for every nonzero algebraic output.  Algebraic specialization,
Hermite--Pade determinants, Mahler determinants, number-field slopes and a
positive atomic function-field place all obey this same inequality.  Thus
none of them, without an additional relation-conditioned cancellation, emits
the required `o(N^u)`-cost `AnchoredAdelicComparison`.

This is not a no-go for every curve-conditioned adelic theorem.  It strictly
narrows the missing input: one must prove a genuine anchor-rank defect on the
same norm-Hasse/Sylvester block, rather than repackage one small evaluation in
adelic language.

## 1. The actual finite module and the four duties

Let

```text
M_N subset Z[U]_(<=D_N)
```

be the finite module spanned by the labelled residual polynomials used after
the Roy vector has been fixed.  It contains the selected nonzero literal
Sylvester endpoint `A_m(U)`.  Put

```text
S_N=-log max |R_i(x)|,       x=log 2,
h_N=the already charged coefficient/denominator budget.
```

On the production track the intended regime is

```text
S_N=N^u-o(N^u),       h_N=o(N^u).              (1.1)
```

The proposed comparison has four logically different duties:

1. distinguish the selected evaluation;
2. pay all other places only once and subcritically;
3. reflect zero on `M_N`;
4. retain the labelled nonzero endpoint.

Duties 3 and 4 are algebraically easy in isolation.  The coefficient map

```text
Coeff: M_N -> Z^(D_N+1),
R=sum_j c_j U^j |-> (c_0,...,c_D)              (1.2)
```

is injective and sends every nonzero endpoint to a nonzero vector.  If duty 3
is stated as injectivity of the same based map, duty 4 is automatic.  A
separate duty 4 is needed only for a weaker quotient/descent map with a
nontrivial kernel.

The coefficient map does not satisfy duty 1: coefficient size is not
dominated by `|R(log 2)|`.  The obstruction is therefore precisely the
compatibility of duties 1--2 with the already closed algebraic duties, not
zero reflection by itself.

## 2. Exact Arakelov degree of one anchored direction

Work first on the full rational coefficient space

```text
V_D=Q[U]_(<=D).
```

In the monomial basis define

```text
T_x(c_0,...,c_D)
 =(c_0+c_1 x+...+c_D x^D,c_1,...,c_D).         (2.1)
```

The matrix of `T_x` is upper triangular with determinant one.  For
`lambda>=0`, put at the selected real place

```text
||R||_(x,lambda)
 =max(exp(lambda)|R(x)|,|c_1|,...,|c_D|).      (2.2)
```

This is a genuine norm even though `x` is transcendental.  Its unit ball is
the inverse image under `T_x` of

```text
[-exp(-lambda),exp(-lambda)] x [-1,1]^D.
```

Consequently

```text
vol B_(x,lambda)=2^(D+1) exp(-lambda),
deg_det(B_(x,lambda))-deg_det(B_(x,0))=lambda. (2.3)
```

The identity is independent of `D`: paying for one anchored scalar direction
only once is possible, but the once-paid amount is the **full precision**
`lambda`, not `o(lambda)`.  Taking `lambda=S_N-o(S_N)` therefore consumes the
entire Roy exponent.  Complement norms for coefficient height add further
nonnegative charges; they cannot create a strict margin.

This also explains why an arbitrary adelic vector-bundle norm does not give a
product-formula contradiction for free.  A transcendental evaluation is
allowed in an Archimedean norm, but the change of that norm is part of the
Arakelov degree.  Omitting the term `lambda` in (2.3) is exactly omitting the
missing arithmetic estimate.

### 2.1 Several Hasse components do not share this charge automatically

Suppose there are `k` labelled residual components, each in a copy of
`Q[U]_(<=D)`, and all are evaluated at the same `x`.  Before an exact relation
between components is proved, the anchored chart is

```text
direct_sum_(i=1)^k (diag(exp(lambda),1,...,1) T_x).
```

Its determinant and unit-ball volume factors are

```text
exp(k lambda),             exp(-k lambda),       (2.4)
```

respectively.  Sharing the numerical point `x` does not identify the `k`
coefficient summands.  Integral row or column mixing has determinant `+/-1`
and leaves (2.4) unchanged.

Reducing the charge from `k lambda` to `r lambda`, with `r<k`, therefore
requires `k-r` exact based relations among the labelled components.  Those
relations must preserve the Sylvester endpoint.  Numerical Roy smallness and
the fact that the components arise from one Hasse deformation do not provide
such relations.  This is the precise rank statement hidden by the phrase
"shared other-place cost."

## 3. Polarity and integer transference do not reduce the charge

The polar body of (2.2), in the dual coordinates of (2.1), has width
`exp(lambda)` in the anchored dual direction.  Up to the dimension-dependent
cube/cross-polytope constant,

```text
vol(B_(x,lambda)) vol(B_(x,lambda)^*)
```

is independent of `lambda`.  Thus Mahler polarity and standard transference
move the factor `exp(lambda)` from the primal body to its polar; they do not
replace it by a polynomial factor.

The rank-two diagonal model already has the complete phenomenon:

```text
C_lambda=diag(exp(-lambda),exp(lambda)),
det C_lambda=1.                                  (3.1)
```

One coordinate is exponentially small and the other is exponentially large.
Successive minima or a short-dual-vector theorem can exchange the two, but
cannot make both costs subcritical.  Hence integer transference is useful
only after a separate theorem has produced cancellation in the common
determinant line.

## 4. Product-formula conservation for every algebraic output

Let `K` be a number field and let `eta` be a nonzero algebraic output of any
candidate construction.  With normalized local weights and a distinguished
place `v_0`, the product formula gives

```text
-n_(v_0) log|eta|_(v_0)
 =sum_(v!=v_0) n_v log|eta|_v
 <=sum_(v!=v_0) n_v log^+|eta|_v.              (4.1)
```

For a fractional output, the finite denominator contribution is added to the
right side.  Therefore

```text
|eta|_(v_0)<=exp(-S_N+o(S_N)), eta!=0
 => other-place-plus-denominator cost >= S_N-o(S_N). (4.2)
```

Equation (4.2) holds already in rank one.  A high-dimensional shared lattice
does not weaken it for the particular nonzero exterior coordinate which
retains the endpoint.

The determinant version is equally direct.  If a Hermite--Pade or Mahler
construction emits a nonzero determinant `Delta`, apply (4.1) to `Delta`.
If the selected row or block makes

```text
log|Delta|_(v_0)<=-S_N+H_comp,
```

then its other-place determinant cost is at least `S_N-H_comp`.  If instead
the construction makes `Delta=0`, it has lost zero reflection or endpoint
preservation until a separate based descent theorem proves otherwise.
Thus the exact-determinant alternative is

```text
nonzero determinant -> full compensating cost;
zero determinant    -> a new exact descent theorem is required.   (4.3)
```

This is why the determinant identities in classical Hermite--Pade theory do
not by themselves supply the missing comparison.  Their value is structural;
the product formula still accounts for the selected precision exactly.

## 5. Function-field and adelic-curve specialization

Evaluation `U |-> x` defines an Archimedean absolute value on `Q(U)` because
`x` is transcendental.  It is not a closed algebraic point of the arithmetic
curve.  Suppose nevertheless that a proper adelic-curve structure assigns it
a positive atomic weight `w`.  For every nonzero `R in Q(U)`, the product
formula forces

```text
integral_(omega!=omega_x) log^+|R|_omega dnu(omega)
 >= w(-log|R(x)|).                               (5.1)
```

If `w=0`, the selected evaluation has no product-formula leverage.  If
`w>0`, a Roy-small residual of size `exp(-S_N)` forces compensating cost at
least `w S_N`.  Rescaling the atom rescales both the useful gain and the cost.
Therefore a finitely generated-field product formula cannot attach a free
positive atom at `log 2`; it has the same conservation law as (2.3)--(4.2).

## 6. Algebraic specialization: what it does close

Let `alpha` be algebraic of degree greater than `D_N`.  Then

```text
ev_alpha:M_N -> Q(alpha), R |->R(alpha)          (6.1)
```

is injective, so it closes zero reflection and endpoint preservation.  To
transfer the Roy estimate one still needs

```text
|alpha-x| sup |R'| <= exp(-S_N+o(S_N)).          (6.2)
```

If the transferred value is nonzero, (4.2) forces full compensating height.
If it is zero, injectivity forces `R=0`.  Choosing low degree avoids some
height only by destroying injectivity.  Taylor, Hermite--Pade, rational
perturbation and function-field specialization are therefore different ways
of entering the same dichotomy, not independent sources of margin.

## 7. Candidate-by-candidate result

| Candidate | Distinguished domination | Shared other-place cost | Zero reflection | Endpoint | Result |
|---|---|---|---|---|---|
| coefficient embedding | no | coefficient budget only | yes | yes | closes duties 3--4 only |
| algebraic specialization, degree `>D_N` | only at precision (6.2) | at least transferred precision if nonzero | yes | yes | critical, no margin |
| Hermite--Pade/Mahler determinant | possible upper bound | (4.1) charges the same determinant | only if determinant nonzero/descent proved | conditional | critical or exact-descent gate |
| Arakelov slopes on `Q^(D+1)` | encoded by (2.2) | determinant degree exactly `lambda` | yes as vector space | yes | full anchor charge |
| integer transference | moves smallness to polar | reciprocal width `exp(lambda)` | no new descent | unchanged | conservation |
| function-field atom at `x` | yes if weight positive | at least `w S_N` | function-level | yes | weight zero or critical cost |

No row of this table gives duties 1--4 with `o(S_N)` total cost.

## 8. Strictly smaller surviving target

The remaining theorem should not be called a generic adelic lift.  Its
additional content must be visible as a rank defect on the actual relation-
conditioned block.

> **Relation-conditioned anchor-rank defect.**  On the same labelled
> norm-Hasse/Sylvester block formed from the fixed relation `G` and selected
> Roy polynomial `P_N`, construct a based exterior coordinate which retains
> the nonzero endpoint and for which the number of independently Roy-small
> distinguished directions is strictly larger than the number of anchored
> determinant directions charged at the other places.  All basis changes,
> finite denominators and complementary directions must have total logarithmic
> cost `o(N^u)`.

For ordinary coefficient embedding, direct-sum Hasse blocks, algebraic
specialization and classical Hermite--Pade determinants, the two ranks are
equal: the anchor-rank defect is zero.  A positive defect can only come from
new structure coupling the relation curve, the translated Roy grid and the
invariant Hasse block before coefficient directions are separated.  This is
the adelic form of the curve-conditioned grid/block compression target, and
it is still open.

## 9. Status

```text
COEFFICIENT ZERO REFLECTION                         PROVED
NONZERO ENDPOINT PRESERVATION UNDER COEFFICIENT MAP PROVED
ONE-DIRECTION ARAKELOV DEGREE CHARGE               EXACTLY lambda
INTEGER TRANSFERENCE REMOVES ANCHOR CHARGE          FALSE
NONZERO ALGEBRAIC OUTPUT HAS SUBCRITICAL OTHER COST FALSE AT ROY PRECISION
POSITIVE FUNCTION-FIELD ATOM IS FREE                FALSE
CLASSICAL HERMITE-PADE DETERMINANT CLOSES COMPARISON NO
STANDARD CANDIDATES HAVE POSITIVE ANCHOR-RANK DEFECT NO
RELATION-CONDITIONED ANCHOR-RANK DEFECT              OPEN
ANCHORED ADELIC COMPARISON                           OPEN
TWO-LOGARITHM SCHANUEL CASE                         OPEN
SCHANUEL                                             NOT CLAIMED
```

## 10. Reproduction

Run

```powershell
python computations/check_anchored_adelic_comparison_conservation.py
```

The checker verifies the unit-determinant evaluation chart, the exact
anchored volume factor, polar determinant reciprocity, a quadratic-unit
product-formula model, coefficient zero reflection and all status anchors.
It uses only fixed small exact matrices.
