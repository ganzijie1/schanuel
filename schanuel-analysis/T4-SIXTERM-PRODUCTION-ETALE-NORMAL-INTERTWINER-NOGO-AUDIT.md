# T4 six-term production-to-etale-normal intertwiner no-go audit

Date: 2026-11-27

## 0. Verdict

There is no natural universal identity

```text
production T-3 = Roy orbit t = relation normal x=f_1. (0.1)
```

The three parameters have different owners:

```text
T : multiplier/production degree and the eta TSym polynomial chart;
t : analytic flow parameter of D=partial_Z+W partial_W;
x : etale relation-normal parameter f_1 with Df_1(xi)!=0.
```

Two of the three comparisons are available:

1. `t <-> x` is the triangular local substitution constructed in the local
   etale-chart audit;
2. eta `TSym^h` dehomogenization followed by translation at `T=3` is the
   unimodular production Hasse matrix `J_h(3)`.

There is no current based map joining the production `T` packet to the Roy
`t` packet on the same raw columns.  Equality of their ranks does not supply
one.

The minimal counterexample already occurs at depth two.  Temporarily give
the proposal its most favorable interpretation by identifying production
`T` with the raw coordinate `W`.  At the node `(Z_0,W_0)`, take

```text
P(Z,W)=Z-Z_0.                                           (0.2)
```

Every `W`-Hasse derivative of `P` at the node is zero, but

```text
(D P)(Z_0,W_0)=1.                                      (0.3)
```

Hence no row matrix, based or rational, can recover the Roy orbit jet vector
from the production Hasse vector on the full raw polynomial lattice.  The
actual production `T` is not even the raw `W` coordinate, so (0.2)--(0.3)
is a fortiori an obstruction to the currently typed identity.

A comparison does exist on the restricted subspace `P=P(W)`.  There
`D=W partial_W`, and ordinary Roy rows are related to production Hasse rows
by the Stirling matrix

```text
D^k P(3)=sum_(j=0)^k S(k,j) 3^j j! partial_W^[j]P(3). (0.4)
```

Its determinant through depth `H` is

```text
3^(H(H-1)/2) product_(k=0)^(H-1) k!.                  (0.5)
```

This restricted repair cannot host the current Wronskian columns
`Z^j D^aP_N`, because they depend on `Z` for `j>0`.  Thus it is a genuine
sufficient special case, not a solution for the active columns.

The minimum general replacement is an explicit arithmetic orbit
factorization on the selected rank-`H` raw lattice.  It must emit a based
map `Phi_H` to one production polynomial variable and intertwine evaluation
and the derivation.  No current artifact supplies such a map.

```text
UNIVERSAL_PRODUCTION_T_EQUALS_ROY_T:                FALSE
UNIVERSAL_PRODUCTION_T_EQUALS_RELATION_X:           FALSE
MINIMAL_DEPTH2_KERNEL_COUNTEREXAMPLE:               P=Z-Z_0
ETA_TSYM_TO_PRODUCTION_HASSE:                       PROVED_UNIMODULAR
ROY_T_TO_RELATION_X_HASSE:                          PROVED_CONDITIONAL
PRODUCTION_HASSE_TO_ROY_ORBIT_ON_FULL_RAW_LATTICE: IMPOSSIBLE
PRODUCTION_HASSE_TO_ROY_ORBIT_ON_P_OF_W:            PROVED_STIRLING
P_OF_W_RESTRICTION_CONTAINS_WRONSKIAN_COLUMNS:      FALSE
WRONSKIAN_ANALYTIC_T_FACTORIZATION_IS_BASED:        FALSE_Q0_POWER
SAME_RAW_COLUMNS_BASED_ORBIT_FACTORIZATION:         OPEN_EXTRA_CONDITION
FIXED_8_3_NUMERICAL_THREE_IDENTIFIES_PARAMETERS:    FALSE
COMPARISON_DENOMINATOR_EXPONENT_IF_FACTORABLE:      2rho=6/5
SCHANUEL_PROVED:                                    FALSE
```

## 1. The exact four-object diagram

The active construction contains four Hasse packets, not one:

```text
eta TSym packet
  --dehomogenize--> Z[T]_(<=h)
  --J_h(3)--> H_prod;

raw Roy polynomial P
  --orbit flow--> H_t(P)=(D^kP/k!)(xi)
  --M_x^(-1)--> H_x(P);

raw Roy polynomial P
  --ordinary jets--> (D^kP)(xi)
  --Theta--> sum_k f_1^k (D^kP)(xi) in Q_H.
```

