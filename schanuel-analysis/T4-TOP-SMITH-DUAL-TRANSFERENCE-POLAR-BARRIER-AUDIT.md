# T4 top-Smith dual-transference and polar barrier audit

Date: 2026-11-27

## 0. Verdict

Let `Gamma subset Lambda` be full lattices in `V`, let `K` be a centrally
symmetric convex body, and write

```text
lambda_esc(K;Lambda,Gamma)
 =min{||x||_K:x in Lambda\Gamma},
delta_quot(K;Lambda,Gamma)
 =min{||y||_(K polar):y in Gamma*\Lambda*}.          (0.1)
```

The hypothesis used by `TopSmithShortBodyEscape` is

```text
K intersect Lambda subset Gamma,
```

hence `lambda_esc>1` (with the usual harmless distinction between a closed
body and its interior).  Standard transference does **not** turn this into a
nontrivial top-Smith character.  From `mu(K,Gamma)>1`, a covering-radius
transference theorem only produces a short element of `Gamma*`; that element
may lie in `Lambda*` and therefore be the trivial character of
`Lambda/Gamma`.  Ordinary last minima have exactly the same type defect.

Even granting a quotient-sensitive strengthening of the strongest useful
form

```text
lambda_esc delta_quot <= poly(dim V),                 (0.2)
```

does not contradict non-escape.  For a Waldschmidt body cut out by
coefficient bounds and Roy-small analytic rows, polarity gives

```text
K polar
 =absconv({H_i^(-1)e_i} union {epsilon_r^(-1)a_r}).   (0.3)
```

At the active scale `epsilon_r=exp(-N^(u+o(1)))`.  Thus a polynomially
short polar certificate may use an analytic-row vertex whose ordinary
coefficient multiplier is

```text
epsilon_r^(-1)=exp(N^(u+o(1))).                       (0.4)
```

It pays the entire Roy exponent.  This is precisely the scale already
forced by the actual Roy near-kernel; it is not a subcritical conormal
certificate.

An exact integral strip model below shows more: a nonzero quotient character
can have arbitrarily small polar norm while every lattice point of `K` lies
in its kernel.  The dual vector is then a certificate **for confinement**,
not a contradiction to confinement.  Standard transference may meanwhile
select an even shorter vector in `Lambda*`, invisible to the finite quotient.

```text
ORDINARY_TRANSFERENCE_OUTPUT_LIES_IN_Gamma*:             TRUE
ORDINARY_TRANSFERENCE_FORCES_NONTRIVIAL_QUOTIENT_CLASS:   FALSE
RELATIVE_DUAL_PARAMETER_REQUIRED:                         delta_quot
RELATIVE_POLYNOMIAL_CERTIFICATE_GRANTED:                  STILL_INSUFFICIENT
WALDSCHMIDT_POLAR_ANALYTIC_VERTEX_LOG_HEIGHT:             N^(u+o(1))
ACTUAL_ROY_NEAR_KERNEL_INVERSE_LOG_LOSS:                  >=N^(u-o(1))
GENERIC_CONFLUENT_INVERSE_LOG_LOSS_EXPONENT:              9/5>u
DUAL_CERTIFICATE_CAN_CERTIFY_CONFINEMENT:                 TRUE
TOP_SMITH_SHORT_BODY_ESCAPE_FROM_TRANSFERENCE:            NOT_PROVED
SCHANUEL_PROVED:                                           FALSE
```

## 1. The exact dual object

The inclusions reverse under duality:

```text
Gamma subset Lambda,       Lambda* subset Gamma*,
(Lambda/Gamma)^hat = Gamma*/Lambda*.                  (1.1)
```

Consequently a top-Smith character must be represented by
`y in Gamma*\Lambda*`.  Its intrinsic polar length is not the length of an
arbitrary Smith-basis row.  It is the shifted-coset distance

```text
min_(z in Lambda*) ||y+z||_(K polar).                  (1.2)
```

Changing a representative by `z in Lambda*` leaves the character on
`Lambda/Gamma` unchanged and may change its coefficient norm drastically.
Any transference statement which omits this minimization is not invariant
under the finite quotient and cannot be used as `TopSmithShortBodyEscape`.

