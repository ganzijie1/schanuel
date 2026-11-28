# T2--T4 endpoint identification audit

Date: 2026-11-25

## 1. Verdict

The present T2 and T4 ledgers share the same **abstract rank-one adjacent
linear-algebra invariant**, but they have not yet been proved to use the same
concrete endpoint map.

| Question | Current verdict | Exact reason |
|---|---|---|
| Same abstract rank-one quotient? | Yes, conditionally on a concrete matrix identification | Both reduce to deleting one certificate row from `A=[B;c]`, and the Schur--primitive-Pluecker identity is exact. |
| Same rational linear map? | Proved only before restoring the relation factor and returned faces | In the relation-free one-axis normalized Rees window, an explicit integral source change and Spencer homotopy identify the mixed fold with `Phi_q`.  No extension through `C_rel`, `h_infty`, and the returned faces is proved. |
| Same integral lattice? | False for the full natural central-evaluation lattices; exact on the selected rank-one certificate line | At `(A,B)=(0,2)` the full polynomial-to-jet evaluation has determinant `6`, and in general its Smith factors are nontrivial.  Nevertheless, after consecutive-color difference the constant line lands primitively, and the two integral certificate subquotients are literally equal.  The extension through T4's relation coordinates and free resolution remains open. |
| Same coordinate basis? | No current equality | Power/falling and mixed/Euler changes are integral triangular, but the spectral/falling evaluation and ordinary/divided-jet changes have nontrivial factorial Smith factors. |
| Same certificate coordinate `e`? | Proved as `e_(0,0)` in the relation-free one-axis model; open after restoring relations | Central jet evaluation sends `1` to `sum_j e_(j,0)` and the integral consecutive-color difference sends this exactly to `e_(0,0)`. |
| Same archimedean metric? | No | T2 uses the coefficient Euclidean metric and, in the endpoint analysis, an explicitly weighted falling metric.  T4 has the Euclidean determinant-line metric inherited from its original based complex.  None of the known integral changes is an isometry. |

Thus the full T4 residual four-face/constant-row determinant line cannot yet be
replaced by the T2 leverage bound.  Integral unimodularity and matching
Smith exponents do not close this gap.

The restricted theorem and its exact homotopy are proved in
`T2-T4-RELATION-FREE-SPENCER-BRIDGE.md`.  The complete Smith form, minimal
saturation, and the corrected zero-cost rank-one comparison are proved in
`T2-T4-EVALUATION-LATTICE-SATURATION.md`.  The determinant-six example remains
a counterexample only to a full ambient lattice isomorphism.

## 2. The two concrete objects

### 2.1 T2

In ordinary derivative coordinates, the lifted T2 map has columns

```text
(s,m,k),  0<=s<=q, 0<=m<L, 0<=k<K,
```

and rows

```text
(t,j,r), 0<=t<=q+A, 0<=j<=B, 0<=r<=A.
```

Its entry is

```text
Phi_q[(t,j,r),(s,m,k)]
 =2^(mj) binom(r,t-s)m^(t-s)(k)_(r-t+s)j^(k-r+t-s),   (1)
```

on its triangular support and zero elsewhere.  Hence the displayed
ordinary-jet model is integral.  A target is a standard constant-`U`
coordinate

```text
e_2=e_(t=0,J0,d).                                      (2)
```

The invariant to be bounded is

```text
lambda_(e_2)(Phi_q)
 =min_(Phi_q x=e_2)||x||_2^2
 =e_2^T(Phi_q Phi_q^T)^+e_2.                          (3)
```

The raw norm in (3) is the coefficient Euclidean norm.  The explicit
balanced coefficient norm later used in T2 is

```text
||z||_bal=||Qz||_2,
Q_(j,r)=w_j(B+1)^r,                                   (4)
```

together with weighted falling synthesis columns in the endpoint quotient.
Every return from (4) to the raw coefficient metric must be charged.

### 2.2 T4

The prolonged T4 source has cells

```text
B^(n,k)=M_n tensor e_k tensor C_rel,                  (5)
```

