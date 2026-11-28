# T4 production-Hasse same-object analytic attachment audit

Date: 2026-11-27

## 1. Verdict

The integral confluent rows from
`T4-PRODUCTION-HASSE-PREFIX-EXCHANGE-AUDIT.md`,

```text
h_k=lambda_3 partial_U^[k],
h_k(E_s)=binom(s,k)3^(s-k),                              (1.1)
```

are not the currently declared Waldschmidt--Roy small rows.  The symbol `U`
in (1.1) is the multiplier/normalized-Rees coefficient direction of the
coefficient--Toeplitz production object.  The Waldschmidt disc variable is
the complex parameter `z` in

```text
f_N(z)=P_N(z,exp z),                                    (1.2)
```

and the raw Roy rows are the orbit jets

```text
epsilon_(m,a)(P_N)
 =D^a P_N(sum_i m_i y_i, product_i alpha_i^m_i).       (1.3)
```

The repeated letter used for an ambient polynomial coordinate in some T4
files does not identify either of these with the production coefficient
variable.  In particular, Cauchy's inequality for (1.2) cannot be assigned
to (1.1) without an explicit based map proving that both functionals act on
the same holomorphic function.

There is also an exact relation-side obstruction.  For

```text
I=(V-U^2),                 z_0=(3,9),                  (1.4)
```

ordinary evaluation at `z_0` descends through `I`, but

```text
partial_U(V-U^2)|_(3,9)=-6.                            (1.5)
```

Thus the positive production-Hasse row does not kill the first prolonged
relation boundary.  The missing term is precisely a non-tangent conormal
component.  Tensoring with the existing split four-face complex does not
remove this defect, because that complex retracts to its constant face.

Consequently the selected-prefix determinant `3^r` currently has an
integral algebraic consumer but no same-object Roy-small analytic consumer.

```text
PRODUCTION_U_EQUALS_WALDSCHMIDT_DISC_VARIABLE: FALSE
LAMBDA3_PRODUCTION_HASSE_IS_DECLARED_ROY_ROW: FALSE
POSITIVE_HASSE_ROW_DESCENDS_ARBITRARY_RELATION: FALSE
SPLIT_FOUR_FACE_AUTOMATIC_REPAIR: FALSE
SAME_OBJECT_ANALYTIC_ATTACHMENT: OPEN
CAUCHY_CONDITIONAL_IS_NOT_A_PROOF
SCHANUEL_PROVED: FALSE
```

## 2. Three different directions

The current construction contains three operators which must retain
different type keys.

| operator | object | meaning |
|---|---|---|
| `d/dz` on `f_N(z)` | holomorphic disc | tangent to `z -> (z,exp z)`; controlled by Waldschmidt and Cauchy |
| `D=partial_X+Y partial_Y` | auxiliary polynomial | produces the orbit jets in (1.3) |
| `partial_U^[k]` in (1.1) | production coefficient lattice | lowers the multiplier/production degree `s` |

The first two are connected by the exact chain rule for (1.2).  No current
theorem connects either one to the third on the residual T4 endpoint.  The
relation-free formula

```text
p_(m,a)(U)=A_U^m J^a v
```

does not change this conclusion: there `U` is the normalized coefficient
parameter in the finite Toeplitz model.  Evaluating it at the integer `3`
keeps the coefficient lattice integral; it is not substitution of
`z=3` in `(z,exp z)`.  In particular the algebraic base `2` in the factors
`2^(mj)` remains fixed rather than becoming `exp(3)`.

This distinction is already visible on multiplier monomials.  Raw
evaluation of `U^s` at the selected point contributes `y^s`, while (1.1) at
order zero contributes `3^s`.  Equality for `s=0,1` forces `y=3`, which is
not part of Roy's quantifiers.  A bounded comparison between these two
families might still be constructed, but it would be a new comparison
theorem, not literal equality and not a consequence of Cauchy's inequality.

## 3. Exact row-support separation

In the actual coefficient--Toeplitz target, rows are labelled `(t,j,r)`.
For `k>0`, the production-Hasse covector is

```text
h_k[(t,j,r)]
 =binom(t,k)3^(t-k)  if (j,r)=(0,0),
 =0                  otherwise.                       (3.1)
```

The declared positive ordinary-jet evaluation row is

```text
epsilon_(3,0,k)[(t,j,r)]
 =3^t  if (j,r)=(0,k),
 =0    otherwise.                                     (3.2)
```

Their supports are disjoint.  They are not two coordinate expressions of
one row.  Contracting (3.1) with the literal production matrix gives

```text
h_k Phi_(s,m,a)
 =binom(s,k)3^(s-k)  if a=0,
 =0                  if a>0.                          (3.3)
```

Equation (3.3) proves the intended coefficient-lowering identity, but it
also shows why this is not the full orbit-jet family (1.3): it discards all
positive Euler orders on the `j=0,r=0` slice.  The checker verifies
(3.1)--(3.3) on all labels through production degree six and ordinary order
four; the displayed formula proves it for every cutoff.

