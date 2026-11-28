# T4 unramified nodes: conjugate Roy smallness and weighted-Gram audit

Date: 2026-11-27

## 1. Verdict

The unramified unit nodes canonically construct a positive Gram on the
selected `3I_r` packet after restriction of scalars.  Its determinant has
exact Vandermonde owner `Norm(Delta)^2`; thus the previously stated
`2rho<u` cost is a genuine selected-packet bound rather than an artefact.

The construction cannot be attached to the present CommonRoy object.  Roy
smallness is declared at the fixed coefficient-evaluation node `u=3`.
Smallness there does not imply smallness at a second algebraic node, much
less at every conjugate.  A degree-one polynomial gives an exact minimal
counterexample.  Independently, the actual finite T2 `Gamma^2` provider has
analytic image rank one and an internal source of rank ten; it cannot carry
a growing rank-`r` UUN determinant or provide the missing full T4
complement.

```text
UUN_SELECTED_RESTRICTION_GRAM: PROVED
UUN_FULL_T4_INTEGRAL_COMPLEMENT: PROVED
ALL_CONJUGATE_ROY_SMALLNESS_FROM_NODE_THREE: FALSE
OPTIMISTIC_2RHO_LEDGER: CONDITIONAL_ONLY
SAME_NODE_PRODUCTION_HASSE_MATRIX: PROVED_UNIMODULAR
PRODUCTION_HASSE_ROY_SMALLNESS: OPEN
TRANSLATED_GAMMA2_DIRECT_SUM: ABSTRACTLY_POSITIVE
T2_GAMMA2_GROWING_COMPLEMENT: NOT_SUPPLIED
SAME_OBJECT_WEIGHTED_COMMONROY: OPEN
GATE_I: OPEN
SCHANUEL_PROVED: FALSE
```

The excluded Masullo manuscript is not read, cited, mined, or used.

## 2. Exact selected-packet Gram

Let `K/Q` be the degree-`f` field and `tau_0,...,tau_(r-1)` the global
integral nodes from the UUN construction.  Write

```text
V=(tau_i^s)_(0<=i,s<r),
Delta=det_K V in O_K,
3 does not divide Norm_(K/Q)(Delta).                 (2.1)
```

Choose an integral basis of `O_K` (or the already controlled order
`Z[alpha]`) and let `Res(V)` be the `fr x fr` integer matrix obtained by
replacing each entry by its multiplication matrix.  Then

```text
det_Z Res(V)=Norm_(K/Q)(Delta),
G_UUN=Res(V)^T Res(V)>0,
det G_UUN=Norm_(K/Q)(Delta)^2.                       (2.2)
```

For the literal packet `3I_r`, the evaluated restriction is `3Res(V)`, so

```text
det_Z(3Res(V))=3^(fr) Norm(Delta),
det((3Res(V))^T(3Res(V)))
 =3^(2fr) Norm(Delta)^2.                             (2.3)
```

Changing from `Z[alpha]` to `O_K` adds exactly the already recorded index or
discriminant basis factor.  Equations (2.2)--(2.3) therefore give a typed,
positive, same-lattice Gram on the **selected UUN packet**.  With
`r=N^(rho+o(1))` and `f=N^o(1)`, its non-scalar logarithmic determinant cost
is

```text
2 log |Norm Delta|=N^(2rho+o(1)).                   (2.4)
```

This proves the algebra behind the optimistic condition `2rho<u`.  It does
not identify `G_UUN` with the prescribed T2 weighted falling/Birkhoff metric
or with the rank-one CommonRoy quotient.

### 2.1 Integral extension to the full literal T4 source

The selected source vectors use disjoint six-role blocks and have common
coefficient vector

```text
x=(1,2,-3,0,-2,2).
```

Since the first coefficient is one, the matrix with first column `x` and
remaining columns the last five standard vectors is unimodular.  Applying
this shear independently in every production block proves that

```text
Z_r=<z_0,...,z_(r-1)>
```

is a primitive direct summand of the actual source lattice.  After base
change to `O_K` and restriction of scalars, extend (2.2) by the identity on
the displayed integral complement and conjugate back by that unimodular
basis change.  This gives an explicit integral positive form

```text
G_T4,UUN on Res_(O_K/Z)(F_T4 tensor O_K),
det G_T4,UUN=Norm(Delta)^2                         (2.5)
```

