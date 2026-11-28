# T4-R2 triple-ideal packet: actual rank, halo and consumer audit

Date: 2026-11-27

## 1. Verdict

The formal exponent `37/15` does not belong to a packet of Roy evaluation
rows.  It is the rank of the integral coefficient quotient

\[
 Q_c=\Lambda/(Y_1-c)^3\Lambda,                      \tag{1.1}
\]

where `c=3*2^m` is one actual integer exponential coordinate.  Euclidean
division gives the predeclared integral coordinates

\[
 q_{r,i_1,i_2,j_2},\qquad
 0\le r<3,quad 0\le i_1,i_2\le A,quad0\le j_2\le B,
                                                               \tag{1.2}
\]

and hence

\[
 R_Q=3(A+1)^2(B+1)=N^{2a+b+o(1)}=N^{37/15+o(1)}.    \tag{1.3}
\]

The balanced Taylor fibre has quotient-image codimension at most

\[
 C_N=N^{3u-d+o(1)}=N^{36/15+o(1)},                  \tag{1.4}
\]

so it proves

\[
 \dim q(W_N)\ge R_Q-C_N>0.                           \tag{1.5}
\]

Thus some original Taylor-small difference has a nonzero integer quotient
coordinate.  This is a genuine rank-greater-than-codimension result.

But the rows in (1.2) are coefficient-residue rows.  They have no Roy-small
halo estimate.  Conversely, the grid multijet rows have a uniform Roy halo,
but their values are complex/transcendental and no nonzero integral return is
known.  The fixed six B3 rows are the only presently named low analytic
packet which also fits the `H=3` factorial template; their total translated
row count has exponent `16/15`, far below `36/15`, and the collision space
may lie in their common kernel.

```text
FORMAL_37_OVER_15_OBJECT                              TRIPLE_IDEAL_COEFFICIENT_QUOTIENT
FORMAL_37_OVER_15_IS_ROY_EVALUATION_ROW_RANK           FALSE
TRIPLE_IDEAL_QUOTIENT_COORDINATES_PREDECLARED_INTEGRAL TRUE
TRIPLE_IDEAL_QUOTIENT_IMAGE_ON_COLLISION_FIBRE_NONZERO TRUE
QUOTIENT_COORDINATES_HAVE_UNIFORM_ROY_HALO             FALSE
FULL_GRID_MULTIJETS_HAVE_UNIFORM_ROY_HALO               TRUE_CONDITIONAL_ON_PROVIDER
FULL_GRID_MULTIJETS_HAVE_NONZERO_INTEGER_RETURN         FALSE
FIXED_B3_ROWS_ENTER_H3_FACTORIAL_TEMPLATE               TRUE
FIXED_B3_ROWS_FORCE_NONZERO_ON_COLLISION_FIBRE           FALSE
ACTUAL_NORMALIZED_FINITE_SKI_HAS_INTEGER_RETURN_3        TRUE
FINITE_SKI_ROW_IS_IDENTIFIED_WITH_ROY_HALO_ROW           FALSE
PREDECLARED_SUBPACKET_WITH_ALL_REQUIRED_FIELDS           NOT FOUND
EARLIEST_SAME_OBJECT_FAILURE                             COEFFICIENT_QUOTIENT_VS_ANALYTIC_EVALUATION
POSTHOC_INTERTWINER_LOG_COST                             AT_LEAST_V_N
SCHANUEL_PROVED                                           FALSE
```

Therefore the `37/15>36/15` margin cannot presently feed either the direct
scalar DROC consumer or the rank-six factorial consumer.  It closes only the
adaptive integral coefficient-owner field.  The earliest missing theorem is
an actual-labelled, forward (non-inverse) comparison which makes one
predeclared quotient coordinate and one halo-small evaluation row the same
normalized arithmetic functional.  Such a theorem is already the desired
same-object contradiction; it is not supplied by quotient rank.

## 2. Exact packet behind `37/15`

Write the coefficient lattice as

\[
 \Lambda=\mathbf Z\{X_1^{i_1}X_2^{i_2}Y_1^{j_1}Y_2^{j_2}:
 0\le i_1,i_2\le A,\ 0\le j_1,j_2\le B\}.           \tag{2.1}
\]

For each polynomial there is a unique division

