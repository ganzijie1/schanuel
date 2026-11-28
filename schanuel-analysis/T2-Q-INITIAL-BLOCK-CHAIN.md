# The fixed-six-row Q-initial determinant as a finite-state block chain

Date: 2026-11-25

## 1. Exact Hungarian potentials

Put

```text
 f_B(j)=j(2B+1-j),
 g_B(m)=max_(0<=j<=B)(f_B(j)-jm)
       =floor((2B+1-m)^2/4).                          (1)
```

For all ordinary local rows and columns, the Hungarian potentials of the
fixed-six-row raw-mode minor are `f_B(j)` and `-g_B(m)`.  There are only
three boundary corrections:

```text
 row color 0, k-r=1:                    +2;
 row color B, k-r<2:                    -2;
 bulk column (a,h)=(1,0):  -g_B(m) -> -max(g_B(m),2).
                                                            (2)
```

The six rows absent at color zero are exactly `k-r>=2`.  Direct substitution
in the local coefficient formula proves feasibility of (1)--(2).  Away
from (2), equality in the dual inequality is equivalent to

```text
 2(B-j)<=m<=2(B-j)+2.                              (3)
```

Indeed, the successive difference of `f_B(j)-jm` is
`2B+2-2j-m`.  Thus the quotient of the tight graph by local jet indices is
a path: a regular color sees a left even mode, the intervening odd mode,
and a right even mode.  The graph is connected because adjacent colors
share the even mode.  Its many perfect matchings are local path matchings,
not evidence of uncontrolled global cancellation.

## 2. Local selected-mode block

Let `A(j,m)` be the `20 x 10` scalar block at one positive selected mode:
its first eight columns are the two multiplier copies of the four bulk
jets, and its last two columns are the top-jet endpoint differences.  The
entries are exactly those in `computations/t2_a3_antimonge_initial.py`, with
the common monomial `Q^(jm)` removed.

Symbolic fraction-free elimination gives the identity

```text
 det[A(j,m) A(j,n)]
 = j^36 m^3 n^3 (m-n)^14 (m+n)^2
   (m^2+n^2)(m^2-mn+n^2)(m^2+4mn+n^2)
   (2m^2-mn+2n^2) / 2985984.                         (4)
```

This is verified directly, not inferred from bounded ranks; the reproducer
is `computations/t2_local_mode_pair_determinant.py`.  Every factor in (4)
is positive for `j>0` and distinct positive `m,n`.  Therefore a regular
three-mode block

```text
 A(j,e) x_e+A(j,e+1)x_o+A(j,e+2)x_r=0               (5)
```

has a ten-dimensional kernel which is the graph of an invertible transfer
between either even coordinate space and the other two coordinates.  No
sign cancellation can make a regular transfer singular.

## 3. State-dimension ledger

The clean separated-cap ledger below applies for `B>=4`.  The cases
`B=2,3`, where the cap and the central defect overlap, are fixed-size base
cases and can be checked by the same exact local matrices.

Let `X_m` be the mode-column space.  Its dimension is ten when mode `m` is
selected for an endpoint pair, and eight for the three unselected modes

```text
 m=0, B, 2B+1.                                       (6)
```

The top two colors have `14+20=34` rows.  Their exclusive high modes have
dimensions

```text
 dim X_(2B-1)+dim X_(2B)+dim X_(2B+1)=10+10+8=28.
```

Consequently the top cap leaves a four-dimensional relation state in the
shared ten-dimensional space `X_(2B-2)`:

```text
 10+28-34=4.                                         (7)
```

Every ordinary color adds one ten-dimensional odd space and one new
ten-dimensional even space, then imposes twenty equations, so it preserves
the state dimension:

```text
 4+10+10-20=4.                                       (8)
```

At the unique unselected mode `m=B`, one ten-dimensional space in (8) is
replaced by an eight-dimensional space.  Whether `B` is odd (the missing
pair is the unique odd mode) or even (it is a shared even mode), the state
dimension drops exactly once:

```text
 4+8+10-20=2.                                        (9)
```

Subsequent ordinary colors preserve dimension two.  The bottom two colors
have forty rows.  Their exclusive modes `0,1,2,3` have total dimension
`8+10+10+10=38`, and the incoming state supplies the remaining two:

```text
 2+38=40.                                            (10)
```

For `B>=4`, this gives a structural explanation of both the six-row deletion and the
rank `4B-2`: the deletion creates a `4`-state top boundary and the absent
endpoint pair at `m=B` changes `4` to `2` before the bottom closure.