Now suppose `K intersect Lambda subset Gamma`.  For every
`x in Lambda\Gamma` and every `gamma in Gamma`, the difference
`x-gamma` is again in `Lambda\Gamma`, so

```text
dist_K(x,Gamma)>1.                                    (1.3)
```

In particular `mu(K,Gamma)>1`.  The usual covering-radius/polar-minimum
transference bound therefore gives a vector

```text
0 != y in Gamma*,        ||y||_(K polar)<=C_d,         (1.4)
```

where one may use any valid classical dimension bound `C_d`.  But (1.4)
does not say `y notin Lambda*`.  A vector of `Lambda*` has integral pairing
with every point of `Lambda`, hence is the zero quotient character.  This is
the precise point where ordinary Banaszczyk transference, flatness, or a
bound for the last ordinary minimum stops.

The quotient-sensitive statement (0.2) is a strictly additional relative
transference theorem.  This audit does not assert it as a consequence of a
named classical theorem.  We grant it in Sections 2--4 to test whether it
would close the Schanuel interface.  It does not.

## 2. Exact polarity of the Waldschmidt body

Split complex analytic rows into real rows.  In coefficient coordinates,
the relevant symmetric body has the form

```text
K={x: |e_i(x)|<=H_i for all i,
      |a_r(x)|<=epsilon_r for all r}.                  (2.1)
```

For a finite intersection of symmetric slabs, elementary polar calculus
gives the exact identity (0.3).  Equivalently,

```text
y in C K polar
```

if and only if it admits a decomposition

```text
y=sum_i alpha_i H_i^(-1)e_i
   +sum_r beta_r epsilon_r^(-1)a_r,
sum_i |alpha_i|+sum_r |beta_r|<=C.                    (2.2)
```

For the active Waldschmidt--Roy normalization,

```text
log H_i=N^(1+o(1)),
-log epsilon_r=N^(u+o(1)),       u=27/20.             (2.3)
```

The dimension is `d=N^(9/5+o(1))`.  Hence replacing `C` by any polynomial
in `d` adds only `O(log N)` to logarithmic height, but the analytic vertex in
(2.2) already contributes

```text
log(epsilon_r^(-1))=N^(u+o(1)).                       (2.4)
```

Thus a statement `delta_quot<=poly(d)` is metrically meaningful but
arithmetically critical.  It does not produce a Smith character whose
ordinary numerator, denominator, or conormal-row coefficients have
`o(N^u)` logarithmic height.

This also fixes the direction of implication.  If a character of order `q`
has a representative `y` with

```text
sup_(x in K)|y(x)|<1/q,                               (2.5)
```

then every lattice point of `K` on which `y` takes values in `(1/q)Z`
must have `y(x)=0`.  Such a very short dual character explains why the body
misses nonzero quotient classes.  It does not force a primal escape.

## 3. Exact integral analytic-strip model

Take integers `M>=1`, `q>=2`, put

```text
Lambda=Z^2,
a=(M,1),
Gamma={x in Z^2:a dot x=0 mod q},                     (3.1)
K_(eta,epsilon)
 ={x in R^2: |x_1|<=eta, |a dot x|<=epsilon},
0<epsilon<1.                                          (3.2)
```

The body is a full-dimensional parallelogram.  If `x in K intersect Z^2`,
then `a dot x` is an integer of absolute value below one, so it is zero.
Therefore

```text
K intersect Lambda subset Gamma.                      (3.3)
```

On the dual side,

```text
Gamma*=Z^2+Z(a/q),
K polar=absconv{e_1/eta,a/epsilon}.                   (3.4)
```

The class of `a/q` is nonzero in `Gamma*/Lambda*`, and

```text
||a/q||_(K polar)=epsilon/q.                          (3.5)
```

The ordinary coefficient norm of the same representative is at least
`M/q` and can be arbitrarily large.  Thus an arbitrarily short polar
character can be an arbitrarily tall coefficient row, exactly because it
is aligned with the thin analytic slab.

