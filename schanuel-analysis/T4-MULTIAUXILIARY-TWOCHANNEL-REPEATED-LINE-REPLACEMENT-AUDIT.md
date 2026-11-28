# Multi-auxiliary two-channel replacement audit

Date: 2026-11-28

## 0. Verdict

Distinct Waldschmidt--Roy auxiliary polynomials repair the analytic rank-one
defect: the existing affine-fibre theorem supplies many independent integral
polynomials in one Roy body, and the raw Roy sampling map has a nonzero
adaptive top exterior on any selected independent frame.

They do **not**, under the presently proved theorems, replace the single-`P`
derivative orbit in the selected-prime two-channel construction.  The
derivative orbit supplies two special facts not contained in raw
multi-auxiliary independence:

```text
deep half:   P,DP,...,D^(r-1)P lie in Lambda_(T+r),
clean half:  D^rP,...,D^(2r-1)P span the adjacent clean quotient,       (0.1)
```

and the prescribed clean/boundary Hasse blocks are simultaneously full rank
at one selected prime.  A general Roy-small frame can lie entirely in the
deep filtration, and raw injectivity only gives some adaptive analytic row
minor, not the fixed two-channel labels.

There is nevertheless an exact conditional positive theorem.  Suppose a
multi-auxiliary frame emits a factorial-cleared two-channel matrix

```text
A_Z=[B_hp X; 0 A_cl] in Mat_(2r)(Z),
p does not divide det A_Z.                            (0.2)
```

Restoring the two monomial powers gives

```text
A_fin=diag(M_T(p),M_(T-r)(p)) A_Z.                    (0.3)
```

Then, independently of whether the columns are derivatives of one `P` or
distinct `P_i`,

```text
v_p(det A_fin)=rT+r(T-r)=2rT-r^2.                    (0.4)
```

Every integral full-rank `A_fin` enters the actual repeated `B=5` T2 lines:
its weighted Gram is `q_* A_fin^t A_fin`, and the bottom return is
`delta_* A_fin`.  Thus the finite-depth and repeated-line parts are
functorial in the frame matrix.  The obstruction is entirely upstream:
constructing (0.2) from independently Roy-small columns on the prescribed
labels, and downstream: lifting those labels through the ambient T4 complex
while retaining the same analytic determinant section.

```text
RAW MULTIAUXILIARY INDEPENDENT ROY-SMALL FRAME:       PROVED
RAW ADAPTIVE ROY-SMALL TOP EXTERIOR:                 PROVED
DEEP/CLEAN FILTERED SPLITTING FOR THAT FRAME:         NOT PROVED
PRESCRIBED TWO-CHANNEL HASSE MINOR:                  NOT PROVED
COMMON SELECTED PRIME WITH p-UNIT FRAME DETERMINANT: NOT PROVED
CONDITIONAL A_fin DEPTH 2rT-r^2:                     PROVED
CONDITIONAL ACTUAL REPEATED-T2-LINE CONSUMER:        PROVED
SAME-LABEL AMBIENT T4 CHAIN MAP:                     OPEN
SAME-SECTION ROY ANALYTIC OWNER:                     OPEN
DIRECT REPLACEMENT FROM EXISTING THEOREMS:           FALSE
SCHANUEL PROVED:                                     FALSE
```

## 1. What the multi-auxiliary theorem actually gives

Let `F_Z` be the common coefficient lattice and `S_short` the rational span
of the affine-fibre differences.  The established bound is

```text
dim S_short
 >=N^(9/5+o(1))-O(N^(17/10+o(1))).                  (1.1)
```

Every vector in a displayed independent family satisfies all declared Roy
small-value bounds individually.  If `E_Roy` is the complete raw analytic
sampling map, the exponential-polynomial Chebyshev theorem makes `E_Roy`
injective.  Hence for independent `P_1,...,P_s`,

```text
Lambda^s E_Roy(P_1 wedge ... wedge P_s) !=0.         (1.2)
```

Some row minor `I=I(P_1,...,P_s)` is nonzero and has the expected Hadamard
smallness.  The row set is adaptive.  Equations (1.1)--(1.2) contain no
claim about the fixed coefficient-Hasse rows defining `A_fin`.

