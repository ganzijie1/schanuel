# T4-R2 DROC scalar-route minimal-dependency audit

Date: 2026-11-27

## 1. Verdict

Once an actual same-object DROC exists, the final contradiction is rank one.
It does not consume the seven-layer exterior Gram and does not consume the
full filtered Bockstein/Smith carry theorem.

The exact scalar diagram is

\[
 M_Nz_N=a_NE_N,\qquad
 \epsilon_N(E_N)=1,\qquad
 \operatorname{ev}_{Roy,N}=\epsilon_NM_N.           \tag{1.1}
\]

Therefore

\[
 \operatorname{ev}_{Roy,N}(z_N)=a_N.                \tag{1.2}
\]

If the normalized scalar is rational, write the nonzero right side in lowest
terms as `a_N/D_N`.  If the actual Roy expansion uses halo rows `r_j` with

\[
 |r_j|\le e^{-V_N}
\]

and coefficients of total absolute value `C_N`, then

\[
 {1\over D_N}
 \le \left|{a_N\over D_N}\right|
 =|\operatorname{ev}_{Roy,N}(z_N)|
 \le C_Ne^{-V_N}.                                   \tag{1.3}
\]

Thus the contradiction requires only

\[
 \log D_N+\log C_N=o(V_N).                           \tag{1.4}
\]

For the active integral endpoint,

```text
a_N=3,
D_N=1,
C_N=10,
V_N=N^(u+o(1)).
```

Hence `3<=10 exp(-V_N)` is impossible for all large `N`.

```text
GLOBAL_WEIGHTED_GRAM_GG_LOGICALLY_REQUIRED            FALSE
SEVEN_LAYER_EXTERIOR_ASSEMBLY_REQUIRED                FALSE
FULL_FILTERED_CARRY_FC_LOGICALLY_REQUIRED             FALSE
RANK_ONE_SCALAR_DENOMINATOR_CONTROL_REQUIRED_IF_D_GT_1 TRUE
CURRENT_ACTUAL_SCALAR_DENOMINATOR                     1
ROY_EXPANSION_COEFFICIENT_BOUND_REQUIRED              TRUE
SAME_OBJECT_COMMUTING_IDENTITY_REQUIRED               TRUE
ACTUAL_UNIFORM_LABELLED_DROC_REQUIRED                 TRUE
PRODUCT_FORMULA_DIMENSION                             ONE
SCHANUEL_PROVED                                       FALSE
```

The simplified closure formula for the direct branch is

```text
UAR_DROC
and exact scalar owner
and literal same-object Roy commutation
and polydisc halo on the rows actually used
and log(D_N C_N)=o(V_N).
```

Neither `GG` nor full `FC` occurs in this formula.

## 2. Step-by-step contradiction

### Step 1: actual integral owner

The actual finite SKI supplies a primitive constant `E_N` and a source
certificate `z_N` with

\[
 M_Nz_N=3E_N.                                        \tag{2.1}
\]

Pointwise in the existing production windows, the certificate coefficients
are

```text
(1,2,-3,0,-2,2)
```

on the first six declared labels, with `l1` norm `10`.  The owner is the
literal integer `3`, not a determinant or quotient energy.

### Step 2: DROC descent

The row-adapted elementary return compiler gives

\[
 D'_N=
 \begin{pmatrix}J_N&d_NE_N+J_Na_N'\\-b_N&0\end{pmatrix},
 \qquad \epsilon_N=(h_N,d_N),                        \tag{2.2}
\]

with `b_N=(h_NJ_N)/d_N` and `b_Na_N'=-1`.  It satisfies

\[
 \epsilon_ND'_N=0,\qquad\epsilon_N(E_N,0)=1.         \tag{2.3}
\]

The second identity is exact and does not use a metric.  The unit extra
Smith factor proves owner preservation, but no estimate for the other Smith
factors is used after (2.3).

