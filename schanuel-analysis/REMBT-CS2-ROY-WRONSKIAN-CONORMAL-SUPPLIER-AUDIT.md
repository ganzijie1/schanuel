# CS-2 alternatives from Roy jets, Wronskians, and conormal levels

Date: 2026-11-27

## 0. Verdict

The Roy windows contain enough **raw rows** to form a square confluent
observation rectangle.  With

```text
A=N^(6/5+o(1)),       B=N^(3/5+o(1)),
K_Roy=N^(32/25+o(1)), M_Roy=N^(33/50+o(1)),          (0.1)
```

one has `K_Roy>A` and `M_Roy>B`.  Hence the actual observations

```text
ev_m(L^h P),       0<=m<=B, 0<=h<=A,                (0.2)
```

fit inside the established Roy packet.  Their rank is exactly
`(A+1)(B+1)` when the step is flow-compatible (`U=log 2`), and more
generally away from the zero set of an explicit determinant polynomial in
`U`.  It is not full for every nonzero `U`: already
`(A,B,K,U)=(1,2,1,3/4)` gives rank `5<6`.  Their individual coefficient
height is

```text
O(B^2+(A+h)log(A+B+2)),                              (0.3)
```

which is `N^(6/5+o(1))` for `h<=A`, below the Roy smallness exponent
`u=27/20`.

This is a genuine positive result, but it is not yet `CS-2` as typed in the
spectral bridge.  Rows (0.2) are mixed time-node/`L`-jet observations.  They
are not the separately labelled generalized-eigen jets in each `W`-degree
block.  Extracting those blocks requires a coupled confluent inverse or a
polynomial spectral projector.  The available one-projector bound has scale

```text
A B^2=N^(12/5+o(1))>N^(27/20+o(1)),                 (0.4)
```

on the actual unbalanced parameters, so it cannot be inserted into each
small value.  The intrinsic coefficient-block projector is integral, but
the actual Roy observation map does not expose that coefficient grading.

The Wronskian identity

```text
det(H_i(Z^j q))_(0<=i,j<r)=q^r                      (0.5)
```

does not create extra observations.  At one node the entire `r x r` table
is a linear function of the `r` original jets `H_0q,...,H_(r-1)q`.  Its
numerical determinant can be nonzero while the linear data rank remains
only `r`, not `r^2`.  Coordinate multiples are therefore a determinant
amplifier, not a free transverse-jet supplier.

Derivative graph-conormal levels can also reach full rational rank when one
takes `B+1` selected levels and depth `A+1`.  Their current theorem, however,
selects levels for algebraic nonvanishing and pays a raw clearing scale
`log M_T=Theta(A T)`; it neither places those selected rows in the Roy-small
analytic packet nor proves a once-paid exterior-content bound.  It is not a
replacement for `CS-2`.

```text
RAW_ROY_LJET_CONFLUENT_OBSERVATION_RANK:              FULL_IF_NONRESONANT
RAW_ROY_LJET_HEIGHT_EXPONENT:                         6/5
RAW_ROY_RECTANGLE_FITS_CURRENT_WINDOWS:               TRUE
UNIFORM_ALL_NONZERO_U_RAW_RANK:                       FALSE
EXCEPTIONAL_STEP_COUNTEREXAMPLE:                      (A,B,K,U)=(1,2,1,3/4)
FLOW_COMPATIBLE_U_LOG2_RAW_FULL_RANK:                 TRUE
RAW_MIXED_OBSERVATIONS_EQUAL_SPECTRAL_BLOCK_JETS:     FALSE
WRONSKIAN_TABLE_LINEAR_DATA_RANK:                     r
WRONSKIAN_TABLE_ENTRY_COUNT:                          r^2
COORDINATE_MULTIPLES_GIVE_FREE_NEW_SMALLNESS:         FALSE
K_BELOW_A_FULL_CONFLUENT_SUPPLY:                      IMPOSSIBLE
SELECTED_GRAPH_CONORMAL_RATIONAL_FULL_RANK:           PROVED
SELECTED_GRAPH_CONORMAL_ROY_SMALLNESS:                OPEN
CS2_RAW_OBSERVATION_SUPPLIER:                         CONDITIONAL
CS2_LABELLED_GENERALIZED_EIGENJET_SUPPLIER:           OPEN
CS3_SMALLNESS_AFTER_SPECTRAL_EXTRACTION:              OPEN
SCHANUEL_PROVED:                                      FALSE
```

## 1. Exact rank theorem for actual Roy `L`-jets

Let

```text
V_(A,B)=Q[Z,W]_(deg_Z<=A,deg_W<=B),
L=partial_Z+W partial_W,
S_U P(Z,W)=P(Z+U,2W),                                (1.1)
```

and let `epsilon` evaluate at `(Z,W)=(0,1)`.  For distinct orbit times
`m=0,...,R-1`, define

