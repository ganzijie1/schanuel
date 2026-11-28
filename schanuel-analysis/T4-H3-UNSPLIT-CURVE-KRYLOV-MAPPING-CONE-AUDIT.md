# Unsplit curve-Krylov mapping cone: primitive-content audit

Date: 2026-11-28

## 0. Verdict

For the test curve

\[
G(U,V)=V^2-U-1,
\]

the full one-flow family

\[
q_{m,k}(U,V)=D^kP(mU+V,3\,2^m),
\qquad D=\partial_Z+W\partial_W,
\]

does exhibit a genuine `G`-dependent finite-content effect before any
fixed-node gcd is split off.  In exact small examples the adjacent Smith
index can change from `28838` in the ambient coefficient lattice to `2` after
passing to the curve quotient.  The minimal unsplit mapping cone retains the
same index `2` exactly.

This does **not** yet give the missing integer-height inequality.  There are
two separate obstructions.

1. The intrinsic quotient coefficient norm and the inherited mapping-cone
   norm are not isometric.  The raw cone retains the finite Smith gain but
   usually loses nearly all of the quotient's archimedean Pluecker gain.
2. In the tested height families the logarithmic height slopes of ambient,
   quotient and cone are the same.  Thus the observed improvement is a
   finite constant/content effect, not a reduction of the height exponent.

```text
UNSPLIT_FULL_Q_MK_GRID_USED:                         YES
FIXED_NODE_GCD_SPLIT_USED:                           NO
MINIMAL_MONIC_G_MAPPING_CONE_DEFINED:                YES
QUOTIENT_AND_CONE_SMITH_INDEX_AGREE_IN_SCAN:         YES
G_DEPENDENT_FINITE_CONTENT_CHANGE_EXISTS:            YES
INTRINSIC_QUOTIENT_PLUECKER_GAIN_EXISTS_IN_SCAN:     YES
RAW_CONE_INHERITS_THAT_ARCHIMEDEAN_GAIN:             GENERALLY_NO
HEIGHT_EXPONENT_DROP_IN_SCAN:                        NO
PURE_FORMAL_INTEGER_HEIGHT_INEQUALITY:               NOT_OBTAINED
ROY_SMALLNESS_CONDITIONED_GAIN:                      OPEN
SCHANUEL_PROVED:                                     FALSE
```

The positive finite-content observation is therefore worth retaining, but
it must not be confused with the asymptotic saving required by the Schanuel
argument.

### Correction notice

An earlier version of the checker incorrectly specialized `P` first and
then iterated `U partial_U + partial_V`.  That operator is not the image of
`partial_Z + W partial_W` under the fixed specialization
`(Z,W)=(mU+V,3*2^m)`: after specialization, the `W` variable has been frozen,
so its derivative cannot be reconstructed from `U partial_U`, while
`U partial_U` also introduces the unwanted term `mU partial_Z`.

There is a different flow interpretation in which differentiation in a
moving parameter can induce an operator on specialized variables, but no
such flow occurs in the definition of `q_(m,k)` used here.  Therefore all
numerical values from that earlier scan, including `262 -> 2`, were invalid
and are superseded below.  The corrected checker starts with
`current=P(Z,W)`, records `current(mU+V,3*2^m)`, and only then replaces
`current` by `(partial_Z+W partial_W)current` for the next jet.

## 1. The three exact coefficient lattices

Fix the multiplier set

\[
\mathcal H_E=\{U^eV^v:0\le e\le E,\ v=0,1\}.
\]

The scan compares the following column families.

### 1.1 Ambient family

\[
\mathcal C_{\rm amb}
=\{h q_{m,k}:h\in\mathcal H_E,\ 0\le m\le M,\ 0\le k<K\}
\subset\mathbf Z[U,V].
\]

### 1.2 Intrinsic quotient family

Reduce every ambient column to the unique normal form

\[
a(U)+Vb(U)
\]

modulo `G`.  These normal-form coefficient vectors define
`C_quot` in `Z[U,V]/(G)`.

### 1.3 Minimal unsplit mapping cone

For every high-`V` monomial `U^aV^b`, `b>=2`, which actually occurs in an
ambient column, adjoin exactly one relation column

\[
U^aV^{b-2}G
=U^aV^b-U^{a+1}V^{b-2}-U^aV^{b-2}.               \tag{1.1}
\]

Its leading coefficient is one and distinct high-`V` monomials give
distinct pivots.  Since reducing by (1.1) never creates another monomial of
`V`-degree at least two, this is the smallest literal monic relation block
which performs normal-form reduction on the actual support.  No residual
gcd or fixed-node factor is introduced.

## 2. Primitive adjacent Pluecker quotient

Let `A` be the coefficient matrix including the constant row and let `B` be
the matrix of independent nonconstant rows.  Write `Delta(X)` for the gcd of
the maximal minors of `X`.  The exact primitive quantity used in the scan is

\[
\operatorname{covol}(Q)^2
=\frac{\det(BB^t)/\Delta(B)^2}
       {\det(AA^t)/\Delta(A)^2}.                  \tag{2.1}
\]

