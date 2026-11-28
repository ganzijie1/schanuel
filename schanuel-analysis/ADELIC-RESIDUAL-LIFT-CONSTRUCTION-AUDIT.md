# Adelic residual lift construction audit

Date: 2026-11-26

## 0. Verdict

None of the currently emitted corrected Sylvester, branch-norm, or
Hermite--Lindemann data constructs `AdelicResidualLift` non-circularly.

The obstruction is not merely a missing estimate.  The fixed-curve norm
eliminates the branch variable `V` but leaves the free parameter `U`; after
evaluation at `x=log 2` its base is the transcendental field `Q(x)`, not a
number field.  Algebraic specialization restores a number field only by
losing the Roy-small distinguished value.  Requiring a specialization to
restore that smallness, control all conjugates and reflect zero polynomial
identities is already an anchored maximum-type transcendence measure.

The smallest viable replacement is therefore an
`AnchoredAdelicComparison` on the finite residual module.  It must be supplied
as genuinely new arithmetic input; ordinary branch norms and resultants do
not emit it.

## 1. Branch norm does not close the transcendence degree

Let

```text
F=Q(U)[V]/(G(U,V)).
```

The corrected endpoint takes the finite norm over `Q(U)`:

```text
Norm_(F/Q(U))(Q_m)=A_m(U) in Z[U].             (1.1)
```

This is useful because it is nonzero and retains the selected branch factor.
But at the distinguished point it gives

```text
A_m(x) in Q(x),  x=log 2,                     (1.2)
```

and `Q(x)` has transcendence degree one.  Taking further finite algebraic
extensions, traces or norms over `Q(U)` cannot change that: their outputs
remain rational functions of `U`.  Consequently they have no finite set of
number-field embeddings and no algebraic norm to `Q`.

For example,

```text
G(U,V)=V^2-U-1,  Q(U,V)=V+U
```

gives

```text
Res_V(G,Q)=U^2-U-1,
```

still a nonconstant parameter polynomial.  This is the generic type, not an
exception.

The branch values `v_s(x)` do not help.  They are algebraic over `Q(x)`, not
over `Q`; their branch norm is exactly (1.2).

## 2. Algebraic specialization tradeoff

Choose an algebraic number `alpha` and replace `A_m(x)` by `A_m(alpha)`.
This produces a number-field element.  However, the distinguished Roy bound
transfers only through

```text
|A_m(alpha)|
 <= |A_m(x)|+|alpha-x| sup_[x,alpha]|A_m'|.    (2.1)
```

Since `|A_m(x)|=exp(-N^u+o(N^u))` and the derivative bound is
`exp(o(N^u))`, retaining the gain requires

```text
|alpha-x| <= exp(-N^u+o(N^u)).                 (2.2)
```

There are then four simultaneous obligations.

1. `alpha` must have degree larger than every residual degree; otherwise
   `R(alpha)=0` need not imply `R=0`.
2. The denominator used to make every `R(alpha)` integral must be charged
   once and have logarithm `o(N^u)`.
3. The sum of positive logarithms over all non-distinguished embeddings must
   be `o(N^u)`.
4. The chosen distinguished embedding must satisfy (2.2).

These four clauses already imply the missing maximum-type lower bound.  If
`R in Z[U]` is a nonzero residual in the allowed module, degree injectivity
makes `R(alpha)` nonzero.  The product formula and clauses 2--3 give

```text
log|R(alpha)| >= -o(N^u),
```

while (2.1)--(2.2) transfer any Roy-scale value of `R(x)` to a contradiction.
Thus constructing such `alpha` uniformly would solve the exactification gate
itself.  It cannot be cited as a consequence of the existing branch norm.

Conversely, choosing low-degree `alpha` avoids the height burden only by
destroying zero descent: its minimal polynomial is a nonzero integer
polynomial which vanishes at `alpha`.  Specialization is injective on the
residual module only when `deg(alpha)` exceeds its maximal `U` degree.

## 3. Exact Hermite--Lindemann specialization is impossible

One might try to preserve both coordinates by requiring

```text
alpha algebraic, exp(alpha)=2.                 (3.1)
```

Hermite--Lindemann rules this out: the exponential of a nonzero algebraic
number is transcendental.  Reversing the choice does not help.  Fixing the
algebraic multiplicative coordinate `2` forces every logarithm branch
`log 2+2 pi i k` to be transcendental.

Hermite--Pade approximants to `exp(U)-2` can produce algebraic determinants,
but their normalization and all-place height are precisely the data of a
quantitative transcendence measure.  The existing single-logarithm measure
has degree-times-height cost and is supercritical.  Calling its determinant
an adelic lift does not amortize that cost.

## 4. Coefficient-side norms lose distinguished smallness

Another algebraic construction is to retain the coefficient vector of
`R_m(U)` or take its content, a coefficient resultant, or a determinant of
several residual polynomials.  These are integers, so the number-field type
is valid and denominator cost can be zero.  But the essential domination
clause fails:

```text
R(U)=qU-p,  p/q -> x
```

has `|R(x)| ->0` while its primitive coefficient norm tends to infinity.
Taylor translation at `x` merely moves the smallness into one transcendental
column; complementary coefficient minors retain their full height.  This is
the one-functional barrier in a different notation.

