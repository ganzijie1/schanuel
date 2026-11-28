# Adaptive Plucker charts and adelic T4 closure

Date: 2026-11-28

## 0. Verdict

The use of one *prescribed* set of `r` production/Hasse rows is not a
logical requirement of a rank-`r` product formula, and for the selected-prime
derivative-conormal route it is no longer an open rank gate.  The proved
selected-level Krylov theorem gives a predeclared packet `Gamma_N` whose
restriction to the Roy-short span has rank much larger than the active
`r=N^(3/5+o(1))`.  Hence one may choose actual Roy-small columns and then a
row-labelled set `I` with `det Gamma_I!=0`.

There are two important qualifications.

There are two different determinant mechanisms, and they must not be mixed.

1. For an unlabelled primitive Plucker line, the same coordinate chart need
   not be locally primitive at every finite place; local unit charts may
   vary while the rational exterior section stays fixed.
2. The selected-prime gain is *labelled*.  For
   `Gamma_I=M_I Beta_I`, every chosen row contributes its declared
   `p^(T-h)`.  Taking the gcd of all maximal minors discards these factors.
   This route must retain one and the same row-labelled `I` at all places.
   The intrinsic boundary quotient bundle already does so.

Consequently `FixedRowsRestrictedRoyRank` can be deleted from the active
selected-prime route.  Its replacement is not another rank theorem.  The
new exact gate is `LabelCompatibleCleanAnalyticOwnership`: bound the
normalized determinant `Beta_I=L_I+R_I` through the Roy-analytic clean part,
or control the boundary polynomials `E_h` on the same selected columns and
the same quotient metric.  Existing results construct the correct adelic
bundle but do not provide this Archimedean estimate.

```text
PRESCRIBED_ROWS_LOGICALLY_REQUIRED_BY_PRODUCT_FORMULA: NO
ADAPTIVE_LABEL_SET_CAN_BE_FIXED_GLOBALLY_AFTER_SELECTION: YES
SAME_PLUCKER_COORDINATE_MUST_BE_LOCAL_UNIT_AT_ALL_PLACES: NO
SAME_RATIONAL_EXTERIOR_SECTION_AT_ALL_PLACES: YES
ADAPTIVE_DERIVATIVE_CONORMAL_RANK_ON_SHORT_SPACE: PROVED
ROW_LABELLED_SELECTED_PRIME_FACTORIZATION: PROVED
SAME_I_BOUNDARY_ADELIC_BUNDLE: CONSTRUCTED
FULL_PACKET_SMITH_GCD_RETAINS_SELECTED_PRIMES: FALSE
FIXED_ROW_RANK_GATE_ON_SELECTED_PRIME_ROUTE: DELETED
LABEL_COMPATIBLE_CLEAN_ANALYTIC_OWNERSHIP: OPEN
BOUNDARY_E_H_ANALYTIC_ESTIMATE: OPEN
SCHANUEL_PROVED: FALSE
```

## 1. The complete determinant-line diagram

Let `Lambda` and `Y` be free integral lattices and let

```text
Phi:Lambda -> Y                                      (1.1)
```

be one literal relation/conormal/four-face T4 map.  Let `W subset Lambda`
be a primitive rank-`r` lattice with oriented primitive generator

```text
omega=w_1 wedge ... wedge w_r in det W.              (1.2)
```

At the distinguished complex place suppose a labelled comparison, fixed
before choosing the `w_j`, is given by

```text
j_infty:Y_C -> C^D,
E|W=j_infty Phi|W.                                   (1.3)
```

Here `E` is the complete raw Roy observation packet.  The typed diagram is

```text
 det W  -- wedge^r Phi -->  wedge^r Y_Q
   |                              |
   | wedge^r E                    | wedge^r j_infty
   v                              v
 wedge^r C^D  ==============>  wedge^r C^D.          (1.4)
```

Put

```text
s_raw=(wedge^r Phi)(omega),
M=sat_Y(Phi(W)),
s_raw=a s_prim,       a=[M:Phi(W)]>=1,               (1.5)
```

where `s_prim` is the primitive generator of `det M`.  If `E|W` has rank
`r`, (1.3) implies `s_raw!=0`; hence `s_prim` is one nonzero rational
section at every place.  Primitive division improves, rather than weakens,
the distinguished-place estimate:

```text
||wedge^r j_infty(s_prim)||
 =||wedge^r E(omega)||/a
 <=||wedge^r E(omega)||.                             (1.6)
```

If all `D r` entries of the Roy matrix on the selected columns are at most
`eta`, Cauchy--Binet and Hadamard give