up to the fixed untouched source coordinates and the already declared order
index.  Thus positivity and an integral complement are not the obstruction.
The obstruction is **metric identity**: no T2 assembly theorem says its
weighted seven-layer Gram pulls back to (2.5).  Since the same integral
endpoint admits infinitely many positive Grams, constructing one convenient
form cannot establish the prescribed CommonRoy covolume inequality.

## 3. Minimal failure of multinode Roy smallness

The actual declared row is coefficient evaluation

```text
lambda_u(E_s)=u^s.
```

The Roy/CommonRoy record controls the row `lambda_3` on the selected
auxiliary-polynomial columns.  There is no analytic theorem in that record
controlling `lambda_tau` for a new algebraic `tau`.

Take

```text
K=Q(i),       P(X)=X^2+1,
```

where `P` is irreducible modulo 3.  Thus 3 is inert and unramified, with
residue field `F_9`.  The four nodes

```text
0, 1, -1, i
```

have distinct residues and hence pairwise unit differences.  Their
Vandermonde is a 3-adic unit.  Nevertheless the integral polynomial

```text
F(U)=U-3                                             (3.1)
```

satisfies

```text
lambda_3(F)=F(3)=0,
|F(i)|=|F(-i)|=sqrt(10).                             (3.2)
```

Thus even exact vanishing at the CommonRoy node implies no decay at the UUN
node or its conjugate.  Multiplying (3.1) by any quantity already known to
be Roy-small gives the same logical separation: one needs a theorem about
the new rows, not a height estimate for their coefficients.

This counterexample does not say that a new auxiliary polynomial cannot be
constructed with simultaneous conditions.  It proves that such conditions
are additional hypotheses and cannot be deduced from the current Roy box.

## 4. What a simultaneous theorem would cost

Suppose, as a genuinely new input, that `r` independent rows and `r`
independent columns were all bounded by

```text
exp(-N^u+N^(t0+o(1))).
```

Hadamard would then give an exterior bound

```text
|det| <= exp(-r N^u+N^(t0+rho+o(1))
                         +N^(2rho+o(1))).            (4.1)
```

The main negative term is now `rN^u`, not `N^u`.  Dividing the ledger by
`r` would require essentially

```text
t0<u,  rho<u,                                         (4.2)
```

up to the precise number-field and metric normalization.  By contrast, if
only the original single Roy-small direction is available, there is no
nonzero `r`-fold exterior smallness at all.  Charging `rq` against one
`N^u` and writing `t0+rho<u` does not repair the missing rank.

Therefore the alternatives previously labelled optimistic and conservative
were not two estimates for one proved object.  They correspond to different
unproved analytic inputs:

```text
one scalar small row:       exterior rank is zero for r>=2;
r independent small rows:  gain is rN^u and all r row costs repeat;
selected Gram alone:       cost 2rho, but no Roy-small exterior anchor.
```

The inequality `2rho<u` is sufficient only for paying (2.4) inside a
single-`N^u` budget.  It is not a proof that the Gram is a CommonRoy
consumer.

## 5. T2/Gamma-square rank obstruction

For each of the actual finite packets `B=5,6`, the proved post-frame map is

```text
L_B:Gamma^2(Mat_2 Z) -> Lambda^2 Z^10,
rank Gamma^2(Mat_2 Z)=10,
rank im L_B=1,
rank ker L_B=9.                                      (5.1)
```

The transverse observation `C_perp` makes
`L_B^T L_B+C_perp^T C_perp` positive on this ten-dimensional **frame-change
source**.  It does not create new analytic Pluecker directions: `L_B` still
has rank one.  Hence:

1. for `r=2`, the second exterior power of the analytic image already
   vanishes;
2. for `r>10`, no map into this fixed `Gamma^2` source can even be injective;
3. the nine complementary coordinates are gauge/frame directions, not
   images of the T4 production grades;
4. taking `r` direct sums would be a new family of `r` actual two-planes,
   not the single actual T2 object, and would require its own assembly and
   cost theorem.

Thus the current T2 provider cannot identify its Gram with (2.2).  The
missing complement has rank growing with the T4 source and must traverse all
seven layers and the rank-28 central defect; it is not the fixed rank-nine
kernel splitting.

## 6. Exact status of the optimistic ledger

For the current parameter `rho=s1=33/50`, the numerical inequality

```text
2rho=33/25 < 27/20=u
```