## 4. Exact noncircular residual matrix

The preceding ledger can be made into an exact determinant reduction
without ever inverting the global fixed-six-row minor.

1. Define `S_top(B) subset X_(2B-2)` as the projection of the kernel of the
   explicit `34 x 38` top-cap matrix.  The required top-cap assertions are
   `rank=34`, `dim S_top=4`, and injectivity of this projection.
2. For each regular color, transport the current subspace through relation
   (5).  Formula (4) proves that this relation is a graph, so only a fixed
   `20 x 20` local solve is used.
3. At `m=B`, use the same relation with the eight-column bulk-only block
   `U(j,B)` in place of `A(j,B)`.  The required defect assertion is that the
   transported four-space meets this fixed relation in a two-space.
4. Continue the regular graph transfers.  Let the resulting two-space in
   `X_4` be `S_bot(B)`.
5. Restrict the explicit forty-row bottom-cap map to

```text
 S_bot(B) direct-sum X_0 direct-sum X_1
          direct-sum X_2 direct-sum X_3.             (11)
```

By (10), (11) is a `40 x 40` determinant.  Eliminating the 38 exclusive
columns reduces it further to a `2 x 2` determinant on `S_bot(B)`.

This is the exact remaining matrix.  It has fixed size, but its two input
vectors are the result of a product of local rational transfers, so its
entries still depend on `B`.  Defining these vectors by the inverse of the
original global minor would be circular; defining them by (4)--(5) is not.

`computations/t2_q_initial_state_transfer.py` implements exactly this
construction over `Q`.  It stores only a `10 x 4`, `8 x 2`, or `10 x 2`
subspace basis and uses row-reduced canonical bases after every step.  For
every `4<=B<=22` it verifies

```text
 rank(top cap)=34,
 rank(projected top state)=4,
 rank(after the odd/even central defect)=2,
 det(final 2 x 2 closure) !=0.                        (12)
```

Both parities are implemented separately: for odd `B`, the eight-column
space is the unique odd mode; for even `B`, it is a shared even mode and is
carried once into the next color.  Statement (12) is exact bounded evidence,
not a uniform proof.  The raw rational entries grow quickly even after RREF,
so further progress should identify the induced exterior-power recurrence
rather than extend the table.

The script also removes basis-dependent denominators at the last step.  It
forms the 45 Plucker coordinates of the incoming two-space and of the two
bottom covectors, clears denominators, divides each vector by its integer
content, and pairs the resulting primitive vectors.  The primitive pairing
is nonzero through `B=22` and has one stable sign for `B>=5`.  However, its
45 summands have both signs for every checked `B`; ordinary termwise total
positivity does not yet prove the sign of the sum.

The scalar sequence itself does not satisfy any of the low-order
polynomial-coefficient recurrences that can be determined from this exact
window.  Finite-field full-rank certificates exclude, on `4<=B<=22`, step-one
orders `1,...,6` with respective degree frontiers `8,4,3,2,1,0`; after
separating parity they exclude orders `1,2,3` with degree frontiers `3,1,0`.
These are rigorous finite-window exclusions, not a claim of
non-holonomicity.  See `T2-CLOSURE-RECURRENCE-AUDIT.md` and
`computations/t2_closure_recurrence_audit.py`.

A second tempting shortcut also fails.  Two adjacent raw transfers for the
same `B` have common commutant of dimension one over `Q`, so there is no fixed
simultaneous decomposition into five two-state recurrences in the raw local
coordinates.  An earlier five-quadratic pencil was later found to use mode
differences shifted by two and is invalid as evidence for the actual chain;
see `T2-TWOSTEP-SIGNED-POSITIVITY.md`.  Any smaller recurrence must first be
tied to the raw local solve and then live on the transported Plucker orbit,
not on an unverified common invariant splitting of the full ten-space.

The fixed low-order Plucker-recurrence variant is also excluded.  Modulo
`1000003`, the second compound of a regular transfer is a `45 x 45` matrix.
Its Krylov dimension is 45 for a generic vector and, more importantly, is
also 45 for the actual two-state Plucker vector obtained after the `B=7`
defect and subsequent propagation.  A coordinate wedge happens to have
dimension 13, but the endpoint state does not lie in that exceptional
orbit.  After the first regular step the graph coordinates of the
four-state space are likewise dense.  Hence neither a fixed sparse flag nor
a fixed constant-coefficient recurrence closes the proof.  A successful
recurrence must use a parameter-dependent gauge/cluster chart, or give a
direct sign-reversing involution for the mixed-sign 45-term pairing.

