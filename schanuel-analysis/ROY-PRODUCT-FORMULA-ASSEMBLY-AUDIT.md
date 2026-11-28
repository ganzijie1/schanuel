# Roy 2001 product-formula assembly audit

Date: 2026-11-25

## 0. Verdict

Gate I is **not** a consequence of the currently separate statements called
E, G, and H in `SCHANUEL-PROOF-ASSEMBLY-GATES.md`.

The missing item is not another improvement of the already subcritical
exponents.  It is a common-object theorem.  For each fixed relation prime and
large `N`, the finite-place presentation, the archimedean inverse estimate,
the constant certificate, and the Roy evaluation functional must all be
proved to refer to one and the same rank-one quotient

```text
Q_N = Phi_N^(-1)(Z*1)/ker(Phi_N).                      (0.1)
```

The present T4 object and the present T2 object have only been shown to obey
the same *abstract* Schur-complement identity.  The rational map, saturated
integral lattice, certificate coordinate, and metric identification are not
yet the same concrete objects; this is recorded explicitly in
`T2-T4-ENDPOINT-IDENTIFICATION.md`, lines 8--22 and 188--220.

There is, however, no further independent asymptotic theorem after the
following strengthened interface is proved:

```text
CommonRoyCertificate(p,N):
  one integral map Phi_N with primitive constant target Z*1;
  one rank-one quotient Q_N as in (0.1);
  one positive generator a_N of im(Q_N -> Z*1);
  one descended evaluation functional at the selected exponential point;
  the T4 finite divisor and T2 archimedean norm on this same Q_N;
  the full Roy-box smallness estimate on every column used by Phi_N.
                                                               (0.2)
```

Conditional on (0.2), Gate I is a short formal inequality.  Thus the precise
classification is:

```text
current E + current G + current H                 => I does not follow;
E/G/H + CommonRoyCertificate identification      => I is formal;
subcritical exponent tables without (0.2)        => no conclusion.
```

## 1. What Roy 2001 actually supplies

The primary local source is
`literature/roy-2001-arithmetic-criterion.txt`.

1. Lines 17--24 state Schanuel's conjecture for a fixed positive integer
   `l`.  The paper explicitly says that the general case is open.
2. Lines 25--31 introduce `D=partial_X0+X1 partial_X1` and define polynomial
   height as the maximum absolute value of the coefficients.
3. Lines 32--54 state Conjecture 2.  For fixed `l`, linearly independent
   `y_1,...,y_l`, nonzero `alpha_j`, and positive parameters satisfying

   ```text
   max(1,t0,2t1) < min(s0,2s1),
   max(s0,s1+t1) < u < (1+t0+t1)/2,                 (1.1)
   ```

   one assumes, for every sufficiently large integer `N`, a nonzero
   `P_N in Z[X0,X1]` of partial degrees `N^t0,N^t1`, coefficient height at
   most `exp(N)`, and the full-box estimate

   ```text
   |D^k P_N(sum_j m_j y_j, product_j alpha_j^m_j)|
      <= exp(-N^u)                                  (1.2)
   ```

   for all `0<=k<=N^s0` and `0<=m_j<=N^s1`.
4. Lines 57--66 give the exact quantifier conversion: for a fixed `l`, truth
   of Conjecture 2 for at least one admissible parameter tuple implies the
   Schanuel statement for that `l`; conversely Schanuel for that `l` gives
   Conjecture 2 for every admissible tuple.
5. Theorem 3, lines 394--401, is Waldschmidt's auxiliary-polynomial theorem.
   It constructs one nonzero integer polynomial from analytic parameters
   `Delta,r,T0,T1,U`; it does not mention a relation prime, a determinant
   line, a number-field product formula, or a global algebraic certificate
   attached to a hypothetical algebraic relation.
6. Section 5, lines 527--553, substitutes

   ```text
   Delta=N, r=1+c N^s1, T0=N^t0, T1=N^t1, U=2N^u,
   c=sum_j |y_j|,                                    (1.3)
   ```

   and uses Cauchy's inequality to obtain (1.2).  This is where arbitrary
   fixed `l` enters: the entire `l`-dimensional node box is contained in one
   complex disk of radius `1+cN^s1`.

Therefore “Roy's product-formula contradiction” is project terminology for a
new downstream argument.  It is not a theorem or paragraph already present
in Roy 2001.  Roy supplies the criterion and Waldschmidt supplies the small
polynomials; neither supplies Gate I.

## 2. Fixed relation prime and the single global certificate

Fix, in this order:

```text
ell >= 1;
(y_j,alpha_j) with the Roy hypotheses;
a hypothetical relation prime p for their evaluation point;
one admissible parameter tuple satisfying (1.1);
one sufficiently large N;
the corresponding Waldschmidt polynomial P_N.       (2.1)
```

All constants below may depend on the already fixed `ell`, point, relation
model `p`, and parameter tuple, but not on `N`.

Let

```text
Phi_N : F_N -> R_N^sat                              (2.2)
```

be the actual integral orbit--jet Macaulay map over the saturated filtered
coordinate lattice of `p`.  Let `C=Z*1` be the primitive constant line and
define `Q_N` by (0.1).  Suppose its rational rank is one.

The map induced by `Phi_N` is injective on `Q_N` and has image an ideal of
`Z`.  Consequently there is a **unique positive integer** `a_N` such that

```text
im(Q_N -> C) = a_N Z.                               (2.3)
```

There is also a unique class `q_N in Q_N`, up to the already fixed positive
orientation, satisfying

```text
Phi_N(q_N)=a_N*1.                                   (2.4)
```

This pair `(a_N,q_N)` is the correct unique global certificate.  An arbitrary
representative of `q_N` in `F_N` is not unique, but every two representatives
differ by a syzygy.  Any evaluation functional used below must annihilate
those syzygies, hence descend to `Q_N`; otherwise it is not an invariant and
cannot enter Gate I.

If adapted row matrices are written as `A_N=[B_N;c_N]`, then Smith normal
form gives the exact integer

```text
a_N = Delta_rank(A_N)(A_N)/Delta_rank(B_N)(B_N).     (2.5)
```

This is the arbitrary-dimensional version of equations (P1)--(P3) in
`CURVE-CERTIFICATE-QUOTIENT-LATTICE.md`, lines 42--70.  It does not require
cutting the relation variety to a curve.

## 3. Every finite place

For each rational prime `q`, normalize

```text
|x|_q=q^(-v_q(x)).                                  (3.1)
```

Equation (2.5) gives

```text
v_q(a_N)
 = v_q(Delta(A_N))-v_q(Delta(B_N))
 = length_Zq(C_q/im(Q_N,q)).                        (3.2)
```