The operator-Vandermonde block in
`RESTRICTED-MULTIAUXILIARY-ROY-SURVIVAL-AUDIT.md` strengthens raw rational
survival and gives a subcritical inverse on one coefficient-jet block.  It
still stops before the relation/conormal/four-face quotient and does not
identify its rows with the prescribed clean/boundary Hasse labels.

## 2. First sharp no-go: clean quotient is not forced

Write

```text
Lambda_(T+r) subset Lambda_T,
dim Lambda_T/Lambda_(T+r)=r.                         (2.1)
```

To replace the derivative orbit, a multi-auxiliary frame must contain `r`
clean columns whose classes form a basis of this quotient.  Raw independent
Roy-small columns do not imply this.

If a subspace `S` has codimension `C` in `Lambda_T`, dimension theory gives

```text
dim image(S -> Lambda_T/Lambda_(T+r)) >=max(0,r-C).  (2.2)
```

This is sharp.  Since the proved short-space exceptional codimension has
exponent `17/10`, while `r` has exponent at most `33/50`, one has `C>>r`.
The current theorem is therefore compatible with

```text
S_short subset Lambda_(T+r),                         (2.3)
```

in which case the clean channel has rank zero although `S_short` contains
arbitrarily many independent Roy-small columns.  This does not assert that
the actual short space has (2.3); it proves that the existing dimension and
injectivity statements cannot exclude it.

The single-`P` orbit avoids this no-go by exact-order structure: successive
derivatives move a known column through adjacent filtration grades.  An
arbitrary collection of distinct columns has no analogous transition law.

## 3. Second sharp no-go: adaptive rows are not prescribed rows

Let `E:F -> C^D` be injective and let `X` be a rank-`2r` frame.  Then `EX`
has some nonzero `2r`-row minor.  For a fixed prescribed projection
`H:C^D -> C^(2r)`, however,

```text
rank(H E X)                                           (3.1)
```

can be zero.  Take `E=I_D`, let `H` select the first `2r` coordinates, and
put the columns of `X` in the last `2r` coordinates.  The adaptive last-row
minor is the identity while the prescribed minor vanishes.

This countermodel respects every formal conclusion used by the raw
multi-auxiliary exterior theorem: independent columns, injective sampling,
and nonzero adaptive exterior.  Therefore no argument using only those
conclusions can prove the fixed clean/boundary Hasse rank.

Changing rows after seeing the frame is not harmless.  The selected-prime
depth in (0.4), the T4 conormal roles, and the repeated-line labels belong to
the prescribed rows.  An arbitrary row minor has no owner for those finite
factors or chain labels.

## 4. Conditional preservation of the finite owner

For a length-`r` Hasse jet at `p`, multiplication by `X^a` has matrix

```text
M_a(p)[k,j]=binom(a,k-j)p^(a-k+j),   j<=k,
det M_a(p)=p^(ar).                                  (4.1)
```

Assume (0.2).  Taking determinants in (0.3) gives

```text
det A_fin
 =p^(rT+r(T-r)) det A_Z.                            (4.2)
```

The `p`-unit hypothesis is essential.  It yields the equality (0.4), not
merely a lower bound.  Thus a multi-auxiliary replacement does not alter the
finite-depth formula once it supplies the same labelled two-channel frame.

A common selected prime is another genuine field of the missing theorem.
Separate nonzero minors for different auxiliary columns do not automatically
give one prime in the required interval at which both channel determinants
are units.  One needs a height bound for their common determinant or a
prime-avoidance statement compatible with the relation key.

## 5. Conditional preservation of the repeated T2 consumer

Let `C=A_fin`.  The repeated actual-T2-line construction is functorial for
every integral `2r` by `2r` matrix:

```text
S_C(z_j)=3 sum_k C[k,j] ad_k,
T_C(z_j)=  sum_k C[k,j] p_*,k,
(direct_sum L_*^sat) S_C=T_C(3I).                    (5.1)
```

With the actual orthogonal line metric and bottom covector,

```text
T_C^t G_T2 T_C=q_* C^t C,
B_*T_C=delta_* C,                                   (5.2)

det(q_* C^t C)=q_*^(2r) det(C)^2,
det(delta_* C)=delta_*^(2r) det(C).                  (5.3)
```

Hence no determinant is lost at the repeated-line endpoint.  This positive
statement is stronger than an abstract rank match and does not use a scalar
fold.