## 5. Exact parameter-dependent graph gauge

There is nevertheless a strong nonconstant gauge.  For `j,m>0`, split the
local block into its first and last ten output rows,

```text
 A(j,m)=[U(j,m); L(j,m)],
 R_j(m)=L(j,m)U(j,m)^(-1).                            (13)
```

Exact symbolic calculation gives

```text
 det U(j,m)=j^8 m^3/2.                               (14)
```

Thus all positive-color, positive-mode local spaces lie in one graph chart.
More importantly,

```text
 R_j(m)=diag(m^rho) diag(j^alpha) C
        diag(j^(-beta)) diag(m^(-gamma)),             (15)
```

where `C=R_1(1)` is a fixed rational matrix and

```text
 rho   =(2,2,3,3,3,3,4,4,4,4),
 gamma =(0,0,0,0,1,1,1,1,2,2),
 alpha =(0,-1,3,2,1,0,4,3,2,1),
 beta  =(0,-1,-2,-3,1,0,-1,-2,2,1).                 (16)
```

Every nonzero entry of `R_j(m)` is therefore one monomial in `j,m` times a
fixed rational number.  `computations/t2_local_graph_gauge.py` verifies
(14)--(16) as symbolic identities.

In the top coordinates `y_m=U(j,m)x_m`, the regular three-mode relation is

```text
 y_e+y_o+y_r=0,
 R_j(e)y_e+R_j(o)y_o+R_j(r)y_r=0,
```

and hence

```text
 y_e=-(R_j(e)-R_j(o))^(-1)
          (R_j(r)-R_j(o))y_r.                        (17)
```

The color diagonals in (15) cancel from the matrix cross-ratio up to
diagonal conjugation.  Thus its core depends only on the consecutive modes
`e,e+1,e+2`.  This is the appropriate parameter-dependent replacement for
the failed common invariant splitting.

The top chart itself has a fixed-size LDU factorization.  Its first eight
bulk columns form a unit-determinant block, and the remaining endpoint
Schur block is

```text
 diag(j^5m^2,j^4m^2)
 [ -2  -1; 17/2  4 ]
 diag(1,(jm)^(-1)).                                  (18)
```

The upper chart has a stronger exact graded-dilation factorization.  Put

```text
 beta_U=(0,-1,-2,-3,1,0,-1,-2,2,1),
 gamma_U=(0,0,0,0,1,1,1,1,2,2),
 w=(0,1,2,3,-1,0,1,2,3,2),
 v=(0,0,0,0,-1,-1,-1,-1,0,-1).
```

Then symbolic entrywise verification gives

```text
 U(j,m)=diag(j^beta_U) diag(m^gamma_U) U(1,1)
        diag(j^w) diag(m^v).                         (18a)
```

Thus the previously observed sparse flag is the image of a genuine weight
decomposition, rather than an accidental zero pattern.  Define

```text
 G_j(m)=diag(j^(-beta))U(j,m),
 S_m=diag(m^gamma_U)U(1,1)diag(m^v).
```

Here `beta=beta_U`, and therefore

```text
 G_j(m)=S_m diag(j^w),
 H_j(m):=G_(j+1)(m)G_j(m)^(-1)
       =S_m diag(((j+1)/j)^w)S_m^(-1).               (18b)
```

For a *fixed shared mode* `m`, every product of the `H_j(m)` telescopes
exactly in the `S_m` basis.  In the original coordinates `H_j(m)` has only
44 nonzero entries, is block lower triangular for the `4+6` coordinate
flag, and its upper block is exactly

```text
 diag(1,(j+1)/j,((j+1)/j)^2,((j+1)/j)^3).            (18c)
```

This telescope must not be overextended to the actual chain.  Its shared
mode changes from `m` to `m-2` as the color advances, so adjacent frames
contribute nontrivial factors `S_(m-2)^(-1)S_m`; these are coupled to the
mode cross-ratio in (17).  Equivalently, if `K_m` denotes the color-free
cross-ratio core and the state is expressed in the right weight coordinates,
one full step has the form

```text
 diag(((j+1)/j)^w) M_m,
 M_m=S_(m-2)^(-1) K_m S_m,                           (18d)
```

up to the harmless choice of whether the incoming mode is indexed by `m`
or `m+2`.  All color dependence is now an explicit graded dilation and all
remaining dynamics is isolated in a mode-only matrix.  This is a genuine
normal form for the recurrence, but not a closed telescope.