```text
J_(R,K)P=(epsilon S_U^m L^hP)_(0<=m<R,0<=h<=K).      (1.2)
```

On `Z^iW^j`,

```text
epsilon S_U^m L^h(Z^iW^j)
=2^(mj) sum_(a=0)^min(h,i)
  binom(h,a)(i)_a (mU)^(i-a) j^(h-a).                (1.3)
```

### Theorem 1.1 (nonresonant raw rectangular rank)

For the square case `R=B+1,K=A`, let `D_(A,B)(U)` be the determinant of
the matrix (1.3).  Then `D_(A,B)` is a nonzero polynomial over `Q`, and

```text
rank J_(B+1,A)=(A+1)(B+1) iff D_(A,B)(U)!=0.          (1.4)
```

In particular, `D_(A,B)(log 2)!=0`, so

```text
rank_Q J_(B+1,A)=(A+1)(B+1)=dim V_(A,B).             (1.5)
```

### Proof

Each entry (1.3) is polynomial in `U`, so the square determinant is in
`Q[U]`.  At `U=log 2`, the orbit points `(mU,2^m)` lie on the single
`L`-flow curve `(t,e^t)`.  Thus the rows are ordinary derivatives at
`t=m log 2` of the exponential polynomials

```text
exp(jZ)p_j(Z),       deg p_j<=A, 0<=j<=B,            (1.6)
```

The functions `t^i exp(jt)` form an
extended complete Chebyshev system: a nonzero element of a subspace spanned
by the first `d` such generalized exponential modes has at most `d-1` real
zeros counted with multiplicity.  Therefore any collection of at most
`dim V` ordered Hermite conditions at distinct real nodes is independent.
The square conditions give (1.5), proving both `D_(A,B)(log 2)!=0` and that
`D_(A,B)` is not the zero polynomial.  Outside its roots, (1.4) follows.
QED.

The qualification is essential.  `S_U` commutes with `L`, but it equals the
time-`U` map of `L` only when `e^U=2`.  For `A=1,B=2`, direct symbolic
elimination gives

```text
D_(1,2)(U)=4(4U-3)(12U^2-4U-3),                     (1.6)
```

so the nonzero step `U=3/4` has rank `5`, not `6`.  The checker verifies
this counterexample exactly and verifies full rank at `U=1` in bounded
rectangles.  For a prescribed arbitrary step, the needed hypothesis is the
explicit nonresonance condition `D_(A,B)(U)!=0`; alternatively one must use
jets of the true orbit generator `U partial_Z+(log 2)W partial_W`.

### Corollary 1.2 (sharp depth cap)

If only orders `0<=h<=K<A` are available at the `B+1` permitted nodes, then

```text
rank<=(B+1)(K+1)<(B+1)(A+1),                         (1.7)
```

and the rank deficit is at least

```text
(B+1)(A-K).                                          (1.8)
```

No coordinate multiplication, Hasse normalization, or row-basis change can
remove this linear rank deficit without adding observations.

## 2. Height of the raw rows

For integral `U` of fixed height, (1.3) gives

```text
log max |J_(m,h;i,j)|
 <=B^2 log 2
   +O(h log(A+B+2)+A log(B+2)+h+A).                  (2.1)
```

Indeed `mj<=B^2`, there are at most `A+1` summands,
`binom(h,a)<=2^h`, `(i)_a<=A^a`, and the remaining powers are bounded by
`B^A B^h`.  For the square rectangle `h<=A`,

```text
log max |J entry|=O(B^2+A log(A+B+2)).               (2.2)
```

At (0.1), both terms have power exponent `6/5`, strictly below `27/20`.
The number of rows is only polynomial in `N`, so summing their already proved
Roy-small values adds `O(log N)` before any large inverse is applied.

This proves a low-height **forward observation map**.  It does not bound a
left inverse.  A determinant/Hadamard estimate would multiply the entry
height by the ambient dimension `N^(9/5)` and is useless.  The known
one-projector Hermite-CRT representation gives the more structured but still
supercritical actual-parameter scale (0.4).  Thus raw rank and raw row height
do not imply stable spectral extraction.

## 3. Actual parameter ranges

Write `K=N^(kappa+o(1))`.  With all `B+1` scale-time nodes available, the
largest possible raw confluent rank has exponent

```text
rank exponent =3/5+min(kappa,6/5).                   (3.1)
```

The full coefficient dimension has exponent `9/5`.  Hence:

```text
kappa<6/5  => strict rank deficit;
kappa>=6/5 => raw full rank is possible.             (3.2)
```

The relevant existing ranges are:

| source | `kappa` | rank exponent | verdict |
|---|---:|---:|---|
| full Roy invariant jets | `32/25` | `9/5` | enough rows; full rank if nonresonant |
| coordinate/Wronskian columns currently retained | `rho<=33/50` | `<=63/50` | deficient |
| ordinary transverse Euler budget | `<1/10` | `<7/10` | deficient |
| graph-conormal derivatives, if all `h<=A` are admitted | `6/5` | `9/5` | rational full rank possible |