It also shows what multi-auxiliary input cannot fix.  The metric in (5.2)
measures the prescribed finite frame `C`; raw Roy smallness bounds an
adaptive analytic minor of `E_Roy X`.  They are different Pluecker
coordinates unless a based comparison identifies them on one determinant
section with subcritical height.

## 6. Same-label T4 boundary

The existing ambient T4 complex has fixed relation, conormal-syzygy and
four-face labels.  A replacement frame must emit maps `J_i` in every degree,
not only a degree-zero full-rank matrix:

```text
d J_i=J_(i-1)d,
J_0|frame=A_Z,
labels(J_i)=(p,k,clean/boundary,role).               (6.1)
```

The old conormal endpoint does not contain all precision-`L` coefficient
rows even for the derivative orbit.  Distinct auxiliary polynomials do not
repair that row-span obstruction.  They increase the source exterior rank;
they do not manufacture the missing higher-degree chain lifts.

Thus the same-label T4 interface remains open verbatim.  An adaptive Roy row
selection cannot be substituted into (6.1) after exteriorization because it
mixes the very labels that own (0.4).

## 7. Minimal new theorem

The smallest theorem that makes the replacement legal is the following.

```text
PrescribedTwoChannelMultiAuxiliaryRoyFrame(N,p,r):
  common_body:
    choose deep P_1,...,P_r and clean Q_1,...,Q_r in one Waldschmidt--Roy
    body, all 2r columns independent and individually Roy-small;
  filtered_position:
    P_i lie in Lambda_(T+r), while the Q_i classes have rank r in
    Lambda_T/Lambda_(T+r);
  prescribed_rows:
    the literal boundary Hasse matrix on P_i and clean Hasse matrix on Q_i
    form A_Z=[B_hp X;0 A_cl] in the declared labels;
  common_prime:
    one selected prime satisfies p does not divide det A_Z and all clearing,
    relation and saturation exclusions;
  finite_owner:
    A_fin=diag(M_T(p),M_(T-r)(p))A_Z and
    v_p(det A_fin)=2rT-r^2;
  analytic_owner:
    a fixed Roy row determinant on the same primitive source exterior is
    nonzero and Roy-small, with a based Pluecker transition to det A_fin of
    total logarithmic cost o(r N^u);
  t4_chain:
    same-label maps J_0,...,J_3 satisfy (6.1), including every Smith index;
  repeated_t2:
    the chain maps to the actual repeated T2 lines as in (5.1), and the
    Roy/T2 metric comparison is charged once;
  adelic_return:
    finite depth, factorials, source saturation, T4 return and bottom
    delta_* have one common determinant-line owner and leave positive gain.
```

The genuinely new clauses are `filtered_position`, `prescribed_rows`, and
`analytic_owner`.  Raw multi-auxiliary supply proves `common_body`; equations
(4.1)--(5.3) prove the formal consequences of `finite_owner` and
`repeated_t2`.  No currently proved theorem supplies the three new clauses.

This theorem is not stronger than necessary.  Removing `filtered_position`
admits the counterexample in Section 2; removing `prescribed_rows` admits the
counterexample in Section 3; removing `analytic_owner` merely places the
already known finite matrix on an actual T2 line without connecting it to
Roy smallness.

## 8. Decision

Multi-auxiliary frames remain the best route to a genuinely independent
Roy-small top exterior.  They cannot currently replace the derivative orbit
as the finite/T4 frame.  The efficient strategy is therefore hybrid:

```text
use multi-auxiliary columns for analytic exterior rank,
retain the derivative-orbit two-channel frame for finite labelled depth,
prove one bounded Pluecker transition between the two determinant sections.
                                                               (8.1)
```

This hybrid still requires `analytic_owner`, but avoids asking a generic
short frame to reproduce the derivative filtration automatically.  A full
replacement becomes preferable only if
`PrescribedTwoChannelMultiAuxiliaryRoyFrame` can be proved by a constrained
affine-fibre selection theorem.

## 9. Reproduction

Run:

```powershell
python computations/check_t4_multiauxiliary_twochannel_repeated_line_replacement.py
```

The checker verifies the two sharp countermodels, the exact conditional
depth `2rT-r^2`, and the determinant/Gram/bottom formulas for an arbitrary
integral full-rank frame.