where `n` is multiplier degree, `k` is jet order, and `C_rel` is the fixed
free relation resolution.  Truncation to the rectangle

```text
0<=n<=T, 0<=k<=K                                      (6)
```

produces the exact commutator

```text
epsilon_T=P_T[d(1-Q_T)h_infty+h_infty(1-Q_T)d]I_T,    (7)
```

which factors through the four faces in `n` and `k`.  The transferred
endpoint projector also retains the low strands, the constant class, and
the relation endpoint.  After common-bulk cancellation the adjacent
complexes are

```text
0 -> E_A -> K_A -> N -> 0,
0 -> E_B -> K_B -> N -> 0,                            (8)
```

where `E_A,E_B` contain the constant row, four faces, and relation/Euler
endpoint cells.  `Cone(id_N)` cancels integrally with determinant one.

The underlying target lattice is not a raw monomial quotient.  It is the
saturated lattice

```text
R_T^sat=V_T intersect R_Z^tf,                         (9)
```

and the certificate class is the primitive constant line `Z*1` in (9).

The four T4 faces in (7) and the T2 endpoint columns are therefore not the
same objects by definition.  T4 faces record exits from the `(n,k)` chain
rectangle.  The explicit T2 endpoint classes record finite color
translation anomalies, two spectral windows, and selected classes in the
bulk cokernel.  A theorem may identify them after contraction and change of
coordinates, but that theorem is not currently present.

## 3. Required commutative diagram

The missing theorem must construct a stabilized based chain comparison,
not just an equality of dimensions.  Its essential square is

```text
 X_4  ---------------- d_4 ---------------->  Y_4
  | Theta_X                                   | Theta_Y
  |                                           |
  v                                           v
 X_2  ---------------- Phi_q -------------->  Y_2
```

with certificate projections

```text
 Y_4 --pi_const--> Z*1
  | Theta_Y          | theta_const
  v                  v
 Y_2 --<e_2,->-----> Z.                              (10)
```

Here `X_4 -> Y_4` is the residual T4 endpoint differential after the common
`Cone(id_N)` cancellation, while `X_2 -> Y_2` is the active-row restriction
of `Phi_q`.  Contractible based summands may be added on either side.  The
required identities are

```text
Theta_Y d_4 = Phi_q Theta_X,
<e_2,Theta_Y y> = theta_const(pi_const(y)),            (11)
```

and, after deleting the certificate coordinate,

```text
bar(Theta_Y) pi_+ d_4 = pi_(e_2)^+ Phi_q Theta_X.      (12)
```

Equations (11)--(12) must hold on the actual finite endpoint quotient, not
only on the infinite symbol complex.  They must also identify the four-face,
Euler, and relation cells with the selected T2 cokernel classes without a
second hidden copy.

At finite places, `Theta_X,Theta_Y` must be based integral equivalences, or
their cokernel exponents must be assigned explicitly to the existing
`g_a`, `b!`, `D_fixed`, and `D_p^L_p` ledger.  At infinity, one needs either

```text
Theta_X^*Theta_X=I, Theta_Y^*Theta_Y=I,                (13)
```

in the stated metrics, or the weaker proved estimate

```text
log cond_2(Theta_X)+log cond_2(Theta_Y)
 <= O(A log A+A log B+B^2 log B+L^2).                 (14)
```

No current document constructs `Theta_X,Theta_Y` satisfying (11)--(14).

## 4. What is already proved

### 4.1 The common rank-one identity

For any *already identified* full-row-rank matrix `A=[B;c]`, with `e` the
coordinate of `c`,

```text
covol(Row_Q(B) intersect Z^n)/covol(Row_Q(A) intersect Z^n)
 =Delta(A)/Delta(B) sqrt(e^T(AA^T)^(-1)e).             (15)
```

Equivalently it is the ratio of primitive Pluecker norms.  This is exact and
contains no boundary-rank factor.  Formula (15) proves that no additional
large boundary determinant is needed **after** (11)--(14) are established.
It does not itself identify the matrix.

### 4.2 Integral common-bulk cancellation