Only finitely many values are nonzero.  For T4's currently constructed
endpoint quotient, the general fixed-relation ledger proves an exponent of
the form

```text
a_N | D_fin(N),
D_fin(N)=g_a*b!*D_fixed*D_p^L_p                     (3.3)
```

before any T2 factors that genuinely belong to the same identified endpoint
are added.  Only after the common-object identification (0.2) may this T4
index be identified with the integer `a_N` of (2.3).  Conditional on that
identification,

```text
0 <= v_q(a_N) <= v_q(D_fin(N))                      (3.4)
```

at every `q`, and

```text
log a_N = sum_q v_q(a_N) log q <= log D_fin(N).     (3.5)
```

The direction matters.  The T4 theorem supplies an **upper** bound on the
finite obstruction/index.  Calling it merely a “finite divisibility lower
bound” loses the sign needed in the final inequality.

For fixed `p` the audited relation contribution is

```text
L_p=ell*(a-1)+beta_p+O_p(1),
log D_p^L_p=O_p(A),                                 (3.6)
```

not one copy of `D_p`.  `T4-RELATION-PRIME-POWER-BARRIER.md`, lines 18--49,
shows by `Y=q`, `Y^a=q^a` that the one-copy assertion is false in general.

## 4. Infinite place and the exact quotient norm

Put the Euclidean metric on the already identified source of `A_N`.  Let `e`
be the coordinate of the same constant row `c_N`.  The unique minimum-norm
real solution of

```text
A_N x=e
```

has squared norm

```text
||x_min||_2^2=e^T(A_N A_N^T)^(-1)e.                 (4.1)
```

The rank-one quotient has the exact covolume

```text
covol_infinity(Q_N)
 = a_N sqrt(e^T(A_N A_N^T)^(-1)e)
 = ||pl_prim(B_N)||_2/||pl_prim(A_N)||_2.           (4.2)
```

This is the closed elementary identity proved in
`T2-T4-SCHUR-COMPLEMENT-BRIDGE.md`, equations (3)--(4), lines 42--53.

The intended E/G bridge would yield, on this same matrix and metric,

```text
log covol_infinity(Q_N)
 <= log D_fin(N) + H_arch(N)/2.                     (4.3)
```

No determinant over all boundary rows may be inserted after (4.3); that
would charge the same rank-one quotient twice.

At present (4.3) is not available for the concrete T4 endpoint.  T2 and T4
have not been identified in the same rational map, saturated lattice,
constant coordinate, or metric.  Equality of Smith exponents or abstract
matrix shape does not imply (4.3).

## 5. Evaluation anchor and nonzero source

Let `z` denote the selected complex point satisfying `p(z)=0`.  Evaluation of
the polynomial identity (2.4) gives

```text
a_N = sum_i b_i(z) q_i(P_N;z),                      (5.1)
```

for any representative `(b_i)` of `q_N`.  Because a syzygy evaluates to
zero, (5.1) descends to a linear functional

```text
ev_z : Q_N tensor R -> C.                           (5.2)
```

The nonzero source is now exact:

```text
a_N is the positive generator of a nonzero ideal,
hence a_N>=1 and ev_z(q_N)=a_N!=0.                  (5.3)
```

This is stronger and safer than choosing one Roy jet and trying to prove
that jet nonzero.  It also explains what Gate H must prove: not merely that
`P_N` is nonzero, but that the constant target has rational rank one and that
the evaluation identity (5.1) survives the saturated relation quotient.

An ordinary algebraic resultant evaluated at the selected point is not a
substitute.  As `ALGEBRAIC-RESULTANT-ANCHORING-BARRIER.md`, lines 20--52,
shows, the relation coordinate algebra can remain positive-dimensional, so
evaluation need not be algebraic.  The constant certificate avoids this
obstruction because its value is the literal integer `a_N`, not a purported
norm of a transcendental evaluation.

## 6. Height and the rational product formula

The algebraic number field is simply `Q` for the certificate (2.3).  Its
absolute logarithmic height is

```text
h(a_N)=log a_N<=log D_fin(N).                        (6.1)
```

The complete normalized product formula is

```text
log|a_N|_infinity + sum_q log|a_N|_q
 = log a_N-sum_q v_q(a_N)log q
 = 0.                                                (6.2)
```

Thus no unspecified number field, embedding multiplicity, or denominator is
allowed in the assembly.  If a proposed proof uses an algebraic number in a
larger field, it must separately specify that field, every normalized place,
all local degrees, integrality/denominators, and its height.  None of that is
provided by Roy 2001.

For the constant-certificate route, (6.2) is mostly bookkeeping: the actual
contradiction can be written directly as `1<=|a_N|`.  Nevertheless (6.2)
certifies that the finite and infinite ledgers use the same integer and the
same normalization.

## 7. Roy smallness and the net exponent

Every orbit--jet column used in `Phi_N` must come from the Roy box in (1.2),
or be added through a proved monotonicity operation that cannot increase the
certificate quotient.  Let

```text
B_eval(N)
```

denote the logarithmic cost of multiplier evaluation, the number of selected
columns, and fixed relation-model norms.  Evaluation at `z` gives the exact
dual lower bound (compare `CURVE-CERTIFICATE-QUOTIENT-LATTICE.md`, lines
72--102)

```text
log covol_infinity(Q_N)
 >= log a_N + N^u-B_eval(N).                        (7.1)
```

Combining (7.1) with the common-object upper bound (4.3) yields

```text
0 <= -N^u
     + B_eval(N)
     + log D_fin(N)
     + H_arch(N)/2
     - log a_N.                                      (7.2)
```

Since `a_N>=1`, a sufficient uniform bound is

```text
B_total(N)
 := B_eval(N)+log D_fin(N)+H_arch(N)/2
 = o(N^u).                                           (7.3)
```

The net exponent is therefore

```text
-N^u+B_total(N),                                    (7.4)
```

and must be strictly negative for all sufficiently large `N`.

For the representative ledger already used locally,

```text
log D_fin(N)
 <= log(A!)+2log(B!)+log g_a+log(b!)+O_p(A),

H_arch(N)
 = O(A log A+A log B+B^2 log B+L^2),                (7.5)
```

whose displayed terms are `N^(1.2+o(1))` against `N^1.35`.  This verifies
only the numerical inequality (7.3).  It does not establish (0.2), (4.3), or
(5.2), so it is not an assembly proof.

More generally, the Roy inequalities imply at least `t0<u` and `2t1<u`.
They do not by themselves prove that every endpoint, basis-change, relation,
and multiplier-evaluation cost in `B_total` has one of these exponents; each
term still needs a source theorem and a single-charge proof.