is true.  The object needed to use it is absent for two independently
certified reasons:

```text
analytic: lambda_3-small does not imply lambda_tau-small;
metric:   finite rank-one Gamma^2 image is not the growing UUN/T4 packet.
```

Accordingly `2rho<u` remains a valid conditional height allowance for the
Gram (2.2), but it is not the actual CommonRoy ledger.  No conclusion about
Schanuel follows from it.

The minimal sufficient replacement is a theorem constructing, from the same
Waldschmidt polynomial and the same arbitrary relation prime:

```text
1. r independent algebraic coefficient-evaluation rows;
2. simultaneous smallness after every embedding of K;
3. an integral filtered map from the growing T4 packet to a growing
   T2/Gamma^2 assembly, not one fixed post-frame line;
4. a positive complement on the entire actual source;
5. an exterior evaluation identity whose r small factors and all repeated
   row costs have one owner;
6. a norm/resultant return to the declared rational endpoint.
```

## 7. Same-node Hasse alternative

There is a strictly better algebraic alternative to changing coefficient
fields.  Define the production-variable divided Hasse rows at the existing
node three by

```text
C_r[k,s]=binom(s,k) 3^(s-k),       0<=k,s<r.         (7.1)
```

This is the coefficient matrix of
`partial_U^[k](sum_s a_s U^s)|_(U=3)`.  It is upper triangular with diagonal
one, and the binomial translation identity gives the exact inverse

```text
C_r^(-1)[k,s]=binom(s,k)(-3)^(s-k).                  (7.2)
```

Consequently

```text
C_r in GL_r(Z),
det(3C_r)=3^r,
C_r^(-1)(3C_r)=3I_r,                                 (7.3)
log ||C_r|| + log ||C_r^(-1)||=O(r).
```

For example every entry is at most `4^(r-1)` in absolute value.  The Gram
`C_r^T C_r` is positive integral with determinant one.  Thus this route
avoids the number field, discriminant, conjugates and Vandermonde resultant
completely.

The analytic type is still missing.  Roy controls powers of
`D=partial_X0+X1 partial_X1` at the exponential-orbit points.  Existing T4
Hasse indices are relation jets.  The index `s` in (7.1) is instead the Rees
production degree.  No theorem identifies `partial_U^[k]` with Roy's `D^k`
or with the existing relation-Hasse totalization.  The elementary family

```text
F(U)=(U-3)^(r-1)                                     (7.4)
```

has all production-Hasse jets of order `<r-1` equal to zero at three and top
divided jet equal to one.  Hence control of the scalar row, or of any proper
prefix of these rows, does not supply the full packet.

### 7.1 Translated per-grade Gamma-square fibres

If one *postulates* an actual post-frame two-plane independently for every
production grade, then one may take

```text
direct_sum_(s<r) Gamma^2(Mat_2 Z)_s,
L^(r)=direct_sum_(s<r) L_(B,s),
C_perp^(r)=direct_sum_(s<r) C_(perp,s).              (7.5)
```

The analytic image of (7.5) has rank `r`, its kernel has rank `9r`, and the
direct-sum Gram is positive.  Mixing its `r` output lines by `C_r` preserves
integrality and determinant.  Therefore a growing positive Gram is
**abstractly constructible** once the per-grade actual frames are granted.

Those frames are not present in the corpus.  The proved `B=5,6` object is
one post-defect two-plane and `Gamma^2(Mat_2 Z)` parameterizes changes of
basis of that plane; production translation does not manufacture `r`
different actual two-planes.  Missing before any estimate are based maps

```text
T4 grade packet
  -> direct sum of actual post-frame Gamma^2 fibres
  -> seven-layer T2 assembly,                            (7.6)
```

compatible with the rank-28 defect, relation descent, constant line and the
production-Hasse evaluation rows.  Thus the first typed gap remains the
raw/actual-T4-to-`Gamma^2` assembly map.  Direct-summing a finite Gram does
not prove that map.

## 8. Reproduction

Run:

```powershell
python computations/check_t4_uun_roy_conjugate_weighted_gram.py
```

The checker uses the inert field `Q(i)`, verifies unit-separated nodes and
the exact restriction-of-scalars Gram determinant, checks the counterexample
at both conjugate embeddings, verifies the same-node Hasse matrix and its
integral inverse, and checks the rank-one/rank-nine structure and abstract
direct sums of the finite `Gamma^2` provider.