The bare frame change still has an exact filtration.  In the coordinate
order

```text
 (0,1,2,3)|(4,5,8)|(6)|(7)|(9),
```

`S_(m-2)^(-1)S_m` is block lower triangular of type `4|3|1|1|1`, has only
40 nonzero entries, and acts as the identity on the first four-dimensional
graded piece.  The `3 x 3` diagonal block has determinant
`(m/(m-2))^2`, the next two scalar blocks are `1`, and the last is
`m/(m-2)`; hence

```text
 det(S_(m-2)^(-1)S_m)=(m/(m-2))^3.                  (18d')
```

This is useful for norm and degree bookkeeping.  It does not survive after
composition with the mode cross-ratio, so it is not by itself an invariant
filtration of the full recurrence.

The six-dimensional diagonal block of `H_j(m)` has strongly connected
components of sizes `4,1,1`.  After ordering coordinates as
`(0,1,2,3)|(4,5,8,9)|(6)|(7)`, the full transition is block lower triangular
of type `4|4|1|1`.  Its block determinants are respectively

```text
 ((j+1)/j)^6, ((j+1)/j)^4,
 (j+1)/j, ((j+1)/j)^2,                               (18e)
```

whose product is `((j+1)/j)^13`.

The cap-generated planes occupy the open graph chart of this flag.  Exact
checks through `B=9` give: the top four-plane projects with rank four to the
four-dimensional quotient and meets the invariant six-space trivially;
the post-defect two-plane projects with rank two and also meets that
six-space trivially.  Both bottom covectors have rank two both on the
six-space restriction and on the quotient coordinates.  Hence the
six-space cannot simply be discarded; it contributes a genuine extension
term to the final pairing.

Nor does the alternating product preserve the coordinate flag: the complete
step `H_j(e)K_e` has 98 nonzero entries and is already dense across every
block except two structural zeros.  A finite-field algebra test makes this
obstruction sharper: the algebra generated by the sampled mode cross-ratio
cores has dimension 52 modulo the test prime, while their common commutant is
only the scalars.  Hence there is no parameter-independent simultaneous
block decomposition hiding behind (18b).  The usable structure is the
graded color dilation plus a genuinely coupled mode dynamics, not an
invariant flag of the whole chain.

Equations (15)--(18e) isolate all color growth in explicit diagonal powers
and reduce the unresolved part to the one-parameter family `M_m`.  They give
a direct route to the polynomial per-step norm bound and are the current
starting point for a parameter-dependent Plucker recurrence.  The exact
telescope is useful methodology, but it does not prove the cap/defect sign
or the final closure nonvanishing.

The old inverse-free spectral description is invalid for the actual chain.
It used `Delta_e^(-1)Delta_(e+1)`, whereas elimination of the raw triple
`(e-2,e-1,e)` gives

```text
M_e=S_(e-2)^(-1)Delta_(e-2)^(-1)Delta_(e-1)S_e.
```

The old four parameter-dependent quadratics, determinant formula and moving
two-plane therefore describe a shifted auxiliary family only.  The corrected
formula has been checked exactly against the raw `20 x 20` solve at three
independent parameter points and its genuine pencil has now been factored.
Four quadratics change, while the fixed factor `x^2+10x+1` survives.  For
every real `e>=6`, `-5-2sqrt(6)` is the unique spectral-radius eigenvalue and
there is no positive real eigenvalue, which strictly rules out a one-step
proper invariant cone.  The corrected inverse has numerator degree at most
`30`, common-denominator degree `13`, and specialized rational height
`O(e^30)`.  These are local theorems only; they do not amortize a chain or
close the boundary.  See `T2-CORRECTED-MODE-SPECTRAL-AUDIT.md`.

The fixed quadratic is carried by an explicit fixed two-dimensional quotient
of the normalized mode family, not by a fixed right subspace.  Exact symbolic
elimination gives `QM_e=CQ` with constant `C`; the right primary spaces at
`e=6,8,12` are pairwise transverse.  Adjacent color gauges do not preserve
the quotient exactly, but an explicit section shows that their off-diagonal
kernel--quotient leakage is `O(1/j)`, hence has an `O(log B)` linear budget.
This opens a filtered frame-defect route, but does not by itself control the
noncommuting product or the expanding eigenvalue of `C`.  See
`T2-FIXED-QUOTIENT-DECOMPOSITION.md`.