### Step 3: same-object analytic row

The indispensable assertion is not a norm comparison.  It is the literal
commuting identity

\[
 \operatorname{ev}_{Roy,N}=\epsilon_NM_N             \tag{2.4}
\]

on the actual source containing `z_N`.  For the minimal compiler, the old
ambient target is included as `i(y)=(y,0)` and

\[
 \epsilon_Ni=h_N.                                    \tag{2.5}
\]

The added `tau` coordinate is zero on raw analytic inputs.  Consequently its
coefficient `d_N` incurs no analytic halo cost.  The stabilizing source
`sigma` is not declared Roy-small and is not used in `z_N`.

An abstract cocycle without (2.4) gives no contradiction.  This exact
same-object identity is the principal remaining gate.

### Step 4: polydisc upper bound

The polydisc theorem bounds every literal ambient jet row supporting `h_N`.
For the active row

```text
h=(1,2,-3,0,-2,2),       ||h||_1=10.
```

Therefore

\[
 |\operatorname{ev}_{Roy,N}(z_N)|
 \le 10\exp(-V_N).                                   \tag{2.6}
\]

Any source or target transport used to express (2.4) is allowed only if its
effective coefficient contribution is included in `C_N`.  The short Bezout
and prefix audits give `log C_N=o(V_N)` for the proposed rank-one compiler.
No singular-value or determinant-line estimate appears.

### Step 5: scalar lower bound

Equations (2.1), (2.3), and (2.4) give

\[
 \operatorname{ev}_{Roy,N}(z_N)
 =\epsilon_NM_Nz_N=3.                                \tag{2.7}
\]

Combining (2.6)--(2.7) yields

\[
 3\le10e^{-V_N},
\]

which is false once `V_N>log(10/3)`.

This is already the rational rank-one product formula: a nonzero integer has
Archimedean absolute value at least one.  Invoking a higher-rank adelic
determinant theorem adds no information.

## 3. Complete cost ledger

| Cost | Source | Needed on DROC route? |
|---|---|---|
| Principal analytic gain `V_N` | polydisc Roy halo | yes |
| Effective row/source coefficient `log C_N` | `h`, certificate `z`, and any actual based transport used in (2.4) | yes, must be `o(V_N)` |
| Scalar denominator `log D_N` | localization or rational normalization of the one owner scalar | only if `D_N>1`; must be `o(V_N)` |
| Integer numerator `a_N` | actual SKI owner | only nonvanishing is needed; large size does not hurt |
| Non-split Bezout/return coefficients | construction of the actual labelled cocycle | only insofar as they enter `C_N` or `D_N`; otherwise no final analytic charge |
| Other filtered Smith factors | unrelated finite endpoint directions | no |
| Bockstein carry outside the scalar owner line | filtered determinant assembly | no |
| Weighted Gram condition number | T2/T4 quotient energy | no |
| SKI Gram cross loss | quotient minimum energy | no |
| Six-dimensional B3 determinant inverse | exterior route | no |
| Seven-layer exterior transition | exterior route | no |

The phrase “same finite owner” is still important, but on this route it
means the exact scalar equality (2.7), not equality of two six-dimensional
determinant lines.

## 4. Why full GG is unnecessary

`GG` controls a positive weighted form, its pullback condition number, and
the SKI quotient energy.  None occurs in (2.1)--(2.7).  The scalar row is
evaluated directly; there is no minimization over a kernel, no exterior norm,
and no inverse sampling operator.

An exact independence model makes this formal.  Direct-sum the scalar owner
line with an auxiliary two-dimensional space carrying Gram

\[
 G_N=\operatorname{diag}(1,2^{2N^2}).                \tag{4.1}
\]

Its condition number has logarithm `2N^2 log 2`, which may be arbitrarily
supercritical.  The scalar identities and contradiction on the first summand
are unchanged.  Hence `GG` is not logically necessary.