```text
||wedge^r E(omega)||_2^2
 =sum_(|I|=r)|det E_I(w_1,...,w_r)|^2,
||wedge^r E(omega)||_2
 <=sqrt(binomial(D,r)) r^(r/2) eta^r.                (1.7)
```

Thus a coordinate minor is not required for the analytic estimate.  It is
only a chart witnessing that the exterior is nonzero.  When `D` is a power
of `N`, the complete chart entropy in (1.7) is `O(r log N)`, which has power
`3/5` on the active CommonRoy schedule and is negligible against the gain
of power `39/20`.

The product-formula object is the line `det M_Q` with section `s_prim`, not
one complex determinant chosen in isolation.  Its local lattices and metrics
must be induced from the same `Phi`, and all comparison indices must be
charged once.

## 2. What an adaptive coordinate set does

Let `J` be the finite label set of the packet and suppose

```text
rank(E|W)=r.                                          (2.1)
```

Then some `I subset J`, `|I|=r`, satisfies

```text
det E_I(w_1,...,w_r)!=0.                              (2.2)
```

Choosing `I` after the `w_j` is non-circular provided all of the following
were fixed before the choice:

1. the finite label universe `J`;
2. the integral endpoint map and quotient attached to every label;
3. the local lattices and Archimedean metric for every allowed `I`;
4. one uniform height/contact bound valid for every allowed `I`.

After (2.2), `I` is just combinatorial data.  The same labels can be base
changed to `Q_v` for every `v`; no Galois or product-formula principle
requires `I` to have been selected before the auxiliary polynomials.

What is circular is to select `I` first by (2.2) and then manufacture a
metric, quotient, or T4 chain map whose condition number depends on that
minor.  The rank-one inverse lower bound in
`T4-SAME-OBJECT-ADAPTIVE-COEFFICIENT-HALO-AUDIT.md` applies immediately to
such a post-selected interpolation.

### 2.1 The current derivative-conormal packet already supplies the rank

This is stronger than the abstract observation above.  Let `Gamma_N` be the
selected-level derivative-conormal stack using `B+1` selected prime levels
and `A+1` derivatives.  The selected-level theorem proves full ambient rank

```text
rank Gamma_N=(A+1)(B+1)=:n_N.                        (2.3)
```

Restriction first to the origin kernel and then to the simultaneous
Roy-short span gives the proved lower bound

```text
rank(Gamma_N|S_short)>=n_N-T_N-C_short,N.            (2.4)
```

On the active CommonRoy schedule,

```text
n_N=N^(9/5+o(1)),
T_N=N^(27/20+o(1)),
C_short,N=N^(17/10+o(1)).                            (2.5)
```

Both subtracted terms are `o(n_N)`.  Therefore

```text
rank(Gamma_N|S_short)=N^(9/5+o(1))
                    >>r_N=N^(3/5+o(1)).              (2.6)
```

Because `S_short` is spanned by actual simultaneous Roy-small integral
points, one can select `r_N` of those points with independent `Gamma_N`
images.  Row rank then selects one labelled `I_N`, `|I_N|=r_N`, with

```text
det Gamma_(I_N)(P_1,...,P_r)!=0.                     (2.7)
```

Primitive division of the selected source exterior preserves its analytic
upper bound and nonvanishing.  It also preserves the declared row factors:
each derivative-conormal row is divisible by `p^(T-h)` on the entire
saturated origin lattice, not merely on the initially chosen columns.  Thus
no genericity assumption and no fixed-row transversality theorem is needed
for (2.7).

For a row labelled `(p,h)`, the exact quotient identity gives

```text
Gamma_(p,h)=p^(T-h) Beta_(p,h).
```

Consequently the already selected minor satisfies

```text
det Gamma_I=
  [product_((p,h) in I) p^(T-h)] det Beta_I.         (2.8)
```

This is an equality on one row-labelled rational section.  The intrinsic
boundary quotient construction supplies its local lattices at every finite
place and a predeclared Euclidean quotient metric at infinity.  Hence the
typing, finite ownership, and global reuse of `I` are closed.  The estimate
of the infinite norm is not.

## 3. One section, but different local Plucker charts

Let a full-rank integral matrix `M` represent `Phi|W`, and let `p_I` be its
maximal minors.  Put

```text
Delta=gcd_I p_I.                                      (3.1)
```

The coordinates `p_I/Delta` are the primitive Plucker coordinates of
`s_prim`.  At every prime `p`,

```text
max_I |p_I/Delta|_p=1,                               (3.2)
```