\[
 P=(Y_1-c)^3G+
 \sum_{r=0}^2(Y_1-c)^r
 \sum_{i_1,i_2,j_2}q_{r,i_1,i_2,j_2}(P)
 X_1^{i_1}X_2^{i_2}Y_2^{j_2}.                       \tag{2.2}
\]

The divisor is monic, so every `q` in (2.2) is an integral functional and
the quotient is saturated.  The change from powers of `Y_1` to powers of
`Y_1-c` has logarithmic height

\[
 O(\log(1+|c|))=N^{k+o(1)}=N^{8/15+o(1)}<N^u.       \tag{2.3}
\]

These are honest, fixed-before-selection coefficient coordinates.  They are
not production/conormal/four-face endpoint labels and they are not values or
derivatives of the exponential polynomial on the Roy grid.

Let `F` be a largest Taylor cell and let `W_N` be the rational span of its
differences.  The balanced-fibre bound is more precisely

\[
 \dim q(W_N)\ge R_Q-C_N.                             \tag{2.4}
\]

Because the original cell differences generate `W_N`, (2.4) gives an
original difference `v` and a predeclared coordinate `q_j` with

\[
 q_j(v)\in\mathbf Z\setminus\{0\}.                  \tag{2.5}
\]

Selecting six quotient-independent differences gives a nonzero integral
minor.  Its logarithmic height is at most

\[
 6\log X+O(N^k)=N^{d+o(1)}=N^{1+o(1)}<N^{17/15}.    \tag{2.6}
\]

This owner is rank-six and adaptive in its coordinate rows.  It is not the
weight-one scalar return `3`, and it is not the determinant of the six small
B3 values.

## 3. Rows which actually have the Roy halo

The polydisc construction controls two related analytic row families.

### 3.1 Taylor rows used for binning

The retained bidisc Taylor coefficients of total order below
`T=N^{u+o(1)}` define the Taylor cells.  Differences in one cell have close
retained coefficients, and the discarded tail is controlled.  These rows
are proof coordinates, not declared arithmetic endpoint labels.

### 3.2 Actual grid multijets

After the full polydisc-to-grid provider, the fixed analytic rows are

\[
 \ell_{m_1,m_2,\beta}(P)
   =(D^\beta P)(z_{m_1,m_2}),
 \quad 0\le m_1,m_2<K,\quad |\beta|<H.              \tag{3.1}
\]

Their number has exponent

\[
 2k+2h={48\over15},                                 \tag{3.2}
\]

and every original cell difference satisfies

\[
 |\ell_{m_1,m_2,\beta}(v)|
 \le\exp(-N^{u+o(1)}).                              \tag{3.3}
\]

The individual derivative/factorial normalization is subcritical because

\[
 h={16\over15}<u={17\over15}.                       \tag{3.4}
\]

These rows therefore have the analytic field required by a consumer.  But
their values at general Roy nodes are not integers or algebraic integers,
and no product formula gives a nonzero lower bound for one value.

Full analytic sampling can be injective and can have rank up to the ambient
coefficient rank `N^(44/15+o(1))`.  This proves that a nonzero short vector
has some nonzero small analytic coordinate.  It does not turn that coordinate
into a nonzero integer return.

## 4. Consumer compatibility table

| row family | rank/count exponent | uniform halo | integral nonzero owner | current consumer status |
|---|---:|---|---|---|
| quotient residues `q_j` | `37/15` | no | yes, adaptively | coefficient minor only |
| retained Taylor rows | `2u=34/15` rows | cell-small | no | proof partition only |
| all grid multijets | `48/15` rows, rank capped by `44/15` | yes | no | analytic only |
| B3 at all nodes | `2k=16/15` | yes | no forced value | `H=3` factorial template |
| six-term row `h` at one owner | rank one | yes | only after DROC square | direct scalar template |
| finite normalized SKI row | rank one | not Roy-small | return `3` | finite scalar owner |
| adaptive quotient six-minor | six selected rows | no analytic halo | nonzero integer | coefficient exterior |

The B3 factorial matrix

\[
 F=\operatorname{diag}(1,1,1,2,1,2),\qquad\det F=4, \tag{4.1}
\]

is already actual in the finite `H=3` template.  But only `6K^2` low rows
are available over all nodes, with exponent

\[
 2k={16\over15}<{36\over15}.                        \tag{4.2}
\]

Consequently rank/codimension cannot force even one nonzero fixed B3 block
on `W_N`; exact models let all such rows vanish while (2.4) remains true.