## 8. Quantifiers: Waldschmidt, Roy, relation primes, and arbitrary `ell`

The correct quantifier order is

```text
for every fixed ell>=1:
  for every fixed Q-linearly independent tuple y:
    choose alpha_j=exp(y_j);
    choose one admissible parameter tuple;
    assume trdeg<ell and fix the resulting relation prime p;
    for every sufficiently large N:
      Waldschmidt supplies P_N;
      construct CommonRoyCertificate(p,N);
      derive (7.2), contradicting (7.3).
then Roy Section 5 gives Schanuel for this ell.        (8.1)
```

Important consequences:

1. `ell` is arbitrary but fixed while `N->infinity`.  Costs such as
   `O(ell*A)` are subcritical for each fixed `ell`.  No uniform threshold in
   all `ell` is required by Roy's equivalence.
2. The relation prime is also fixed after the hypothetical tuple is fixed.
   Constants `D_p`, `beta_p`, and the final `N_0(p,ell,y)` may depend on it.
   What is required is a theorem applicable to every such fixed prime, not
   one constant uniform over the moduli of all primes.
3. The Waldschmidt polynomial is supplied for every sufficiently large `N`,
   not merely along a subsequence.  Any certificate theorem used in (8.1)
   must work for those polynomials after one common threshold.
4. One admissible parameter tuple per fixed `ell` is enough.  Roy lines
   57--66 explicitly state this.  Proving the assembly only for the sample
   exponents is legitimate only if every structural theorem is also proved
   for those exponents and every Roy inequality in (1.1) is strict.
5. Theorem 3 is one-complex-variable analytic construction, but Section 5
   covers the full `ell`-box by the disk radius in (1.3).  This does not make
   the later relation-prime certificate one-dimensional.

## 9. Exact residual gap after assuming E/G/H

There are two interpretations of “E/G/H are closed.”

### 9.1 Current, componentwise interpretation

- E proves a balanced inverse for the explicit T2 structured matrix.
- G proves the finite-place exponent for the T4 based endpoint complex.
- H proves a nonvanishing statement for a selected polynomial/jet or a
  primitive pairing.

Under this interpretation I remains open.  None of the three assertions
constructs (0.2).  In particular they do not prove:

1. the T2 matrix is the contracted T4 endpoint map;
2. their integral lattices and constant coordinates agree;
3. their metrics agree with subcritical condition number;
4. evaluation at the selected exponential point descends through the same
   syzygy quotient;
5. H's nonzero object is the positive generator `a_N` in (2.3);
6. all columns retained after contraction lie in Roy's full small-value box;
7. all thresholds can be maximized in the quantifier order (8.1).

This is an independent **assembly/interface gap**, though not evidence for a
new transcendence estimate.

### 9.2 Strengthened common-certificate interpretation

If E/G/H are strengthened to include (0.2) and the seven identifications
above, then Gate I is formally automatic:

```text
(2.3) gives a_N>=1;
(3.2)--(3.5) give every finite place and h(a_N);
(4.2)--(4.3) give the infinite norm of the same Q_N;
(5.1)--(5.2) anchor Roy smallness to that quotient;
(7.1)+(4.3) give (7.2);
(7.3) makes its right side negative.                 (9.1)
```

No separate resultant, boundary determinant, or higher number-field product
formula should then be introduced.

## 10. Acceptance test for closing Gate I

Gate I may be marked closed only when a single theorem, or a composable chain
of theorems with literally matching types, supplies all of the following for
every fixed `ell`, tuple, and relation prime:

1. the integral map `Phi_N` and saturated target lattice;
2. the primitive constant line and rank-one quotient `Q_N`;
3. the positive generator `a_N` and exact valuation formula (3.2);
4. the finite divisor (3.3) at every prime;
5. the exact infinite norm (4.2) in the metric used by T2;
6. the descended evaluation functional (5.2);
7. the identity `ev_z(q_N)=a_N!=0`;
8. the full Roy-box bound on every evaluated column;
9. the height formula (6.1) and normalization (6.2);
10. the one-line net inequality (7.2) with `B_total=o(N^u)`;
11. a common threshold with the dependency order (8.1).

Until then the correct status is:

```text
Gate I: open (common-certificate assembly missing),
not: closed because every displayed auxiliary exponent is subcritical.
```

## 11. Source map

- Roy primary statement and equivalence:
  `literature/roy-2001-arithmetic-criterion.txt`, lines 17--66 and 527--553
  (Acta Arith. 97 (2001), pp. 183--184 and 194).
- Waldschmidt theorem as quoted by Roy:
  same file, lines 394--401 (p. 190).
- Rank-one certificate, Smith integer, evaluation lower bound:
  `CURVE-CERTIFICATE-QUOTIENT-LATTICE.md`, lines 24--102.
- Arbitrary-dimensional saturated quotient:
  `T4-HIGHER-DIMENSION-CERTIFICATE-QUOTIENT.md`, lines 20--125.
- General fixed-relation finite ledger:
  `T4-PRIMITIVE-ADJACENT-MASTER-AUDIT.md`, lines 13--58 and 116--168.
- Exact Schur/Pluecker identity:
  `T2-T4-SCHUR-COMPLEMENT-BRIDGE.md`, lines 30--95 and 137--160.
- Missing concrete endpoint identification:
  `T2-T4-ENDPOINT-IDENTIFICATION.md`, lines 8--22, 184--220, and 239--290.
- Relation prime-power obstruction:
  `T4-RELATION-PRIME-POWER-BARRIER.md`, lines 18--49 and 77--110.
- Ordinary-resultant anchoring obstruction:
  `ALGEBRAIC-RESULTANT-ANCHORING-BARRIER.md`, lines 20--71.

## 12. The minimal commuting diagram

The common-certificate interface can be stated without any asymptotic
notation.  Let `F_N` and `R_N` be finite free integral lattices, let

```text
Phi_N:F_N -> R_N,
C_N=Z*1 subset R_N,
Lambda_N=Phi_N^(-1)(C_N),
Q_N=Lambda_N/ker(Phi_N).                             (12.1)
```

Assume that `C_N` is primitive and that the induced rational map from `Q_N`
to `C_N` has rank one.  If `z` is the selected complex point, the required
evaluation is a map

```text
epsilon_z:R_N -> C,       epsilon_z(1)=1,            (12.2)
```

for which every relation used to define `R_N` vanishes at `z`.  Put

```text
lambda_z=epsilon_z o Phi_N:F_N -> C.                 (12.3)
```