but the maximizing `I` can depend on `p`.  Equation (3.2) is precisely why
primitive Plucker normalization incorporates all finite content without
choosing a universal chart.

The smallest rank-two example is

```text
M=[[1,0],
   [0,2],
   [0,3]].                                           (3.3)
```

Its maximal minors are `(2,3,0)` and `Delta=1`.  At `p=2` only the chart
with minor `3` is a unit; at `p=3` only the chart with minor `2` is a unit.
There is no nonzero chart which is primitive at both primes, although the
global exterior is primitive and has local norm one everywhere.

Therefore the phrase "use the same `I` at all places" has two meanings in
an *unlabelled* primitive-Plucker argument:

```text
same labelled coordinate projection exists at every place:       valid;
same coordinate realizes the primitive local lattice everywhere: false.
```

The first is enough to write a scalar coordinate product formula, but it may
pay the extra divisor `p_I/Delta`.  The coordinate-free determinant line is
the appropriate object for an unlabelled once-paid contact program.

It is **not** an allowed replacement for (2.8).  A minimal labelled model is

```text
Gamma=[[5,0],
       [0,7],
       [11,11]].                                     (3.4)
```

The three maximal minors are `35,55,-77`.  Each is divisible by the product
of the two primes labelling its rows, but their gcd is one.  Thus primitive
normalization of the complete rectangular packet loses every selected
prime.  This is exactly the phenomenon proved on the actual
derivative-conormal packet in
`T4-DERIVATIVE-CONORMAL-EXTERIOR-CONTENT-AUDIT.md`.

For the selected-prime route, the correct rule is therefore:

```text
select one nonzero I;
retain that same row-labelled I and its diagonal M_I at every place;
allow only the internal Plucker charts of its boundary quotient to vary
locally.                                                (3.5)
```

The local variation in the last line occurs inside the fixed rational space
`Y_I^bd`; it does not replace `I` or erase its prime labels.

## 4. The exact remaining analytic obstruction

For the selected `I`, the normalized packet has the exact split

```text
Beta_I=L_I+R_I.                                      (4.1)
```

Row `(p,h)` has

```text
Q_(P,h,T)(X)=J_(<h)A_h(X)+X^h E_h(X),               (4.2)
```

where `L_I` is built from Taylor coefficients of the genuine analytic
quotient `A_h` and `R_I` is built from the boundary polynomials
`p^h E_h(p)`.  Thus `L_I` is analytically typed, but a subcritical norm bound
for the required labelled exterior still has to be proved.  The `R_I` term
sees the truncated-logarithm boundary and is not currently Roy-small.

Put

```text
C_I=im L_I,
Z_I:Q^r -> Q^d,       ker Z_I=C_I,
theta_I=Z_I Beta_I=Z_I R_I.                         (4.3)
```

The existing quotient-bundle theorem constructs on this exact rational
space:

* the finite local lattices retaining the labelled diagonal `M_I`;
* the exact tropical Plucker local lengths `e_(I,p)`;
* the fixed Euclidean quotient metric;
* rank `d=r-rank C_I` of the same boundary section.

The missing inequality is

```text
log ||wedge^d theta_I(P_1,...,P_d)||_quot
 + all packet/transition/clearing losses
 < sum_p e_(I,p) log p.                              (4.4)
```

No current theorem bounds the left side through Roy smallness.  This is now
the only obstruction between the proved adaptive labelled minor and its
adelic product-formula use.

### 4.1 Why the smaller exterior rank changes the capacity question

The old full restricted minor had rank comparable to
`(A+1)(B+1)-T`, while the clean cross-`h` packet has at most `A+1`
independent directions.  That made clean ownership impossible by capacity.
The active multi-auxiliary exterior uses only

```text
r=N^(3/5+o(1)),       A=N^(6/5+o(1)),               (4.5)
```

so `r<A+1`.  The clean packet now has enough *formal capacity*.  This removes
the old dimension no-go, but it is not a rank theorem.

Indeed the general boundary-quotient estimate gives only

```text
d>=max(0,r-(A+1))=0                                 (4.6)
```

at (4.5).  It does not force any useful boundary exterior.  Conversely,
`rank C_I=r` does not bound `Beta_I=L_I+R_I`: the uncontrolled `R_I` lies in
the same target.

### 4.2 A sharper sufficient clean-kernel alternative

There is one exact way to use the new capacity.  On the Roy-short rational
span, the relative clean rank is

```text
rank(L_I|ker R_I)
 =rank([R_I;L_I])-rank(R_I).                         (4.7)
```