Equation (8) is proved in the original integral monomial/resolution bases.
The quotient complex `N` is literally the same based complex on both sides,
so its comparison cone is `Cone(id_N)` with determinant one.  This proves a
finite-place cancellation.  It gives no Euclidean isometry between the
remaining `E_A,E_B` and the T2 coordinates.

### 4.3 Basis and Smith ledger

| Change | Exact finite-place result | Archimedean result | Identification limit |
|---|---|---|---|
| Mixed jets to Euler packet on the prolonged module | `T(N)` is integral unitriangular and `T(N)^(-1)=T(-N)` | Not orthogonal; entries grow with the derivative operator | It is not a scalar column operation after the Macaulay fold and need not descend through the relation ideal. |
| Spencer transport | Its finite exponential is integral unimodular | No isometry theorem | Its truncation failure is precisely the four-face term; it does not remove that endpoint. |
| Powers to falling factorials | Stirling matrices lie in `GL_Z` with determinant one | Both directions have logarithmic coefficient height `O(A log(A+2))`, not norm one | This identifies individual color-polynomial bands, not the full T4 relation complex. |
| Falling evaluation `E_B[j,d]=(j)_d` | `E_B=Pascal_B diag(0!,...,B!)`; `SNF(E_B)=diag(0!,...,B!)`, exponent `B!` | `||E_B^(-1)||_2<=sqrt(2e)` but `||E_B||_infinity<eB!` | It is not unimodular.  The forward cost must be included in the weighted metric or charged as `O(B log B)`. |
| Ordinary to divided jets | The quotient exponent divides `A!` (or the appropriate top factorial) | Diagonal factorial scaling is not an isometry | The existence of a saturated common divided-power lattice for the directional packet is conditional. |
| T4 Euler selector | Same factorial Smith pattern `diag(0!,...,b!)` and exponent `b!` | No metric identification with `E_B` | Equality of invariant factors does not specify a chain isomorphism or identify `b` with the T2 color cutoff `B`. |
| Spectral to falling endpoint blocks | Exact `V_B=E_B P_B^T`; selected blocks `F_B,G_B` have controlled inverse norm | Proved only in the explicit weighted quotient metric | Descent through the bulk cokernel and six omitted Ferrers directions remains open. |
| Relation endpoint | Killed by `D_p^L_p` | No archimedean norm follows | This endpoint has no explicit counterpart among the current rows of `Phi_q`. |

Two small matrices already disprove any inference from unimodularity to
isometry.  In degree two the Stirling change contains

```text
x^2=(x)_2+(x)_1,
```

so its Gram matrix is not the identity.  Likewise, at scalar `N=1`,

```text
T(N)=[1 0 0; 1 1 0; 1 2 1]
```

is unimodular but not orthogonal.  For `B=2`,

```text
E_2=[1 0 0; 1 1 0; 1 2 2]
```

is not even unimodular: its determinant is `2`.

## 5. The precise unresolved maps

The endpoint theorem is reduced to the following concrete obligations.

1. **Cell map.**  Give formulas taking every residual T4 face cell
   `M_n tensor e_k tensor C_rel`, every Euler cell, and every relation cell
   to a row or quotient class of the T2 coefficient-Toeplitz system.

2. **Differential compatibility.**  Verify (11) cell by cell, including the
   Spencer signs and the four-face return terms in (7).  An equality only on
   the associated graded or infinite window is insufficient.

3. **Constant-row identification.**  Specify `(J0,d)` and prove that the
   primitive class `1 in R_T^sat` maps to exactly `e_(0,J0,d)`, with no
   lower-row combination and no nonprimitive integer multiple.

4. **Lattice comparison.**  Compare the saturated lattice (9), including
   its relation-resolution basis, with the ordinary-jet lattice of (1).
   Record the Smith exponent of every nonunimodular step.  Matching ranks or
   matching factorial exponents is not enough.

5. **Quotient descent.**  Prove that `V_B=E_BP_B^T` descends through the T2
   bulk image and the six omitted Ferrers directions.  This is the existing
   T2 quotient-intertwining lemma; using the inverse of the same endpoint
   minor to define the map would be circular.