There is also a literal type counterexample for ordinary transference.  In
the basis `{e_1,a}`, the polar gauge is

```text
||alpha e_1+beta a||_(K polar)
 =eta|alpha|+epsilon|beta|.                            (3.6)
```

If `eta<epsilon/q`, then the trivial quotient vector
`e_1 in Lambda*` is shorter than every vector of
`Gamma*\Lambda*`; the latter have minimum (3.5).  A shortest-vector
transference theorem is therefore allowed to return `e_1` and reveal no
top-Smith information at all.

This model is not offered as the actual Waldschmidt matrix.  It proves that
the proposed inference from the abstract inputs

```text
non-escape + finite index + ordinary polar shortness
```

is false, and that even the desired relative polar shortness is compatible
with complete non-escape.

## 4. Comparison with the existing inverse barriers

Let `S_Roy` be the normalized real-grid jet map.  The actual selected
Waldschmidt polynomial satisfies

```text
||S_Roy(P)||<=exp(-N^u),                              (4.1)
```

while the same polynomial has a unit-sized long phase/branch output.  Hence
every propagation inverse on the actual Roy short space has logarithmic
loss at least

```text
N^u-o(N^u).                                           (4.2)
```

Equation (2.4) is exactly the dual form of (4.2): the polar of an
`exp(-N^u)` analytic strip contains the corresponding conormal row enlarged
by `exp(N^u)`.  Transference has moved the critical factor from a primal
near-kernel to a dual conormal coefficient; it has not reduced it.

For the unrestricted confluent phase-cell matrix, the known determinant and
target-specific spline give the still larger inverse-loss exponent

```text
t0+t1=9/5>27/20=u.                                    (4.3)
```

Therefore neither inverse estimate yields a contradiction with a
`poly(d) K polar` character.  The relative certificate is fully compatible
with both known near-kernels.

## 5. What would actually be sufficient

A useful dual theorem must be stronger than relative transference.  It must
produce a nontrivial class `y+Lambda*` together with a decomposition which
separates coefficient and analytic ownership:

```text
y=sum_i alpha_i H_i^(-1)e_i
   +sum_r beta_r epsilon_r^(-1)a_r,                   (5.1)
```

and prove, on the same top-Smith class, at least one of:

1. the analytic contribution cancels by an exact integral relation while
   preserving the nonzero class;
2. the total ordinary height of (5.1), including `epsilon_r^(-1)`, is
   `o(N^u)`;
3. a product-formula comparison charges the analytic conormal factor only
   once and leaves a strict positive rank defect;
4. a direct pairing theorem shows that an actual Roy-short point has
   nonzero value under the class.

Items 1--3 are dual versions of the existing
`RelationConditionedAnchorRankDefect`/`CommonRoyThetaTowerFrame` target.
Item 4 is already `TopSmithShortBodyEscape`; it cannot be inferred from the
existence of the character itself.

The new strict barrier is therefore:

```text
QuotientConormalSubcriticality(N):
  produce y_N in Gamma_N*\Lambda_N* and a polar decomposition
  whose analytic-row ownership has total logarithmic cost o(N^u),
  while the same class pairs nontrivially with an actual Roy-short point.
                                                               (5.2)
```

Without (5.2), duality merely relocates the current critical inverse loss.

## 6. Classical scope and reproduction

The classical inputs used here are only the standard dual-lattice identity,
polar calculus, and the type of the covering-radius/dual-minimum
transference theorem.  Banaszczyk's transference theorem and its convex-body
extensions bound an ordinary dual minimum; they do not by themselves state
the relative quotient conclusion (0.2).  The exact quotient Poisson
criterion is treated separately in
`T4-SMITH-QUOTIENT-POISSON-COUNTING-AUDIT.md` and is consistent with this
audit.

Run:

```powershell
python computations/check_t4_top_smith_dual_transference_polar_barrier.py
```

The checker verifies the dual quotient, the exact strip containment, the
polar gauge formula, the relative/trivial minimum gap, arbitrarily large
coefficient height at fixed polar norm, and the active exponent ledger.