Thus the current Roy theorem crosses the row-count threshold.  Besides typed
spectral separation and descent, a fixed arbitrary orbit step also requires
a nonresonance theorem (or flow-compatible generator).

## 4. Why the Wronskian does not square the data rank

At a fixed node `z`, put `q_i=H_i(q)(z)`.  Hasse Leibniz gives

```text
H_i(Z^j q)(z)
 =sum_(a=0)^i binom(j,a) z^(j-a) q_(i-a).            (4.1)
```

For `0<=i,j<r`, the matrix in (4.1) has determinant `q_0^r`.  But the map

```text
(q_0,...,q_(r-1))
 -> (H_i(Z^j q)(z))_(i,j<r)                          (4.2)
```

is linear and has rank exactly `r`: the `j=0` column is the original jet
vector, and every other entry is its fixed linear combination.  Therefore
the Wronskian has two legitimate uses:

1. it produces a nonzero determinant section from one nonzero value;
2. it simulates multiplicity in a nonlinear exterior expression.

It does **not** produce `r^2` independent scalar observations or resolve
`r` spectral colors.  Moreover each column is the new polynomial `Z^jP`.
Although multiplication only shifts coefficient positions, its evaluated
jets acquire factors of size at most

```text
exp(O(j log(|z|+2))).                                (4.3)
```

and its `Z` degree grows from `A` to `A+j`.  For `j<=A`, (4.3) is
subcritical at exponent `6/5`, so inherited smallness is legitimate; it is
still inherited from the original `r` Roy jets and must be charged once per
exterior column.  It is not a new independent Roy-small auxiliary vector.

If only `K+1` jets are known, (4.1) cannot form a justified Wronskian larger
than `r=K+1`.  This proves the same cap as Corollary 1.2.

## 5. Hasse and graph-conormal levels

Relative Hasse jets

```text
J_i^U=U^i partial_Z^i/i!                             (5.1)
```

are a triangular renormalization of pure additive jets.  They do not by
themselves separate the `W` modes from the mixed operator
`L=partial_Z+W partial_W`.  At one node, a polynomial in `L` that isolates
all `B+1` spectral blocks has generic degree

```text
(A+1)(B+1)-1=N^(9/5+o(1)),                           (5.2)
```

which exceeds the available single-node Roy jet order `N^(32/25+o(1))`.
The distributed rectangle (1.2) avoids this single-node order obstruction,
but then spectral extraction is the coupled inverse problem left open above.

The derivative conormal rows have the form

```text
gamma_(c,h)=a_(c,T) R_c L^h.                         (5.3)
```

For `C` selected levels and `0<=h<H`, their rank is bounded by

```text
min(|C|H,(A+1)(B+1)).                                (5.4)
```

The existing selected-level theorem achieves equality with
`|C|=B+1,H=A+1`.  It therefore proves a rational-rank analogue of (1.5).
It does not prove the analytic interface:

- its levels are selected to avoid a determinant hypersurface, not identified
  with the predeclared Roy-small orbit nodes;
- the primitive truncated-log conormal uses a raw common clearing factor
  `M_T=lcm(1,...,T-1)^A`, so
  `log M_T=Theta(AT)` before primitive cancellation;
- exterior Smith content and once-paid height remain open.

With `T=N^(27/20+o(1))`, the raw clearing exponent is

```text
6/5+27/20=51/20,                                    (5.5)
```

far above the individual Roy-smallness exponent.  The conormal theorem is a
finite-divisibility and rational-survival supplier, not a free analytic jet
supplier.

## 6. Corrected CS-2 interface

The findings split the old `CS-2` into three logically different clauses:

```text
CS-2a  RawRoyConfluentRank:
       the predeclared rows (0.2) have rank (A+1)(B+1)
       under D_(A,B)(U)!=0; this holds for U=log 2.            CONDITIONAL

CS-2b  RawRoyConfluentSmallness:
       every row is an actual Roy-small L-jet with forward
       coefficient height (2.2).                            PROVED

CS-2c  LabelledSpectralJetExtraction:
       map these mixed rows to separately labelled W-block
       generalized-eigen jets with o(N^u) norm/height, on the
       same endpoint/conormal object.                        OPEN
```

Only `CS-2c` is a possible substitute for the theta phrase in the spectral
bridge.  The Wronskian gives a determinant identity, not `CS-2c`;
graph-conormal levels give rational rank and finite divisibility, not
`CS-2c`; and coordinate multiples do not enlarge the linear observation
space.  Any continuation should work directly on the raw full-rank rectangle
and seek a restricted arithmetic inverse or an endpoint construction that
does not require spectral block extraction.