The earlier statement that a hypothetical small-disc estimate for the exact
coefficient polynomial `F(U)` would control `F^[k](3)` remains a correct
conditional statement.  Its premise has not been established for the
Waldschmidt function (1.2), so it supplies no analytic estimate here.

## 4. Non-tangent relation obstruction

Let `f=V-U^2`.  The first Hasse prolongation of multiplication by `f`, after
evaluation at `(3,9)`, contains the block

```text
J_1(f)|_(3,9)=[ 0   0 ]
                [-6  0 ].                              (4.1)
```

The zero-order row `(1,0)` kills (4.1), as ordinary quotient evaluation
must.  The positive row `(0,1)` does not:

```text
(0,1)J_1(f)|_(3,9)=(-6,0).                            (4.2)
```

This is not a denominator or height issue.  It says that ambient
`partial_U` does not induce a derivative on `Q[U,V]/(f)`.  A positive jet on
the quotient requires either a tangent derivation or a covector on the full
Hasse--conormal totalization whose extra components cancel (4.2).

The actual Roy direction in the finite prototype is also non-tangent:

```text
(partial_U+V partial_V)(V-U^2)|_(3,9)=3.             (4.3)
```

The generic-LCI Hasse construction correctly retains (4.3) as a returned
conormal face.  It proves square-zero of the primal complex, but square-zero
does not manufacture a dual scalar cocycle.  To attach (1.1), one must solve
the dual equations across all relation Hasse levels and all returned
conormal roles.  No such solution is presently emitted.

For an arbitrary relation prime there is an additional zero-order condition:
evaluation at the integral production node must even factor through the
relation quotient.  This requires the relation ideal to vanish at the
corresponding production point.  Roy fixes only its selected exponential
point; it does not supply a second integral point on every relation variety.

## 5. Why the split four-face factor does not repair it

Let `K_face` be the existing split four-face complex, with constant-face
inclusion `i` and augmentation `e` satisfying `e i=1`.  If a covector `h`
on the relation-production factor has

```text
h d_rel !=0,
```

then on the constant-face retract

```text
(h tensor e)(d_rel tensor 1+...)(x tensor i(1))
 =(h d_rel)(x) !=0.                                   (5.1)
```

The omitted face-differential term vanishes after `e`.  Therefore tensoring
with `K_face` preserves the obstruction.  Extra components on nonconstant
faces could cancel it, but those components and their analytic estimates
would be new data.  Four-face support or `d_total^2=0` alone is insufficient.

The checker realizes (5.1) with (4.1) and a two-coordinate split face.  This
finite matrix is only a witness; the general result follows from the
retraction identity.

## 6. Minimal valid analytic-attachment theorem

For `0<=k<r`, a same-object attachment must emit covectors `H_(N,k)` on the
complete residual endpoint satisfying all of the following.

1. **Literal restriction.** On the selected production packet,
   `H_(N,k)` restricts to `lambda_3 partial_U^[k]`.
2. **Dual totalization.** `H_(N,k)d_N=0` after including relation,
   non-tangent conormal, Spencer and every signed four-face component.
3. **Raw Roy expansion.** Under one explicit augmented based comparison,
   each `H_(N,k)` is a combination of the raw rows (1.3), at unchanged Roy
   nodes and within the available jet halo.
4. **Subcritical norm.** The logarithm of the coefficient `l1` norm of that
   expansion, together with the comparison and its inverse, is `o(N^u)`.
5. **Prefix compatibility.** The completed covectors are nested in `k` and
   preserve the integral top-exterior value `3^r`; no projection to the old
   rank-one line occurs before the high-rank product formula.

Clauses 2--4 are the analytic version of the missing augmented endpoint
change.  Existing results provide the raw Roy estimate and the primal
Hasse--conormal complex separately, but not these dual covectors on the same
object.  In particular, the estimate

```text
|F^[k](3)| <= sup_(|U-3|<=1)|F(U)|                 (6.1)
```

may be used only after Clause 3 identifies `F` with the same raw holomorphic
function and proves that the indicated disc lies in its controlled domain.
At present (6.1) is a conditional Cauchy statement, not a proof of Clause 3.

## 7. Consequence for the prefix-exchange route

The algebraic prefix result remains valid:

```text
C_r(3) in GL_r(Z),
det(C_r(3) M_q|Z_r)=3^r.                              (7.1)
```

This audit does not weaken (7.1).  It locates the next obstruction exactly:
the high-rank determinant has not been attached to `r` independent
Roy-small rows on the same arbitrary-relation endpoint.  The next useful
construction is a dual conormal/four-face completion satisfying Section 6,
not another application of Cauchy's inequality to an untyped polynomial.

## 8. Reproduction

Run

```powershell
python computations/check_t4_production_hasse_analytic_attachment.py
```

The checker verifies the exact coefficient--Toeplitz contractions, row
support separation, multiplier-node mismatch, non-tangent conormal block,
and persistence of that block under a split-face retract.