The first line is integral and has determinant one.  The second line is
triangular after localizing at `lambda=Df_1(xi)`, with determinant
`lambda^(-H(H-1)/2)` in the displayed direction.  The third line is the
same-column ordinary Roy/Rees attachment and differs from divided orbit
jets by `diag(0!,1!,...,h!)`.

The missing horizontal arrow is

```text
H_prod  --Psi_H?--> H_t(P) or H_x(P).                 (1.1)
```

Its source is a fixed integral coefficient lattice.  Its proposed target
depends on the raw polynomial, the Roy evaluation point, and the analytic
flow.  A matrix between the two output spaces is meaningful only after one
map from the same raw column lattice into both sides has been declared.

The existing external map `Theta_H` does not declare (1.1).  It places the
already computed ordinary Roy rows into labelled Rees layers.  Conversely,
`J_h(3)` acts on the abstract eta/production coefficient polynomial.  These
two facts close the vertical arrows but not the horizontal one.

## 2. Strict kernel counterexamples

Suppose first that production `T` is interpreted as `W`, the only raw
coordinate whose selected numerical value is visibly `3`.  Define

```text
H_W(P)=(partial_W^[k]P(Z_0,3))_(0<=k<h),
H_D(P)=(D^kP(Z_0,3))_(0<=k<h).                         (2.1)
```

For (0.2),

```text
H_W(P)=0,       H_D(P)=(0,1,0,...).                    (2.2)
```

Thus `ker H_W` is not contained in `ker H_D`.  A factorization
`H_D=Psi_H H_W` is impossible for every `H>=2`, even over `C` and even if
no integrality condition is imposed.

Interpreting production `T` as `Z` merely swaps the witness: take
`P=W-W_0`.  Its `Z`-Hasse vector is zero, while `DP(Z_0,W_0)=W_0!=0`.
No single ambient coordinate captures the two-component Roy vector field on
the full polynomial ring.

There is already an order-zero node obstruction in the actual typed
production model.  A production monomial `E_s` evaluates to `3^s`; a raw
multiplier monomial at a Roy node `y` evaluates to `y^s`.  Equality for
`s=1` requires `y=3`, which is not part of Roy's arbitrary-node
quantifiers.  Consequently a universal comparison cannot be obtained by
renaming the production variable.

## 3. The exact restricted Stirling comparison

On `k[W]`, the Roy derivation is the Euler operator `E=W partial_W`.
The standard operator identity

```text
E^k=sum_(j=0)^k S(k,j) W^j partial_W^j               (3.1)
```

gives (0.4).  Let `A_H` be the lower-triangular matrix

```text
A_H[k,j]=S(k,j) 3^j j!,       0<=j<=k<h.              (3.2)
```

Then

```text
H_D^ordinary=A_H H_W^Hasse,
det A_H=3^(H(H-1)/2) product_(j=0)^(H-1)j!.           (3.3)
```

For divided Roy rows, left multiplication by
`diag(1/k!)` gives a rational matrix of determinant

```text
3^(H(H-1)/2).                                         (3.4)
```

Now compose with the noncharacteristic normal substitution
`x(t)=lambda t+...`.  If `M_x` is its Hasse substitution matrix, the
restricted production-to-normal comparison is

```text
H_x=M_x^(-1) diag(1/k!) A_H H_W,                      (3.5)
```

with determinant

```text
(3/lambda)^(H(H-1)/2).                                (3.6)
```

Entry denominators also contain the factorials visible in (3.5), even
though they cancel from the determinant.  Clearing (3.5) integrally and
including the eta/Theta ordinary convention pays at most
`O(H^2 log H)` logarithmic height.

The Wronskian construction deliberately uses

```text
q,Zq,...,Z^h q.                                       (3.7)
```

Already `Zq` is outside `k[W]` unless a separate relation eliminates `Z`
with an arithmetic based inverse.  Therefore the only currently explicit
comparison (3.5) does not act on the same columns as the rank-`H`
Wronskian.

There is an analytic, but not based, factorization of those Wronskian
columns.  Put `T=Z` along the orbit, so `T=Z_0+t`, and write the common
analytic germ as `q(t)`.  Then the columns are

```text
(Z_0+t)^j q(t),       0<=j<H.                         (3.8)
```

Their ordinary orbit-jet determinant is

```text
product_(j=0)^(H-1) j! q(0)^H,                        (3.9)
```

and the divided-row determinant is `q(0)^H`.  Thus this factorization is
exactly the known Wronskian identity.  It cannot define the missing based
arithmetic map: its determinant contains the small, generally
transcendental value `q(0)^H`.  Treating (3.8) as `Phi_H` would use the
quantity to be contradicted as the change-of-basis determinant.

