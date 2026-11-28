# CDR, AAC, H_p, and fixed-resolution integration into the Schanuel assembly

Date: 2026-11-28

## 0. Verdict

The latest four advances occupy different typed gates and cannot be
substituted for one another:

```text
CDR recurrence / constrained energy
    -> real half-quadratic certificate height;

IJCS or all-rank Schur--HN slope
    -> integral affine rounding height;

H_p confluent Fermat-quotient rank
    -> high-prime part of filtered finite carry;

fixed global relation resolution + Hasse prolongation
    -> arbitrary-relation integral complex with fixed support and height.
```

The first two would close the height of one endpoint-one Hermite--Pade
supplier.  The third advances `FC`.  The fourth advances the relation side of
`UAR`.  None identifies the constructed rows with the permitted production
labels or with the raw Roy-small rows.

Hence the unconditional status remains:

```text
SUBCRITICAL_ENDPOINT_HEIGHT:                         OPEN
FULL_FILTERED_CARRY_FC:                              OPEN
ACTUAL_TYPED_WEIGHTED_GRAM_GG:                       OPEN
UNIFORM_ACTUAL_LABELLED_REALIZATION_UAR:              OPEN
ACTUAL_RELATIVE_DROC:                                OPEN
SCHANUEL_PROVED:                                     FALSE
```

## 1. Height package

Let `H_R(s)` be the real confluent discrete-Remez quotient and let
`H_min(s)` be the least endpoint-one integral certificate height.  The exact
rounding theorem gives two sufficient alternatives:

```text
Route H1:
  log H_R(s)=o(s^2),
  -log gamma_s=o(s^2);

Route H2:
  log H_R(s)=o(s^2),
  sup_(0!=Gamma subset Lambda_s^*)
    -(1/rank Gamma)log det Gamma=o(s^2).
```

Either route implies

```text
log H_min(s)=o(s^2).                                 (1.1)
```

The exact Sobolev-kernel recurrence proves positivity of every degree
increment, and the constrained-energy program identifies a plausible source
of cancellation of the quadratic main energy.  It does not yet prove the
upper bound in either route.  Reverse Minkowski proves the implication in
H2, not its all-rank slope hypothesis.

Thus (1.1) is a conditional supplier, not `UAR`: it controls coefficients of
an abstract endpoint fiber but does not place that fiber in the actual
production totalization.

## 2. Finite carry package

For `p>max(m,B)`, the first extra Smith lift has the exact local symbol

```text
H_p=(D^p-E)/p,
D=j exp(y),       H_p=q_p(j)+j y                    (2.1)
```

at a nonzero node.  For fixed `r`, consecutive symbols have rank
`min(c,S_r)`, with a uniform independent width `<B(m-r)`.  This supplies a
positive high-prime range.

The counterexample

```text
(p,m,B,r)=(5,2,2,2),
D^2H_5^2+DH_5^2+4H_5^2=0 mod 5                    (2.2)
```

proves that unrestricted external transversality is false.  The remaining
finite theorem must bound the relative rank defect on the actual frontier,
after quotienting by base and earlier rows, strongly enough to give the
weighted `O(q_b^2)` excess.  Small primes still require their confluent
Smith analysis.  Therefore `FC` is not closed.

## 3. Arbitrary-relation package

For each fixed characteristic-zero relation prime, a fixed global polynomial
free resolution can be cleared over `Z` once and Hasse-prolonged.  This gives:

```text
square-zero at every order;
literal prefix compatibility;
fixed polynomial support padding;
subcritical relation-side coefficient height;
primitive lowest-jet relation augmentation.
```

It removes the former localization factor and its growing support drift.  It
therefore supplies the correct relation-side source for an arbitrary prime.

However the fixed resolution is selected in an abstract polynomial basis.
To become `UAR`, one must construct a based chain map into the permitted
production four-face complex, uniformly in every required window, and prove
that its height and inverse distortion are subcritical.  Rational
quasi-isomorphism or equality of determinant lines is not this based map.

## 4. Relative DROC interface

On the relation resolution the primitive lowest-jet covector is an absolute
cocycle.  On the complete production endpoint, the actual identity remains

```text
M_q z_q=3E_q.                                       (4.1)
```

Therefore the full endpoint cannot use an absolute augmentation.  It needs
the already proved relative elementary extension criterion, compiled into
the actual labels.  The missing row must simultaneously satisfy:

```text
1. relative cocycle incidence on the actual boundary;
2. normalization on the same owner-three endpoint;
3. subcritical expansion in the raw Roy-small halo;
4. uniformity in the relation prime and production window.
```

The fixed global resolution proves none of items 1--4 merely by existing.
It makes their algebraic source uniform and removes one support obstruction.

## 5. Exact conditional implication

The existing conditional total assembly theorem remains authoritative.  A
convenient sufficient strengthening is:

```text
(A) FC on the actual endpoint;
(B) actual based GG on the same endpoint;
(C) a fixed-resolution-to-production based attachment, uniform in every
    relation prime/window, supplying UAR;
(D) an actual relative-DROC row satisfying all four conditions in Section 4.
```

Then the direct scalar branch of the conditional total assembly applies and
the Roy/product-formula contradiction holds for every relation prime.  With
the stated quantifier uniformity, Roy's equivalence implies Schanuel.

This is a conditional implication.  Conditions (A)--(D) are not currently
all proved.  In particular, closing the height package alone does not imply
(C) or (D).

```text
CDR_PLUS_IJCS_IMPLIES_SUBCRITICAL_H3_HEIGHT:          PROVED_CONDITIONALLY
CDR_PLUS_ALL_RANK_SLOPE_IMPLIES_SUBCRITICAL_H3_HEIGHT: PROVED_CONDITIONALLY
HP_FIXED_LAYER_RANK_CLOSES_FULL_FC:                   FALSE
FIXED_RESOLUTION_CLOSES_RELATION_SUPPORT_DRIFT:       PROVED
FIXED_RESOLUTION_IMPLIES_UAR:                         FALSE
FIXED_RESOLUTION_IMPLIES_ACTUAL_DROC:                 FALSE
FC_GG_UAR_ACTUAL_RELATIVE_DROC_IMPLIES_SCHANUEL:      CONDITIONAL
SCHANUEL_PROVED:                                      FALSE
```

## 6. Shortest live research sequence

The shortest sequence compatible with all exact no-go results is:

```text
1. prove one height route H1 or H2;
2. prove the actual-frontier weighted H_p/Smith defect and small-prime carry;
3. construct the based fixed-resolution-to-production attachment;
4. identify its normalized relative row with a subcritical combination of
   raw Roy-small rows;
5. rerun the final Roy quantifiers and product-formula audit.
```

Steps 3--4 remain the decisive logical interfaces.  Improvements to an
abstract height, Smith list, or Gram determinant cannot bypass them.

## 7. Reproduction

Run

```powershell
python computations/check_t4_cdr_aac_hp_schanuel_integration.py
```

The checker verifies the declared marker contracts across the four source
audits and the conditional assembly audit.  It does not assert the open
inequalities.

## 8. Authoritative tail correction: the global AAC premise is false

This section supersedes the research-route status in Sections 0, 1 and 6,
while preserving every stated conditional implication.

The confluent minor-ratio theorem proves

```text
log R_s=(log 2/8)s^4+O(s^3 log s)
```

and consequently

```text
liminf_(even s) -log ell_s/s^2 >= log 2/4.
```

The polynomial comparison between `ell_s` and the IJCS polar minimum, plus
rank-one propagation to hereditary determinants, gives the authoritative
status

```text
IJCS_LITTLE_O_S2:                                    FALSE
EUCLIDEAN_RANK_ONE_LITTLE_O_S2:                      FALSE
ALL_RANK_HEREDITARY_SLOPE_LITTLE_O_S2:               FALSE
GLOBAL_PHASE_BLIND_COVERING_PREMISE:                  FALSE
```

Therefore the lines

```text
CDR_PLUS_IJCS_IMPLIES_SUBCRITICAL_H3_HEIGHT:          PROVED_CONDITIONALLY
CDR_PLUS_ALL_RANK_SLOPE_IMPLIES_SUBCRITICAL_H3_HEIGHT: PROVED_CONDITIONALLY
```

remain logically correct implications, but their common premise is false.
They cannot be used as live suppliers for condition (C) or any Schanuel
assembly gate.

The minor-ratio theorem is a worst-phase covering no-go, not an endpoint
coset no-go.  The replacement is the exact endpoint-anchored,
phase-weighted theta/CVP problem.  For

```text
delta=P c_0=c_0+A^t(AA^t)^(-1)b,
```