The true two-step product is not left/right sign-positive: at the genuinely regular-chain point
`(j,e)=(2,12)` (corresponding to `B=7`) a rational `2 x 2` entry cycle has
negative product, invariant under every diagonal sign gauge.  Thus both the
one-step cone shortcut and the proposed two-step orthant shortcut are removed.
See `T2-TWOSTEP-SIGNED-POSITIVITY.md` for the exact certificate.

The earlier difference-determinant gauge still gives useful local
orientation identities of the form

```text
 det[A(j,m) A(j,n)]
 =det U(j,m) det U(j,n) det(R_j(n)-R_j(m)),           (19)
```

The actual consecutive cross-ratio now has the local spectral and inverse-height
theorems above.  The only currently validated multi-step global sign statement
is negative: the corrected two-step transfer has a
gauge-invariant negative sign cycle.  A three-step outer-sign pattern appears
on all 25 legal exact samples through `B=15`, but its all-parameter coefficient
certificate remains open.  Independently, the first legal sign-gauged block
has mixed second and fourth compounds, its left/right sign gauges differ, and
three-step grouping leaves parameter-dependent remainders at the defect.
Therefore order-one positivity cannot close the special cap-generated
Grassmannian orbit; see `T2-THREESTEP-SIGNED-POSITIVITY.md`.

### Norm recurrence

All local matrices have fixed dimension and entries of bounded-degree
polynomial height in `j,m<=2B+1`.  Formula (4) supplies a nonzero rational
pivot whose denominator is fixed and whose numerator is a product of
integer factors.  Cramer's rule at this fixed dimension therefore gives a
coarse polynomial bound

```text
 ||T_j||+||T_j^(-1)|| <= (B+1)^C                    (20)
```

for one absolute constant `C` and every regular transfer, in any of the
weighted finite-dimensional norms.  There are `O(B)` transfers, so

```text
 log ||T_2 ... T_(B-2)|| = O(B log(B+1)).             (21)
```

The same conclusion holds for the cap and defect maps once their fixed
minors are proved nonzero with polynomial-height reciprocal.  The final
`2 x 2` closure is the only place where nonvanishing and a reciprocal-height
bound are still missing.  Thus the state recurrence, if closed, fits well
inside the global `B^2 log B` metric allowance; no per-step exponential
penalty is required.

### Portable proof pattern

The reusable content of this reduction is a sequence of tests, not merely
the bounded rank calculation.

1. Solve the assignment dual exactly and quotient its tight graph before
   attempting a determinant expansion.  Here the quotient is a path, which
   exposes a fixed-state transfer and the unique dimension defect.
2. Choose a graph chart by factoring a local two-mode Plucker determinant.
   The factorization (4), rather than numerical rank, certifies that every
   regular local solve is legal and fixes its orientation.
3. Detect parameter gradings by solving the additive exponent equations on
   the nonzero-entry bipartite graph.  This produced (18a) and converts one
   parameter direction into a conjugated diagonal representation.
4. Separate the parameter directions before estimating norms.  Color
   evolution telescopes at fixed mode; mode evolution changes the frame and
   must remain inside the residual family `M_m`.  Treating both as generic
   Cramer solves would lose the exact structure, while telescoping both would
   be false.
5. Use generated-algebra and common-commutant computations as obstruction
   tests.  They do not prove the desired sign, but they cheaply rule out a
   nonexistent parameter-independent block decomposition and prevent a
   long search in the wrong coordinates.
6. Keep boundary maps explicit.  A finite-state bulk reduction is not a
   proof until the cap, dimension defect, and final closure are controlled
   uniformly; bounded exact checks are evidence only.

This pattern is applicable to other structured determinant problems with
several scaling parameters: tropical/assignment reduction first, local
Plucker certificates second, graded representation discovery third, and
endpoint-compatible sign or height control last.

## 6. Current theorem boundary

Formula (4) proves all regular local transfers are nonsingular and of fixed
sign.  What remains is to factor the two cap minors and the single
four-to-two defect map, then show that the final `2 x 2` closure determinant
does not vanish after the transfer product.  This is strictly smaller than
the original growing determinant, but it is not yet proved for every `B`.

Once these fixed-state factors are proved, the lowest `Q` coefficient is
nonzero.  Since the Hungarian potentials already identify its exponent,
all higher `Q` terms are irrelevant and the full fixed-six-row determinant
is a nonzero Laurent polynomial.  The same local solves then give a
Neville/transfer factorization for the weighted inverse; (4) supplies its
regular pivots, while only the cap and defect factors require separate norm
bounds.