## 4. Necessary and sufficient extra factorization

Let `W_N` be the selected raw rank-`H` column lattice.  A sufficient typed
replacement for (0.1) consists of:

```text
Phi_H:W_N -> R[T]_(<H),                                (4.1)
tau(t) in R[[t]]/(t^H),       tau(0)=3,
tau'(0) a unit after one fixed localization,
```

such that for every same raw column `P in W_N`,

```text
P(gamma(t)) = Phi_H(P)(tau(t)) mod t^H,                (4.2)
Phi_H is based primitive of rank H,                    (4.3)
Phi_H and its inverse on the selected image have
subcritical integral height.                           (4.4)
```

Equation (4.2) makes the production and orbit Hasse matrices a literal
truncated-substitution square.  Equations (4.3)--(4.4) prevent solving the
problem by defining `Phi_H(P)` from the already small complex Taylor
coefficients, which would be analytic, column-dependent and non-arithmetic.
Together these conditions are sufficient for the desired same-column based
intertwiner.

They are also necessary in the following precise sense.  Any comparison
which identifies the production Hasse rows with the orbit rows on `W_N`
defines the degree-`<H` polynomial `Phi_H(P)` by inverse production Taylor
translation.  Evaluation compatibility gives (4.2), while a based
comparison gives (4.3)--(4.4).  Thus the missing object cannot be weakened
to an equality of ranks or determinants.

An analytic factorization always exists columnwise by taking

```text
tau(t)=3+t,
Phi_H(P)(3+t)=P(gamma(t)) mod t^H.                     (4.5)
```

But its coefficients are the Roy analytic jets themselves.  It is not a
map over the integral production lattice and its determinant can contain
the small/transcendental values one is trying to contradict.  Equation
(4.5) is therefore circular as an arithmetic return.

## 5. Eta, Theta and denominator ledger

The complete chain of known and missing determinants is:

```text
eta TSym -> production coefficients:       1;
production translation J_h(3):             1;
ordinary/divided Roy normalization:         product_(k=0)^h k!;
Roy t -> relation x:                        lambda^(H(H-1)/2);
restricted P(W) production -> ordinary Roy: 3^(H(H-1)/2) product k!.
```

Thus, if the extra factorization (4.1)--(4.4) has fixed structural height,
all displayed comparison and inverse costs have

```text
log cost=O(H^2 log H),
power exponent=2rho=6/5<27/20,                         (5.1)
```

with margin `3/20`.  The budget is favorable; existence and arithmetic
basedness are the obstruction.

The Rees layers themselves add no new determinant: once ordinary Roy rows
`D^kP` are known, `Theta_H(P)=sum f_1^kD^kP` is a primitive labelled
placement.  The eta TSym packet likewise has a valid integral lattice.  No
composition is allowed until `Phi_H` identifies those two placements on
the same raw columns.

## 6. Why `(8,3)` does not identify the parameters

The equality of the numerical coefficient `b=3` at the six-term point with
the production evaluation node `T=3` is not an equality of local rings.
Nor does the first coefficient `A=8` specify the contrary-relation Roy
point.  The maps would have to identify:

```text
the production grading coordinate T,
the six-term base coordinate b,
and the analytic orbit parameter t.
```

No current morphism does so.  The single-chart result at `(8,3)` removes
geometric overlap on the six-term base; it does not create `Phi_H` or evade
the kernel witness (2.2).

## 7. Exact consequence

The proposed universal interface is denied.  The minimum viable next
theorem is not another coordinate localization but an
`ArithmeticOrbitFactorization` satisfying (4.1)--(4.4) on the actual
Wronskian column lattice.  Alternatives are:

1. replace the production coefficient packet by an orbit-adapted truncated
   jet packet and rebuild the eta integral comparison;
2. find an arithmetic invariant sublattice on which all selected raw
   functions factor through one production coordinate;
3. enlarge production to a bivariate `(Z,W)` Hasse packet and pay its
   dimension and denominator costs.

None is currently constructed.  In particular, the conditional local
etale chart and the rank-`H` Schur Gram remain valid, but they do not prove
the missing production/Roy intertwiner.

## 8. Reproduction

Run

```text
python computations/check_t4_sixterm_production_etale_normal_intertwiner_nogo.py
```

The checker verifies both kernel witnesses, the Stirling comparison and its
determinants, the normal-coordinate composition, and the synchronized
denominator budget.