If it is at least `r`, and if one can choose a primitive rank-`r` frame
`W_I` in `ker R_I` with only `o(N^u)` coefficient loss, then

```text
Beta_I(W_I)=L_I(W_I),                                (4.8)
```

so the same labelled determinant owns both the prime factors in (2.8) and
the correctly typed clean analytic section.  If that clean section is given
the required subcritical Roy bound, this bypasses (4.4).

For the favourable generic case `rank R_I=r`, condition (4.7) says that
the paired map

```text
(R_I,L_I):S_short -> Q^r direct_sum Q^r             (4.9)
```

has rank `2r`.  Since `2r` still has power `3/5`, the ambient dimensions do
not obstruct it.  However neither paired rank nor a short integral frame in
its exact kernel is proved.  Pure dimension theory is insufficient because
the known codimension of `S_short` has power `17/10`, and ordinary Siegel
bounds can make the kernel coefficients critical.

Thus the minimal alternative theorem is

```text
ShortCleanKernelFrame(N):
  choose one row-labelled I, |I|=r;
  rank(L_I|ker(R_I|S_short))=r;
  emit r primitive simultaneous Roy-small vectors in ker R_I;
  coefficient-combination loss=o(N^u);
  bound the resulting wedge^r L_I by the Roy analytic halo with all
      Taylor/transition costs charged;
  retain the same M_I local lattices and all once-paid clearings.
```

The weaker direct alternative remains `BoundaryRoyAnalyticEstimate`, namely
(4.4).  These are two formulations of the true clean/boundary ownership
gate.  Neither is a proved theorem.

## 5. Proved adaptive-minor theorem and conditional closure

The exact unconditional statement extracted from the current corpus is:

### Theorem (Adaptive labelled derivative-conormal minor)

At the CommonRoy scales and for `r=N^(3/5+o(1))`, there exist actual
simultaneous Roy-small integral polynomials `P_1,...,P_r` and one row-labelled
set `I`, `|I|=r`, such that

```text
det Gamma_I(P_1,...,P_r)!=0,
det Gamma_I=[product_((p,h) in I)p^(T-h)] det Beta_I. (5.1)
```

The same `I` defines the rational boundary quotient, all finite local
lattices, and the fixed quotient metric.  This theorem follows from
(2.3)--(2.8) and the already proved quotient-bundle construction.  It does
not assert an upper bound for `det Beta_I` or for `theta_I`.

Conditional on either `ShortCleanKernelFrame` or
`BoundaryRoyAnalyticEstimate` with a strict ledger, (5.1) becomes one
same-section product-formula contradiction.  That conditional implication
is formal; the analytic premise is the new mathematics and remains open.

## 6. Consequence for the active frontier

For the selected-prime derivative-conormal branch, the old pair of
obligations

```text
FixedRowsRestrictedRoyRank
+ survival of that fixed minor through T4
```

is replaced by the already proved statement

```text
AdaptiveLabelledGammaMinor:
  choose P_1,...,P_r in the actual simultaneous Roy body and one I;
  det Gamma_I!=0;
  Gamma_I=M_I Beta_I on the same labelled rational section;
  use the already constructed local lattices and quotient metric.   (6.1)
```

This is a real simplification of the logical graph.  It uses the selected
prime packet `Gamma`, not the full raw Roy observation packet from Section 1.
No common integral T4 attachment for every raw Roy node/jet label is asserted
or needed for (6.1).  Conversely, the coordinate-free primitive exterior of
the full raw packet cannot replace (6.1), because it erases the labelled
prime factors as in (3.4).

Accordingly the active route should record:

```text
fixed prescribed-row rank gate: deleted;
adaptive labelled Gamma minor on S_short: proved;
same-I prime factorization and boundary adelic bundle: proved;
ShortCleanKernelFrame: open;
BoundaryRoyAnalyticEstimate for theta_I=Z_I R_I: open.
```

The last two open statements are alternatives.  The first tries to select a
short frame on which the boundary vanishes and the clean paired map has full
rank; the second estimates the actual boundary exterior directly.  The mere
capacity inequality `r<A+1` proves neither.

No Schanuel conclusion follows from this reorganization alone.

## 7. Reproduction

Run:

```powershell
python computations/check_t4_adaptive_plucker_chart_adelic_closure.py
```

The checker verifies Cauchy--Binet on a nontrivial rectangular packet,
factorization/rank descent, primitive Plucker normalization, the absence of
one finite-unit chart in (3.3), loss of labelled primes under full-packet
gcd, the relative paired-rank identity (4.7), and the active rank/capacity
ledger.  It also checks the theorem and open-status contract in this report.