There are then two literal commuting diagrams:

```text
F_N ---------------- Phi_N ----------------> R_N
 |                                           |
 | lambda_z                                  | epsilon_z
 v                                           v
C  ================= identity =============> C,      (12.4)

Lambda_N ------------ Phi_N -------------> a_N Z*1
 | pi                                        | epsilon_z
 v                                           v
Q_N ---------------- bar(lambda_z) --------> a_N Z.  (12.5)
```

The lower horizontal arrow is well defined because
`ker(Phi_N) subset ker(lambda_z)`.  The right vertical arrow in (12.5) is
the identity after identifying `a_N*1` with `a_N`.  Hence the unique oriented
generator `q_N` satisfies

```text
bar(lambda_z)(q_N)=a_N.                             (12.6)
```

This diagram separates three facts that were previously easy to conflate:

1. `a_N` is minimal and positive because it is the positive generator of an
   integral image ideal, not because one selected analytic value is nonzero;
2. evaluation descends because it is composed with the same `Phi_N`, not
   because two matrices have matching ranks;
3. Roy smallness is an additional norm estimate for `lambda_z`; it is not
   part of the algebraic proof that (12.4)--(12.6) commute.

The exact hypotheses needed to instantiate the diagram are therefore:

```text
CRC-1  one based integral map Phi_N;
CRC-2  a primitive constant class 1 in its actual saturated target;
CRC-3  rank_Q(Q_N)=1;
CRC-4  an evaluation epsilon_z on that target with epsilon_z(1)=1;
CRC-5  epsilon_z kills the relation and boundary identifications;
CRC-6  its column values are the multiplier-weighted Roy jets;
CRC-7  finite Smith and infinite Gram data are computed on this Phi_N.
                                                               (12.7)
```

`CRC-1`--`CRC-5` construct the certificate.  `CRC-6` inserts analytic
smallness.  `CRC-7` inserts the T4 and T2 ledgers without changing objects.

## 13. What the relation-free one-axis Spencer bridge already proves

`T2-T4-RELATION-FREE-SPENCER-BRIDGE.md` proves the following restricted
pieces of (12.7).

### 13.1 Exact pure matrix

Its equations (2)--(5), lines 28--67, show entry by entry that the pure-Euler
fold has coefficient matrix `Phi_q`.  There is no hidden row or column
permutation.  This supplies a concrete `Phi_N` for the relation-free pure
window.

### 13.2 Mixed-to-pure source transport

Equations (9)--(16), lines 97--161, construct the integral unitriangular
source automorphism `Theta_X` and the explicit Spencer homotopy `H`:

```text
F_mix(b)=F_pure(Theta_X b)+E_U H(b).                 (13.1)
```

Thus the mixed and pure diagrams commute after quotienting by the Euler
differential.  `Theta_X` preserves each finite multiplier-degree window and
has determinant one on each block.  This proves the source part of `CRC-1`
in the restricted model.

### 13.3 Euler endpoint, rather than silent quotienting

Lines 163--173 identify the integral matrix of `E_U` as
`diag(0,1,...,T)`.  Its free constant class and torsion
`direct_sum_(t=2)^T Z/tZ` must be retained.  Hence the restricted bridge does
not falsely claim that the Euler quotient is an integral equivalence.

### 13.4 Constant coordinate

Lines 175--212 prove

```text
Delta V_0(1)=e_(0,0).                               (13.2)
```

This closes `CRC-2` rationally in the relation-free one-axis central-jet
model and fixes the target choice `(J0,d)=(0,0)`.

### 13.5 What is deliberately not proved there

The natural central evaluation `V_0` is not unimodular: at `(A,B)=(0,2)` its
determinant is `6` (lines 221--243).  The source and target changes are also
not archimedean isometries (lines 245--265).  Thus the restricted bridge
does not yet prove the integral and metrized parts of `CRC-7`.

Most importantly, it contains no relation resolution, no transferred
high-bulk contraction, and no returned truncation faces (lines 283--301).

## 14. Exact responsibilities of `C_rel`, `h_infty`, and the four faces

The remaining objects are not interchangeable bookkeeping devices.  Each
has one precise role in extending (12.4)--(12.7).

### 14.1 `C_rel`: make evaluation and the constant class live on the relation quotient

The fixed free resolution `C_rel` must provide:

1. the actual saturated integral target `R_N^sat`, not merely the ambient
   relation-free polynomial lattice;
2. a chain lift of the mixed Roy differential through the relation model;
3. proof that the primitive constant survives as the same class `1` in
   `H_0(C_rel)` and is not multiplied by a relation denominator;
4. proof that evaluation at the selected point kills every relation boundary,
   so (12.2) is a well-defined map on the quotient;
5. the relation endpoint and its exact Smith contribution
   `D_p^L_p`, including nonsplit prime-power extensions.

The existing files prove finite generation, the localized resolution setup,
and the `D_p^L_p` exponent ledger.  They do not give the chain map carrying
the relation-decorated constant class and evaluation functional to the T2
quotient.  In particular, T2 currently has no displayed `C_rel` index.

### 14.2 `h_infty`: prove that no hidden high-bulk class changes `Q_N`

After one structural localization, homological perturbation gives

```text
h_infty=h_0(1+delta h_0)^(-1),
d h_infty+h_infty d=1-pi_infty.                     (14.1)
```

This proves that the infinite high-degree bulk contracts onto the transferred
endpoint.  Its role in CommonRoyCertificate is to justify that deleting the
bulk preserves the adjacent rank-one quotient and its constant class.

The denominators of a chosen localized `h_infty` must not be used to define
`a_N`.  `T4-PRIMITIVE-ADJACENT-MASTER-AUDIT.md`, lines 60--102, correctly
uses `h_infty` only to prove that no unlisted support survives and constructs
the finite integral endpoint in the original bases.  The induced endpoint
projector commutes with `epsilon_z` by the chain augmentation and
forward-closed support argument in `T4-EVALUATED-ENDPOINT-DESCENT.md`.
What remains is the subcritical augmented chain change to the
relation-free/T2 endpoint.

### 14.3 Four faces: restore the finite-window error to the same matrix

For the finite rectangle, the contraction identity acquires

```text
epsilon_T=P_T[d(1-Q_T)h_infty+h_infty(1-Q_T)d]I_T,   (14.2)
```

supported on the lower/upper multiplier and lower/upper jet faces.  These
returned cells are part of the actual endpoint matrix `A_N=[B_N;c_N]`.
They must be mapped, with signs, to explicit rows or quotient classes of
`Phi_q`.

This step must prove all of the following simultaneously:

1. the returned face cells do not alter the primitive constant coordinate;
2. deleting `c_N` on the T4 side deletes exactly `e_(0,0)` on the T2 side;
3. evaluation of each returned column is still a multiplier-weighted Roy-box
   jet, or is bounded by a separately charged endpoint estimate;
4. their Smith factors occur once in `D_fin`;
5. their pullback Gram contribution occurs once in `H_arch`;
6. adding unused Roy columns afterward uses fixed-target monotonicity.

An identity on the infinite window or associated graded cannot prove these
finite-face claims.

## 15. Machine-checkable finite-dimensional prototype

`computations/common_roy_certificate_prototype.py` supplies an exact,
low-memory prototype of (12.4)--(12.6).  It uses a fixed relation-free
one-axis mixed-jet Macaulay matrix.  To make quotient descent nonvacuous, it
duplicates one source column, creating the integral syzygy

```text
(-1,0,...,0,1) in ker(Phi).                         (15.1)
```

The checker proves, with exact integers and rationals:

```text
shape(Phi)                         = 9 x 9,
rank ker(Phi)                      = 1,
rank Phi^(-1)(Z*1)                = 2,
rank Q                            = 1,
a                                 = Delta(A)/Delta(B)=1319,
finite valuations                 = {v_1319(a)=1},
Phi(162,57,37,-114,0,...,0)       = 1319*1,
epsilon_(2,3) o Phi kills ker(Phi),
bar(lambda) of the oriented class = 1319,
covol(Q)^2                        = 30736.            (15.2)
```

The evaluation in (15.2) is genuine polynomial evaluation at `(U,V)=(2,3)`
and has value one on the constant target.  The script recomputes the Smith
determinantal divisors, rather than accepting `1319` as input.

This prototype proves that the CommonRoyCertificate interface is internally
coherent and can be checked by finite integer linear algebra.  It does **not**
claim:

1. that its fixed test polynomial is Waldschmidt's `P_N`;
2. that evaluation at `(2,3)` has Roy smallness;
3. that `C_rel`, `h_infty`, or the four returned faces have been included;
4. that the T2 weighted metric equals the displayed Euclidean prototype
   metric.

Its purpose is to fix the exact data types and commuting identities that the
general theorem must preserve.

## 16. Refined Gate I status

The relation-free one-axis work closes the following part of the assembly:

```text
pure fold = Phi_q entrywise;
mixed fold = pure fold o Theta_X modulo explicit Euler boundary;
polynomial constant -> e_(0,0) rationally;
rank-one quotient/generator/evaluation diagram is finite and checkable.
```

The smallest remaining theorem is now:

> Extend the restricted Spencer square through `C_rel`, the integral finite
> endpoint selected using `h_infty`, and all four returned faces, so that it
> sends the primitive constant to `e_(0,0)`, intertwines the evaluation
> functional, records every Smith defect, and has subcritical pullback Gram
> distortion.

Once this theorem is proved, `a_N`, all `v_q(a_N)`, the infinite quotient
norm, and the Roy evaluation are automatically the objects in one diagram;
Section 7 then closes Gate I formally.  Until then Gate I remains open at a
strictly localized chain/lattice/metric interface, not at the level of its
net exponent.

## 17. Principal relation advance

`CRC-PRINCIPAL-RELATION-EXACT-PROTOTYPE.md` and
`computations/crc_principal_relation_prototype.py` now close the complete
chain/lattice/evaluation diagram for the principal prime `(V)` on one finite
one-axis window.  The finite relation complex

```text
0 -> H_T --times V--> P_T --set V=0--> R_T -> 0
```

is split exact over `Z`; `E_U=U partial_U` preserves it; the relation map is
literally `Phi_rel=rho Phi_free`; the constant `1` is primitive; source
syzygies have rank five; the constant-line preimage has rank six; and the
resulting quotient has rank one with positive generator `a=1`.  Evaluation
at `(U,V)=(2,0)` kills both relation boundaries and all source syzygies.

This proves that `CRC-2`--`CRC-5` can coexist nontrivially with a relation
resolution and the normalized Spencer operator.  The special case uses a
length-one split resolution whose generator is Euler-stable.  For an
arbitrary prime, the remaining replacement is precisely a based free
resolution with saturated `H_0`, a chain evaluation augmentation, the
recursive Spencer lift, the `D_p^L_p` relation endpoint, and all four returned
faces.  Gate I therefore remains open in general, but the `C_rel` gap has
been reduced from an uninstantiated interface to a proved principal-prime
model plus an explicit fifteen-condition generalization boundary.

## 18. Two-generator Koszul advance

`CRC-KOSZUL-REGULAR-SEQUENCE-EXACT-PROTOTYPE.md` and
`computations/crc_koszul_regular_sequence_prototype.py` extend the exact
relation model to the regular sequence `(V,W)` in `Z[U,V,W]`.  On a finite
rectangle the Koszul complex has ranks

```text
C_2 -> C_1 -> C_0 -> H_0
  9      30      24      3.
```

Every nonzero Smith factor of both relation differentials is one.  The
second syzygy `d_2(c)=(Wc,-Vc)` is the full integral kernel of
`d_1(a,b)=Va+Wb`; replacing the minus sign by a plus sign leaves `2VWc` and
fails the chain condition.  Thus the signed relation-face corner contributes
no new finite index in this model.

After adjoining a complete `W`-multiple source face, `ker(Phi_rel)` has rank
13 and the constant-line preimage has rank 14, so the quotient remains rank
one.  The primitive generator is still `a=1`, evaluation at `(2,0,0)` kills
all relation boundaries and source syzygies, and the same adjacent matrices
give `covol(Q)^2=1/74`.

This closes a length-two higher-syzygy test of `CRC-2`--`CRC-5` and shows
that face intersections must be assembled with Koszul signs before local
indices are charged.  It does not prove that the actual four
multiplier/jet faces have unit Smith factors.  Arbitrary prime resolutions
still require a chain evaluation augmentation, recursive Spencer lift,
`h_infty` endpoint selection, full signed four-face complex,
`D_p^L_p` torsion control, and a same-object Gram comparison.

## 19. Arbitrary-rank coordinate Koszul saturation theorem

`CRC-COORDINATE-KOSZUL-SATURATION-THEOREM.md` upgrades the `(V,W)` example
to every coordinate sequence `(V_1,...,V_r)` on its based finite rectangular
lattice.  Each coordinate direction is the split integral complex

```text
0 -> <1,...,V_i^(n_i-1)> --times V_i-->
     <1,...,V_i^n_i> --constant coefficient--> Z -> 0.
```