6. **Relation-factor cancellation.**  Show whether `C_rel` cancels in a
   based contractible summand or maps to explicit T2 rows.  Presently the
   T2 two-window model has no displayed relation-resolution index.

7. **Metric comparison.**  Compute the pullback Gram matrices

   ```text
   G_X=Theta_X^*Theta_X, G_Y=Theta_Y^*Theta_Y
   ```

   between the original Roy coefficient metric and the T2 weighted falling
   metric, and prove (13) or (14).  Determinant one is irrelevant to this
   step.

8. **Adjacent deletion and oversampling.**  Prove that deleting the T4
   constant row corresponds exactly to deleting the T2 row `e_2`, then use
   certificate-quotient monotonicity to add the unused Roy columns while
   keeping the final target lattice fixed.

Items 1--4 and 6 are T4-to-T2 identification work.  Item 5 is the existing
T2 endpoint assembly gate.  Item 7 is the genuinely archimedean part.  None
can be replaced by the finite exponent theorem.

## 6. Minimal acceptable theorem

A sufficient endpoint theorem can now be stated without ambiguity:

> For the fixed relation model and the selected Roy axis packet, the
> residual based adjacent T4 complex, after cancellation of
> `Cone(id_N)`, is stably chain equivalent over `Z` to the active-row
> adjacent complex of `Phi_q`; the equivalence sends the primitive constant
> class to one standard target `e_(0,J0,d)`, has only the already listed
> Smith exponents, and its source and target condition numbers satisfy
> (14) in the original coefficient metrics.

This theorem would make (15) applicable with the T4 finite factor and the T2
leverage factor exactly once.  The current files prove its ingredients on
separate ambient factors, but not the assembled theorem.

## 7. Reproducer

`computations/t2_t4_endpoint_basis_audit.py` is a low-memory exact regression
check for the proved basis ledger.  It verifies the inverse Stirling
matrices, the falling-evaluation factorization and inverse, the factorial
Smith diagonal, and the inverse binomial transport.  It also explicitly
checks that all three displayed coordinate changes are non-isometric.  The
script deliberately reports

```text
endpoint_chain_identification_checked = False,
```

because no finite sample can replace the missing chain map (11).

## 8. Reduction to one augmented extension block

`T2-T4-AUGMENTED-EXTENSION-BLOCK-REDUCTION.md` sharpens items 1--7 above.
After applying the proved relation-free core transport and retaining the
relation/Euler/four-face cells as a stabilization, the residual endpoint has
block form

```text
D_N=[P_N C_N; 0 R_N].
```

Here `P_N` is the raw active orbit--jet matrix and `R_N` is the complete
signed extension block.  The required based chain comparison exists exactly
when the augmented integral equation

```text
C_N=P_N X_N+Y_N R_N
```

has a solution preserving the constant and evaluation rows.  The associated
source and target maps are unitriangular, and their bidirectional norm and
Gram costs are bounded by

```text
2 log(1+||X_N||_1)+2 log(1+||Y_N||_1).
```

Thus the open map is no longer an arbitrary `Theta_X,Theta_Y`: it is the
vanishing, with subcritical-height null-homotopy, of one explicit integral
extension class.  The actual construction has not yet emitted `C_N`, so the
criterion is not yet verified for the Roy endpoint.  The exact checker
`computations/t2_t4_augmented_extension_block.py` verifies the reduction and
also gives a same-Smith-data extension which does not split over `Z`.

For a nonsplit relation endpoint, integral vanishing is unnecessarily
strong.  The accepted controlled-isogeny version asks instead for

```text
d_N C_N=P_N X'_N+Y'_N R_N,       d_N | D_fin(N),
```

with the corresponding evaluation equation and subcritical numerator
height.  The original T4 image generator `a_N` is retained and paid once by
`D_fin`; the rational shears are used only to compare real minimum norms.
Because they fix the constant target, the split stabilized minimum norm is
exactly the raw T2 minimum norm.  This avoids both a relation-rank
determinant and a repeated finite charge.