one must bound `dist(delta,ker_Z A)` or, equivalently, lower-bound the
grade-one Jacobi-theta coefficient while retaining the dual phases

```text
exp(2 pi i <xi,delta>).
```

Taking absolute values of the dual theta series returns to the disproved
global covering premise.  The anchored phase-weighted estimate remains open.

## 9. Authoritative attachment-height correction

The combined grammar/owner/congruence system remains the exact arithmetic
test.  Under a literal prefix it has collar form

```text
K_(j+1)=[K_j 0; B_j C_j],
C_j y_j=d_j-B_j w_j.                                 (9.1)
```

If the actual residual lattice admits integral sections satisfying

```text
||R_j rho||<=kappa_j||rho||,
```

then

```text
H_(j+1)<=max(H_j,kappa_j(delta_j+beta_jH_j)),        (9.2)
```

with `beta_j=||B_j||` and `delta_j=||d_j||`.  A
subcritical attachment follows from a subcritical cumulative logarithmic
gain in (9.2).  Fixed global resolution supplies the triangular prefix but
not these short integral sections.

This distinction is strict.  The unit-Smith, bounded-entry recurrence

```text
x_0=1,       x_j-2x_(j-1)=1
```

has the unique solution `x_j=2^(j+1)-1`.  It embeds into `D=3I` with a
primitive owner-three certificate and automatic mod-three divisibility.
Thus triangularity, Smith stability and mod-three Hensel solvability do not
control attachment height.

For the existing repaired folded direct-B3 row, an actual source coordinate
gives for every window

```text
max |t_q| >= 36*3^q.                                 (9.3)
```

This rules out a uniform bounded correction.  Since its logarithmic cost is
`q log 3+O(1)`, it can still be subcritical under a schedule
`q=o(N^u)`; (9.3) is therefore a precise cost, not a standalone no-go.  The
folded packet's analytic rank-three defect is separate.

## 10. Authoritative mixed-row analytic window

The mixed production rows have the exact same-object realization

```text
F_(x,y)(z,w)=P(x+z+w,y exp(z+3w)),
partial_z^a partial_w^bF(0,0)=D^aD_3^bP(x,y).       (10.1)
```

Roy smallness supplies only the slice `w=0`.  A new tube theorem with

```text
rho_N=exp(-N^(gamma+o(1)))
```

is elementarily compatible exactly in the range

```text
3/20 <= gamma < 3/4.                                (10.2)
```

The lower endpoint comes from integer nonvanishing
`gamma>=u-t0=3/20`; the upper endpoint comes from transverse Cauchy loss
`gamma<u-t1=3/4`.

Ordinary auxiliary-polynomial reselection can afford only

```text
h<1+t0+t1-2u=1/10,
```

while the required transverse/Euler depth is `t1=3/5`.  Hence ordinary
independent constraint stacking is excluded by the strict `<1/10` versus
`3/5` mismatch.  This does not exclude a same-object mixed `D,D_3` tube
sharing one analytic gain across transverse levels.

## 11. Revised shortest live research sequence

The authoritative live sequence is now

```text
1. combine CDR control of the real endpoint solution with an
   endpoint-anchored phase-weighted theta/CVP bound;
2. prove the actual-frontier weighted H_p/Smith defect and small-prime carry;
3. construct the typed fixed-resolution-to-production attachment and its
   short collar sections with cumulative bound (9.2);
4. supply same-object mixed D,D_3 smallness, for example by a tube theorem
   with 3/20<=gamma<3/4;
5. identify the normalized relative-DROC row with the resulting raw
   Roy-small rows and rerun the final product-formula audit.
```

The exact conditional assembly statement

```text
FC + actual based GG + UAR + actual relative DROC -> Schanuel
```

is unchanged.  Its formerly proposed global-covering height premise is
false, and the replacement suppliers above remain open.

```text
ENDPOINT_ANCHORED_PHASE_WEIGHTED_THETA_CVP:           OPEN
TRIANGULAR_COLLAR_SHORT_SECTION_THEOREM:              OPEN_ON_ACTUAL_ATTACHMENT
MIXED_D_D3_TUBE_WINDOW:                               [3/20,3/4)
ORDINARY_RESELECTION_DEPTH:                           <1/10
REQUIRED_TRANSVERSE_DEPTH:                            3/5
SCHANUEL_PROVED:                                      FALSE
```