The full signed rectangle is their tensor product.  It follows integrally,
not merely over `Q`, that all higher homology vanishes, `H_0` is the
saturated constant lattice, and every nonzero Smith factor of every Koszul
differential is one.  Standard alternating signs make every codimension-two
face cancel; unsigned faces already fail `d^2=0` in the smallest cube.

The exact Gate I consequence is only

```text
D_coordinate-Koszul=1.
```

It removes a finite-place charge for a complete coordinate Koszul relation
block.  It does not imply that the CommonRoyCertificate image generator
`a_N` equals one: the independent adjacent row `[2,4,0,...,0]` has image
`2Z` while the relation complex remains saturated.  Nor does it control the
T2 metric, Roy smallness, `h_infty`, or the actual four multiplier/jet
faces.

The exact checker `computations/crc_coordinate_koszul_r3.py` verifies the
`r=3`, `n_i=1` cube: chain ranks `(8,12,6,1)`, differential ranks `(7,5,1)`,
unit nonzero Smith factors, saturated `H_0`, signed face compatibility, and
the separation between relation index one and certificate generator two.
No conclusion is asserted for arbitrary regular sequences or arbitrary
prime resolutions without a separately proved unimodular identification.

## 20. Based integral fixed-prime cancellation interface

`CRC-BASED-INTEGRAL-RELATION-CANCELLATION.md` gives a sufficient interface
for replacing the coordinate Koszul block by a fixed based free resolution.
Its hypotheses require a saturated normal-form target, an integrally exact
finite resolution, strict and forward-closed truncation, a chain evaluation
augmentation, and literally the same based bulk quotient in the two adjacent
presentations.  Under these conditions the common bulk appears as
`Cone(id_N)` and cancels with torsion one; no denominator from a localized
homotopy enters the certificate.

The residual relation endpoint must carry a filtration

```text
0=F_0 subset ... subset F_L_p,
D_p F_i subset F_(i-1).
```

Hence `D_p^L_p` kills it.  When this filtered group maps to the cyclic
constant obstruction `Z/a_N Z`, the exact conclusion is

```text
a_N divides D_0 D_p^L_p.
```

This supplies the fixed-prime finite component of CommonRoyCertificate on
the same `Phi_N` and evaluation augmentation.  It does not supply the T2
metric identification, Roy smallness, or rank one for the actual orbit--jet
map.

The exact prototype
`computations/crc_hilbert_burch_prime_prototype.py` treats the non-coordinate,
non-principal monomial-curve prime

```text
ker(Z[X,Y,Z] -> Z[t]),  (X,Y,Z)=(t^3,t^4,t^5).
```

Its three generators have two Hilbert--Burch syzygies.  At weighted cutoff
18 the checker obtains chain ranks `7 -> 30 -> 40 -> 17`, integral higher
acyclicity, unit nonzero Smith factors, saturated `H_0`, descended evaluation
at `t=2`, and a rank-one miniature CRC quotient.  A separate cyclic
`D_p=2,L_p=3` check has exponent `8`, showing why one structural divisor
cannot replace `D_p^L_p` without split Bocksteins.  No extrapolation to an
arbitrary prime is made: integral monicity, strict truncation, common based
bulk, endpoint filtration length, and the cyclic consumer map all remain
explicit hypotheses.

## 21. Finite-window four-face interface

`CRC-FOUR-FACE-FINITE-WINDOW-INTERFACE.md` connects the based relation
resolution to the exact truncation identity

```text
epsilon_T=P_T[d(1-Q_T)h+h(1-Q_T)d]I_T,
d_T h_T+h_T d_T=1-pi_T-epsilon_T.
```

The FFR-1--FFR-7 hypotheses require an integral based ambient contraction,
primitive rectangular projection, support on exactly the lower/upper
multiplier and lower/upper jet faces, constant/evaluation compatibility,
signed totalization with the BIR relation resolution, one combined endpoint
Smith computation, and the Gram metric on that same matrix.  Under these
hypotheses the common bulk still cancels and

```text
a_T divides D_face D_0 D_p^L_p,
```

with `D_face` charged exactly once through the adjacent matrix
`A_T=[B_T;c_T]`.  The quotient norm is computed from the same rows by

```text
covol(Q_T)^2
 =a_T^2 e^T(A_T A_T^T)^(-1)e.
```

The exact checker `computations/crc_four_face_finite_window_prototype.py`
uses two integral translation channels and a `2 x 2` window.  It produces
two cells on each of the four faces, verifies the escape signs and truncated
homotopy identity, preserves a primitive constant and evaluation
augmentation, and obtains unit face Smith factors.  Its single endpoint
matrix has `rank Q=1`, `a=1`, and both the determinant ratio and minimum-norm
formula give `covol(Q)^2=1/13`.

This closes the abstract returned-face interface, not by itself its
instantiation for the real Roy complex.  The applicability audit below shows
that the actual construction supplies FFR-1alt and closes the rectangular,
signed-support, relation-totalization and finite Smith parts.  Evaluation on
the actual endpoint and the concrete same-metric T2 identification remain
open.

## 22. Applicability to the actual T4 endpoint

`T4-FFR-APPLICABILITY-AUDIT.md` checks FFR-1--FFR-7 against the actual
suppliers in `T4-LOWER-ORDER-SPENCER-LIFT.md`,
`T4-RELATION-REES-DEFECT.md`, and
`T4-PRIMITIVE-ADJACENT-MASTER-AUDIT.md`.

The strict integral-`h_infty` version of FFR-1 is not available.  The actual
finite-place proof uses the sufficient replacement FFR-1alt: localized
homological perturbation proves that no unlisted support survives, while
the original integral bases give forward-closed endpoints `E_A,E_B` and the
same primitive based quotient `N`.  No localized denominator enters the
Smith or determinant-line comparison.

The cited formulas directly close:

```text
FFR-2  based rectangular projection;
FFR-3  signed support on exactly four faces;
FFR-4  constant excluded from the face error (internally to T4);
FFR-5  recursive relation lift and integral forward closure;
FFR-6  one endpoint matrix and one finite Smith charge;
FFR-7  the intrinsic rank-one Schur identity.
```

`T4-EVALUATED-ENDPOINT-DESCENT.md` now supplies the formal evaluation map:
it factors through the saturated relation target, kills relation boundaries,
descends through `ker Phi_T`, and preserves evaluation under the transferred
projector.  It proves `B_raw(N)=o(N^u)` after separately charging multiplier
evaluation, Spencer conversion, Euler Hadamard cost, coefficient height, and
fixed-relation clearing.  The final identity is
`B_eval<=B_raw+H_change`; only the endpoint chain change `U_N` contributing
`H_change` is not constructed.  The remaining gap is therefore:

1. one augmented based endpoint identification `U_N` carrying the T4
   constant, saturated quotient, relation/face cells and Gram form to the raw
   T2/Roy endpoint, with `log ||U_N^(+-1)||=o(N^u)`.

The finite four-face prototype is not used as evidence for these status
assignments.  `computations/ffr_t4_applicability_check.py` only checks that
the cited supplier anchors and open-boundary statements remain present.

## 23. Augmented extension-class reduction of the remaining interface

The remaining `U_N` is now localized by
`T2-T4-AUGMENTED-EXTENSION-BLOCK-REDUCTION.md`.  After the proved
relation-free core transport, stabilize the raw endpoint by the retained
relation/Euler/four-face cells and write

```text
D_N=[P_N C_N;0 R_N].
```

An integral based chain equivalence to `diag(P_N,R_N)` exists if and only if

```text
C_N=P_N X_N+Y_N R_N
```

for integral `X_N,Y_N`, with the additional linear augmentation equation
for the evaluation row.  The shears are unitriangular and contribute at
most

```text
H_ext=2log(1+||X_N||_1)+2log(1+||Y_N||_1)
```

to both the bidirectional coordinate ledger and, up to logarithmic dimension
terms, the pullback Gram ledger.  Therefore Gate I is reduced to emitting
the actual coupling matrix, proving that its augmented integral extension
class vanishes, and finding a solution with `H_ext=o(N^u)`.

This is strictly stronger than the existing Smith bounds.  The exact
checker `computations/t2_t4_augmented_extension_block.py` includes
`P=R=[2], C=[1]`, which has the same diagonal Smith data as the split
presentation but no integral solution.  Gate I remains open until the actual
Roy block passes the extension test.

The general acceptance condition is the controlled-isogeny equation

```text
d_N C_N=P_N X'_N+Y'_N R_N,       d_N | D_fin(N),
```

not integral splitting.  The scalar counterexample is killed by `d_N=2`.
This does not repeat the factor two: `a_N` is still computed and bounded on
the original integral T4 matrix, while the rational shear only transports
the real affine solution set.  Since the target shear fixes `(e,0)`, the
minimum norm on `diag(P_N,R_N)` equals the minimum norm for `P_N`; the
extension contributes only the shear condition number.  The remaining proof
uses the labelled-contraction lemma: a rationally acyclic bounded free
endpoint whose integral homology exponent divides `D_fin` has an integral
homotopy `dh+hd=D_fin id`, so its extension class is automatically killed by
`D_fin`.  The remaining quantitative proof must emit the complete actual
extension block and construct this labelled contraction in the
forward-closed bases with logarithmic height `o(N^u)`.

## 24. Fixed-relation transfer of Roy smallness

`CRC-FIXED-RELATION-ROY-SMALLNESS-TRANSFER.md` closes one analytic part of
CRC-6 which is independent of the missing endpoint equivalence.  Once a
relation prime and a finite polynomial resolution are fixed, every
resolution coefficient `f` satisfies, for a Roy direction `delta_m` with
`||m||<=M`,

```text
|ev(delta_m^r f)| <= C_p (C_p(M+1))^r (r+1)^d.
```

Therefore a Leibniz, conormal, or Hasse--Schmidt returned column of order at
most `K` multiplies the Waldschmidt--Roy small value by at most

```text
exp(O_p(K log(M+1)+K)).
```

For `K<=N^(32/25)`, `M<=N^(33/50)` and `u=27/20`, this is
`exp(o(N^u))`, since `u-32/25=7/100`.  The result applies entrywise to a
fixed finite resolution and its fixed-order coherence blocks.  Constants
may depend on the fixed relation prime, exactly as allowed by the Roy
quantifier order.

This proves the CRC-6 smallness-preservation rule conditional only on the
literal column identification.  It does not prove that the specialized
`144x1164` integer test endpoint is the endpoint for an arbitrary Schanuel
tuple, nor construct the all-window endpoint map.  The remaining CRC-6 gap
is therefore the algebraic statement that every actual returned column is
one of the displayed Leibniz combinations; CRC-7 and Gate I still require
the same-object T2 metric and controlled endpoint equivalence.

## 25. Arbitrary fixed-resolution all-order jet coherence

`T4-ARBITRARY-RESOLUTION-HASSE-PROLONGATION-THEOREM.md` proves the exact
functorial identity

```text
J_k(A)J_k(B)=J_k(AB),
J_k(A)_(r,b)=binom(r,b)delta^(r-b)(A).
```

Hence every fixed finite free relation resolution carries canonical
all-order Roy jet coherence, including every higher syzygy.  Its logarithmic
height is `O_p(k log(M+1)+k)=o(N^u)` on the selected Roy box.  CRC-6 no
longer lacks an arbitrary-resolution coherence formula; it lacks the
all-window integral totalization and saturation which identify these blocks
with the actual endpoint columns.

## 26. Joint-growth correction to the CRC-6 ledger

`T4-JOINT-GROWTH-HEIGHT-LEDGER.md` gives the actual maximum-column bound

```text
||Phi_col||_1 <=(R+1)(B+1)^E 2^((M-1)B)
                  max(1,M+E-2)^R.
```

Its logarithmic exponent is `32/25<u=27/20`; therefore evaluated columns
retain Roy smallness.  However a raw Hadamard determinant would have exponent
`107/25`, and charging every collar cell gives `157/50`.  These are method
barriers, not determinant lower bounds.  They prove that CRC-7 must consume
the based-cancelled primitive quotient and actual T2 leverage, never an
ambient-rank determinant.

## 27. Finite controlled-isogeny realization

`T4-ACTUAL-FINITE-CONTROLLED-ISOGENY.md` constructs explicit source and
target maps on the `144x1164` actual endpoint.  In the constant block the
coupling is already zero, and

```text
T M=D_T2,fin S,
T[M|-E]=[D_T2,fin|-E]diag(S,1).
```

The repeated source block has determinant/inverse denominator `3` and
bounded norms `10/4`.  It induces index `3` on the primitive quotient and
gives finite raw-T2 pullback Gram `96951/779`.  The transverse determinant
`3^18` is not a rank-one finite charge.

This closes the finite raw coefficient-metric realization of CRC-7.  The
all-window weighted/Birkhoff Gram, arbitrary-relation evaluation row and
general coupling `C_N` remain untyped, so the asymptotic
CommonRoyCertificate and Gate I are still open.

## 28. Finite actual evaluation-row realization

`T4-ACTUAL-EVALUATION-ROW-INTERTWINING.md` defines, for a selected
coefficient point and ordinary jet,