This does not make the global Gram theorem false or useless.  It remains
needed for the exterior/energy route.  It is simply not consumed by DROC.

## 5. Why full FC is unnecessary

Likewise, direct-sum the scalar owner complex with an unrelated boundary

\[
 [2^{N^2}]:\mathbf Z\longrightarrow\mathbf Z.       \tag{5.1}

\]

The added cokernel has Smith factor `2^{N^2}`, so a theorem requiring every
filtered carry to be `o(V_N)` can fail badly.  The scalar owner remains the
integer `3`, its denominator remains one, and (2.7) is unchanged.  Thus full
`FC` is not logically necessary.

What is necessary is much smaller:

```text
ScalarOwnerDenominator:
  write the exact nonzero scalar epsilon M z=a_N/D_N in lowest terms;
  prove log D_N=o(V_N).
```

For the current integral actual SKI plus integral non-split compiler,
`D_N=1`, so even this cost is zero.  If arbitrary-relation clearing is used,
only the portion of its denominator that survives in this scalar equality
must be charged.  There is no reason to bound every Smith factor of the full
endpoint for this purpose.

## 6. Sharp necessity countermodels

### 6.1 A scalar denominator bound is necessary when integrality is lost

Let `D_N=2^N`, let the only halo value be `r_N=2^{-N}`, and declare the
normalized owner scalar to be `1/D_N`.  Then

\[
 |r_N|=1/D_N
\]

is perfectly compatible with the halo upper bound.  Here
`log D_N` is exactly the analytic exponent.  No contradiction follows.  This
shows that (1.4) cannot omit `log D_N` in a rationally normalized model.

### 6.2 A coefficient bound is necessary

Let `E=e_1`, `h_N=(1,2^N)`, and let the raw analytic vector be
`y_N=(0,2^{-N})`.  Every nonzero analytic coordinate is halo-small, but

\[
 h_N(y_N)=1.
\]

Thus coordinatewise smallness is useless when `log||h_N||` reaches the halo
exponent.  This is the exact consumption point for the non-split Bezout and
actual transport height bounds.

### 6.3 Same-object commutation is necessary

Take `Mz=E` and `epsilon(E)=1`, but define an unrelated analytic functional
with `ev_Roy(z)=0`.  The algebraic owner and the analytic smallness coexist
without contradiction because `ev_Roy!=epsilon M`.  Neither a good Gram nor
small Smith factors repair this missing equality.

## 7. Simplified conditional theorem

**Scalar DROC Closure Theorem.**  For every admissible relation model and all
large `N`, suppose:

1. an actual labelled source/target family contains `z_N,E_N,M_N` with
   `M_Nz_N=(a_N/D_N)E_N`, `a_N` a nonzero integer and `D_N>=1`;
2. an actual normalized DROC satisfies `epsilon_N(E_N)=1` and the literal
   same-object identity `ev_Roy,N=epsilon_NM_N` on `z_N`;
3. `ev_Roy,N(z_N)` is a combination of the already proved polydisc halo rows
   with total coefficient norm `C_N`;
4. `log D_N+log C_N=o(V_N)`.

Then (1.3) is impossible for all sufficiently large `N`.  This gives the Roy
contradiction for that relation model.  Uniform actual-labelled construction
over the relation models required by Roy's equivalence yields Schanuel's
conjecture.

The theorem has no weighted-Gram hypothesis and no full filtered-carry
hypothesis.  In the current integral target, its remaining substantive input
is exactly the actual-labelled same-object DROC compiler.

## 8. Scope

This audit simplifies the dependency graph; it does not assert that the
current grammar already supplies DROC.  The preceding grammar audit proves
that it does not.  The minimal new `tau/sigma` rule or an equivalent actual
endpoint construction remains required, together with uniformity over
relation presentations.

Run:

```powershell
python computations/check_t4_r2_droc_scalar_minimal_dependency.py
```