The adjacent integral index is

\[
a_E=\frac{\Delta(A)}{\Delta(B)}.                  \tag{2.2}
\]

Both determinants and Smith divisors are computed exactly.  Decimal values
below are only logarithms of exact positive rational numbers.

Because the relation block (1.1) is monic triangular, integral elimination
identifies the cone's finite quotient module with the normal-form quotient.
This explains the exact Smith-index agreement found in every nondegenerate
sample.  It does not identify their Euclidean metrics: triangular integral
elimination is not orthogonal elimination.

## 3. Exact scan

For

\[
P=\sum_{0\le i\le A,\ 0\le j\le B}(1+i+2j)Z^iW^j,
\]

the following table records the adjacent indices and logarithms of (2.1).
`q-gain` is `log(covol_amb/covol_quot)`; positive values mean that intrinsic
normal-form reduction gives a smaller primitive quotient.

| `(A,B,M,K,E)` | index ambient/quotient/cone | log covol ambient/quotient/cone | q-gain |
|---|---:|---:|---:|
| `(1,1,1,2,0)` | `1/1/1` | `-3.34267/-3.36230/-3.34274` | `0.01963` |
| `(1,1,1,3,0)` | `1/1/1` | `-3.94807/-4.00686/-3.94824` | `0.05880` |
| `(1,1,2,3,0)` | `1/1/1` | `-4.53951/-4.54059/-4.53951` | `0.00109` |
| `(2,1,1,2,0)` | `28838/2/2` | `8.57323/-2.71803/-1.02855` | `11.29125` |
| `(2,1,1,3,0)` | `2/2/2` | `-3.17434/-3.23252/-3.17448` | `0.05818` |
| `(2,1,2,3,0)` | `2/2/2` | `-3.75537/-3.81193/-3.75543` | `0.05656` |
| `(2,2,1,3,0)` | `2/2/2` | `-4.40922/-4.71042/-4.40925` | `0.30120` |
| `(3,1,1,3,0)` | `8/2/2` | `-0.51982/-3.77133/-1.90970` | `3.25151` |

Two facts must be read separately.

* The changes `28838 -> 2` and `8 -> 2` prove that `G` can produce a real
  finite-content change on the unsplit full grid.
* Except in the sparse anomalous rows, the cone logarithm is extremely close
  to the ambient logarithm, not the quotient logarithm.  Hence the raw cone
  does not automatically turn finite content into an archimedean saving.

A deterministic random-coefficient check (24 samples in each of bidegrees
`(1,1)`, `(2,1)`, `(2,2)`) found positive intrinsic quotient gain in all 72
nondegenerate samples.  This is evidence for a contraction phenomenon in
this particular normal form, not a theorem of uniform gain.

## 4. Height-degree test

Replace the coefficient of `Z^A W^B` by `H` and evaluate exactly at
`H=10^2,10^4,10^6`.  The terminal secant slopes with respect to `log H` are:

| `(A,B,M,K,E)` | ambient | quotient | cone |
|---|---:|---:|---:|
| `(1,1,1,3,0)` | `-0.999986` | `-0.999986` | `-0.999986` |
| `(2,1,1,3,0)` | `-0.999962` | `-0.999993` | `-0.999962` |
| `(2,2,1,3,0)` | `-0.999954` | `-0.999986` | `-0.999954` |

Within the exact finite families, all three models therefore have the same
asymptotic degree in the varied height parameter.  The curve changes leading
constants and primitive contents, but no degree saving is visible.

This is the decisive distinction between a useful local effect and the
missing global inequality.  A bounded or subexponential content improvement
cannot repair a wrong Roy exponent.

## 5. What remains open

The audit rules out only a purely formal shortcut:

> Form the full unsplit grid, append a monic `G`-relation block, and expect
> Smith saturation alone to lower the coefficient-height exponent.

That mechanism is not present in the scan.  A viable next theorem would have
to couple the **numerical smallness** of the actual Roy auxiliary polynomial
to a preferred quotient metric, for example by proving that its coefficient
direction lies in an unusually well-conditioned sector of the contraction.
Such a theorem would need a quantitative bound of the schematic form

\[
\log\tau_G(P;M,K,E)
\le -\eta\,\Xi(A,B,M,K)\log H(P)+o(\Xi\log H(P)),  \tag{5.1}
\]

where `tau_G` is the metric torsion lost when the intrinsic quotient is
realized by the raw mapping cone and `eta>0` survives in the target scaling.
Nothing in the formal monic reduction proves (5.1).

Accordingly the unsplit curve-Krylov route stays open only in its
Roy-smallness-conditioned form.  The finite-content signal tells us where a
new inequality could live; it is not itself that inequality.

## 6. Reproducibility

Run

```text
python computations/check_t4_h3_unsplit_curve_krylov_mapping_cone.py
```

The checker reconstructs `q_(m,k)`, the normal-form quotient, and the minimal
mapping cone; computes exact Smith divisors and Gram determinants; verifies
quotient/cone index agreement in representative cases; verifies that their
Euclidean primitive quotients differ; and prints the scan and height slopes.