```text
lambda[(t,j,r)]=u0^t 1_((j,r)=(j0,r0)).
```

The exact production formula proves columnwise that `lambda Phi_q` is the
corresponding multiplier-weighted Roy-jet value.  On the finite actual
packet, `(u0,j0,r0)=(3,0,0)` gives `lambda(E)=1`; extending by zero over the
nonconstant four-face target kills the complete split extension and the
explicit controlled isogeny satisfies

```text
lambda_T2 T=lambda_actual,       T=I.
```

Thus the finite packet now has map, primitive constant, raw metric and
evaluation row on one comparison diagram.  This is not the asymptotic CRC-6
theorem: arbitrary-relation descent, the all-window coupling, and the
weighted T2 metric remain open.

## 29. Labelwise conormal-content theorem

`T4-CONORMAL-CONTENT-CONTROLLED-ISOGENY.md` generalizes the finite `U_6`
block.  If every actual role packet factors labelwise as

```text
P_actual[:,(lambda,i)]=c_(lambda,i) phi_lambda
```

with nonzero coefficient row `c_lambda`, put
`g_lambda=content(c_lambda)`.  A constructive Bezout completion gives an
integer block `U_lambda` with first row `c_lambda`, determinant
`+-g_lambda`, inverse denominator `g_lambda`, and

```text
||U_lambda||_1
 <=g_lambda(2H_lambda)^(r_lambda-1),
||U_lambda^(-1)||_1
 <=(2H_lambda)^(r_lambda-1).
```

After stabilizing each raw T2 label by zero source directions, the direct
sum `S=direct-sum U_lambda` satisfies `P_T2,stab S=P_actual`.  Its operator
norm is the maximum block norm.  Its inverse has common denominator

```text
G=lcm_lambda g_lambda,
```

whereas its transverse determinant is `product_lambda g_lambda`.  Only the
induced rank-one index

```text
iota=a_actual/a_T2,       iota divides G,
```

enters the CommonRoyCertificate.  The determinant product must not be
charged.  With a supplied target evaluation row and `T=I`, evaluation
compatibility is automatic.  With a supplied T2 Gram, the exact pullback is
`S^T G_T2 S` and the quotient Grams differ by `iota^2`.

For an all-window family the additional quantitative hypothesis is

```text
log lcm(g_lambda)
+max_lambda[log g_lambda
 +(r_lambda-1)log(2H_lambda)]=o(N^u).
```

This theorem removes label count from the norm and finite-charge ledgers.
It does not cover zero coefficient rows, cross-label mixing, nonsplit
coupling `C_N`, or supply the global weighted T2 Gram.  Those remain explicit
CRC applicability conditions rather than consequences of the content
calculation.

## 30. FFR--Hasse joint-window adjacency audit

`T4-FFR-HASSE-ADJACENCY-AUDIT.md` tests the literal based cancellation needed
after all production cutoffs are allowed to grow.  Fixed `B,R` and adjacent
`q` have genuine zero-extension compatibility, but `B` or `R` growth does
not: old columns have nonzero values in new target rows.  The smallest
colour example already has

```text
Phi[(0,1,0),(0,0,0)]=1
```

at `q=0,M=E=1,R=0,B:0->1`.  Hence the existing all-`q` collar is not a
joint-window common subcomplex theorem.

The complete signed four-face incidence matrices are also not displayed in
the actual global label bases.  Their named support does not imply a literal
coordinate direct sum.  A valid CRC cancellation supplier must give the
same differential block in both adjacent complexes with no cross terms (or
a controlled integral transformation to that form), then preserve the
constant, evaluation, cyclic relation consumer and actual weighted T2
metric.  Conditional on that datum, `Cone(id)` has its known norm-one
contraction.  Without it, no bulk cancellation or consumer compatibility is
claimed; CRC-6/7 and Gates G/I remain open at this joint-adjacency interface.

## 31. Joint B/R collar and Roy consumer correction

The actual `Phi` support graph now rules out the standard-coordinate version
of the preceding supplier. A new colour row `(s,B+1,0)` meets every old
column `(s,m,k)`, so its smallest bipartite closure contains the entire old
source. In the eventual joint-growth range `M>=2,B>=1`, increasing `R` has
the same all-source closure. Hence there is no nonzero coordinate common
source block to which the norm-one cone argument can be applied.

The admissible Roy replacement is an emitted controlled elimination. With

```text
Phi_new=[[A,C],[B,D]],
B=Y A,       C=A Z,
```

integral unitriangular shears split off `A` exactly and leave residual
`D-BZ`. The Roy ledger may use this only after proving

```text
log ||Y||+log ||Z||=o(N^u),
```

the same bound for inverse shears, literal constant/evaluation transport,
and pullback of the actual T2 metric. If the factorization holds only after
integers `d_B,d_C`, those denominators require the same-object BIR-7 map and
may be charged once, not once per source column.

This correction concerns the production map. No complete signed four-face
complex or CommonRoyCertificate follows until compatible eliminations are
provided in every chain degree. CRC-6 entrywise smallness is unchanged;
CRC-7 and Gates G/I remain open.

## 32. Actual production Schur decision and height obstruction

The conditional elimination in Section 31 has now been tested on literal
production blocks.  At `(q,M,E,R,B)=(2,2,3,1,1)`, `rank A=14`, while both
the colour-adjacent and jet-adjacent matrices `[A;B]` have rank `18`.
Consequently `B=YA` fails over `Q`; this is stronger than a denominator or
height failure.  Synchronously adding a mode or Euler-order column gives an
integral `C=AZ`, but cannot repair the failed row containment.

Exact HNF calculation on a saturated sample gives least common denominators
`6` and `24`.  Since the same actual finite constant consumer has exponent
`3`, these factors cannot be inserted into the Roy finite ledger without a
new same-object BIR-7 identification.

The general exponential-polynomial recurrences do yield integral shears
after `B,R>=ME-1`, with exact row norms

```text
prod_(m<M)(1+2^m)^E-1,       (M!)^E-1.
```

For the Roy scaling, `ME~N^(97/50)` exceeds both available target cutoffs,
and the two logarithmic shear costs are supercritical relative to
`u=27/20`.  Hence Section 31's conditional Schur supplier is not available
on the actual all-window family.  No finite-place or archimedean term may be
claimed from it.  The exact ranks, Smith lists, minimum denominators,
constant/evaluation transport and recurrence identities are recorded in
`T4-ACTUAL-PRODUCTION-SCHUR-EQUATION-AUDIT.md` and its checker.  Gate I
remains open.