The full grid packet crosses the dimension threshold, but it has no finite
integer row attached to each analytic coordinate.  The actual finite SKI
does have

\[
 Mz_{SKI}=3E,qquad\epsilon_{fin}(E)=1,              \tag{4.3}
\]

but `epsilon_fin M` has not been identified with any row in (3.1).  Hence no
listed row family simultaneously has actual labels, uniform halo and a
nonzero normalized integer return.

## 5. Why no subpacket selection repairs the type mismatch

One can select a predeclared quotient subpacket of rank larger than `C_N`;
the full quotient packet already does so.  It forces a nonzero integer
coordinate by (2.4), but supplies no upper bound for that coordinate.

One can also select more than `C_N` independent analytic rows from the full
grid packet, subject to the ambient-rank cap.  This forces some nonzero
halo-small complex value, but supplies no arithmetic lower bound.

Intersecting the two conclusions is invalid.  They may select different
rows, different target bases and different determinant lines.  A subpacket
with both properties would require displayed identities

\[
 q_j=h_j\Phi_{Roy}                                  \tag{5.1}
\]

on the entire coefficient source, with every `h_j` of subcritical norm and
with the same actual endpoint labels.  No such identities are present.

Indeed, take the short difference `v` supplied by (2.5).  If (5.1) held for
its winning row and all halo coordinates were at most `eta_N`, then

\[
 1\le |q_j(v)|
 \le\|h_j\|_1\eta_N.                                \tag{5.2}
\]

For `eta_N=exp(-V_N)`, every post-hoc comparison must satisfy

\[
 \log\|h_j\|_1\ge V_N.                              \tag{5.3}
\]

Thus the tautological complex interpolation map from analytic values back to
quotient coefficients has critical inverse cost on the actual short space.
Factorials and the adapted-coordinate height are subcritical, but they do
not reduce (5.3).

Equation (5.3) does not prove that a forward arithmetic chain identity is
impossible.  Such an identity would yield the desired contradiction rather
than use an inverse.  It proves that the identity cannot be manufactured
after selection by interpolation or basis transport.

## 6. Earliest actual same-object failure

The failure occurs before filtered carry, Gram conditioning or exterior
assembly:

1. `37/15` is a coefficient-quotient rank, not an evaluation-row rank.
2. The quotient rows are integral but are not Roy halo rows or permitted
   scalar DROC labels.
3. The analytic rows are halo-small but have no integral return.
4. The only common low factorial frame, B3, has too few rows and can vanish
   on the collision fibre.
5. The abstract row-adapted DROC extension is not emitted by the current
   actual label grammar even for one row; applying it to a growing quotient
   packet therefore cannot be assumed.

The earliest missing interface is consequently

```text
TripleIdealRoyArithmeticIntertwiner(N):
  a packet fixed before short-vector selection;
  actual production/conormal/four-face labels on one endpoint;
  rank greater than C_N after restriction to the coefficient source;
  each row a uniformly subcritical combination of the Roy halo;
  each normalized row carrying a nonzero integral return or a common
    factorial determinant owner, with all finite charges paid once.
```

The current quotient packet proves only its first rank/integrality half; the
current analytic packet proves only its halo half.  No predeclared subpacket
satisfying all clauses has been found.

## 7. Exact finite separation model

Let `Q=Z^12` and let a six-dimensional collision direction space be

\[
 W=\langle e_7,\ldots,e_{12}\rangle.                \tag{7.1}
\]

The full quotient coordinate map is the identity, so `q(W)` has dimension
six and the last six quotient rows give a unit adaptive minor.  Let the fixed
B3 map project onto the first six coordinates; it kills `W` identically.

Give the analytic map on `W` the values `eta I_6`.  Every generator is
uniformly halo-small and the analytic map is injective on `W`, but recovering
the last quotient coordinates requires `(1/eta)I_6`.  Its row norm is exactly
`1/eta`, realizing the lower bound (5.3).

This model simultaneously has positive quotient rank, a nonzero integral
minor, uniform analytic smallness and full analytic rank.  It lacks only the
same-object arithmetic intertwiner, exactly as the actual proof inventory
does.

## 8. Reproduction

Run:

```powershell
python computations/check_t4_r2_triple_ideal_packet_actual_consumer.py
```

The checker verifies the quotient rank and saturated division coordinates,
the collision rank threshold, all optimized exponents, the row-family count
ledger, the finite separation model and the report contract.