There is also no fixed algebraic linear replacement for evaluation at `x`.
Let `phi:Z[U]_(<=1)->O_K` be additive and zero-reflecting, and write at one
embedding

```text
a=sigma(phi(U)), b=sigma(phi(1)).
```

For convergents `p/q` to `x`, domination by `|qx-p|` would require

```text
|qa-pb| <= C |qx-p|.                           (4.1)
```

But `b!=0`, and `a/b` is algebraic whereas `x` is transcendental, so the
left side grows like `q|a-bx|` while the right side tends to zero.  Hence no
fixed number-field linear functional can both reflect zero and dominate
evaluation at `log 2`.  A selected-vector nonlinear construction must add
new arithmetic information.

## 5. Candidate audit against all required clauses

```text
candidate                     distinguished  other places  denom  zero descent  endpoint
branch norm over Q(U)         yes            NO NUMBER FIELD yes  function-level yes
evaluate at fixed algebraic a no             bounded casewise yes  only if deg a>D uncontrolled
exp(alpha)=2, alpha algebraic impossible      --           --     --            --
coefficient content/minors    no              yes           yes    partial       may preserve
Hermite-Pade algebraicization only with transcendence-measure cost; currently supercritical
Subspace Theorem directly     TYPE-INVALID: coefficients/branches lie over Q(log 2)
```

In particular, a denominator paid once does not repair a missing number
field, and endpoint preservation does not repair the absence of distinguished
smallness.

## 6. Minimal viable interface

Let `M_N` be the finite free `Z`-module spanned by the labelled residual
polynomials actually used by an approximate annihilator.  The least
non-circular sufficient input is:

> **AnchoredAdelicComparison.**  Emit a number field `K_N`, an integral
> lattice `L_N`, and a based map `Psi_N:M_N->L_N` such that:
>
> 1. for the selected residuals, one distinguished embedding of `Psi_N(R)`
>    is bounded by `exp(o(N^u))|R(log 2)|` (or by the corresponding maximum
>    of Roy-controlled literal residuals);
> 2. denominator plus the sum of all other-place positive logarithms is
>    `o(N^u)` **once for the whole residual vector**, not per coordinate;
> 3. `Psi_N(R)=0` implies `R=0` on `M_N`;
> 4. the based kernel of `Psi_N` is disjoint from the labelled nonzero
>    Sylvester endpoint, so quotienting does not erase the contradiction
>    object.

The product-formula exactification theorem then applies.  Clause 1 cannot be
replaced by equality between an algebraic and transcendental residual.  Clause
3 prevents low-degree specialization from manufacturing false zeros.  Clause
4 is the endpoint-preservation condition missing from a bare norm argument.

Existence of this interface is essentially an anchored maximum-type theorem,
but the formulation is narrower: it is required only on the actual finite
residual module and permits a shared adelic vector cost.  No current corrected
Sylvester construction proves it.

## 7. Status

```text
BRANCH NORM REMOVES V BUT NOT U                      PROVED
BRANCH FIELD AT log(2) IS A NUMBER FIELD             FALSE
ALGEBRAIC SPECIALIZATION AUTOMATICALLY RETAINS SMALLNESS FALSE
LOW-DEGREE SPECIALIZATION HAS ZERO DESCENT            FALSE
EXACT ALGEBRAIC exp(alpha)=2 SPECIALIZATION           IMPOSSIBLE
COEFFICIENT NORM DOMINATED BY VALUE AT log(2)         FALSE
CURRENT RESULTANT DATA EMITS ADELIC RESIDUAL LIFT     NO
ANCHORED ADELIC COMPARISON                            OPEN
TWO-LOGARITHM SCHANUEL CASE                           OPEN
SCHANUEL                                               NOT CLAIMED
```

## 8. Reproduction

Run

```powershell
python computations/check_adelic_residual_lift_construction_audit.py
```

The checker verifies the nonconstant function-field norm, specialization
zero-descent threshold, coefficient/value separation, and the status anchors
using only small exact computations.

## 9. Precision-cost conservation refinement

`ANCHORED-ADELIC-COMPARISON-CONSERVATION-AUDIT.md` separates the four clauses
of the interface and proves two further facts.

First, zero reflection and endpoint preservation are available independently
from coefficient embedding on the actual finite residual module.  If
`Psi_N` itself is injective, its endpoint-kernel clause is redundant; that
clause is separate only for a weaker quotient/descent map.

Second, encoding the single functional `R |-> R(log 2)` to precision
`exp(-lambda)` in an Archimedean adelic norm adds exactly `lambda` to the
determinant-line degree.  Polarity returns the reciprocal
`exp(lambda)` direction, and the product formula forces the same amount into
the other places for every nonzero algebraic output.  This applies equally to
algebraic specialization, Hermite--Pade/Mahler determinants and a positive
atomic place on `Q(U)`.

Thus the remaining target is strictly smaller than an unspecified adelic
lift: it must produce a **relation-conditioned anchor-rank defect** on the
same norm-Hasse/Sylvester block.  Standard direct-sum and specialization
constructions have defect zero.  This refinement leaves
`AnchoredAdelicComparison` open, but rules out treating its once-paid cost as
automatically subcritical.
