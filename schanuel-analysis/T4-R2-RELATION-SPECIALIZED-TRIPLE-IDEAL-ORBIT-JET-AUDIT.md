# T4-R2 relation-specialized triple-ideal orbit-jet audit

Date: 2026-11-27

## 1. Verdict

A transverse generic-LCI chart gives an exact positive local theorem, but it
does not turn the rank-`37/15` triple-ideal coefficient quotient into a
rank-`37/15` arithmetic Roy evaluation packet.

Let `p=(f)` be a split principal LCI chart, let `z in V(p)`, and let one Roy
derivation `delta_1` be transverse:

\[
 u=(\delta_1f)(z)\ne0.                              \tag{1.1}
\]

Every orbit jet of total order below three annihilates `p^3`, hence descends
to `S/p^3`.  In two directions the six rows

\[
 B_3=\{(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)\}       \tag{1.2}
\]

form the ordinary rank-two `H=3` packet.  In a transverse/tangent split with
Jacobian determinant `Delta`, its normal-symbol minor is exactly

\[
                         4\Delta^4.                 \tag{1.3}
\]

But the descent stops sharply at order three:

\[
 \delta_1^3(f^3)(z)=3!u^3\ne0.                      \tag{1.4}
\]

Thus the growing high-order grid multijet packet, whose row-count exponent
is `48/15`, does not descend through the fixed quotient `S/p^3`.  Only the
six B3 rows at the centre of one fixed triple quotient descend universally.
Even granting a separate node-centred triple quotient at every one of the
current `K^2` nodes and stacking those nodewise packets, their maximal total
scalar-row rank is

\[
 6K^2=N^{2k+o(1)}=N^{16/15+o(1)},                   \tag{1.5}
\]

which is far below the short-fibre codimension

\[
 C_N=N^{3u-d+o(1)}=N^{36/15+o(1)}.                  \tag{1.6}
\]

For one literal fixed quotient the row count is smaller still.  The relation
prime supplies conormal coherence and the Jacobian owner, not the missing
`N^(20/15)` scalar-row rank.

There is a second type obstruction.  The descended rows take values in the
residue coordinate ring, or after evaluation in the transcendental field of
the relation point.  LCI transversality does not make them rational or
integer-valued.  Scalarizing the tangential coordinate ring by coefficient
extraction recovers the integral remainder packet of rank `37/15`, but those
coefficient rows have no Roy halo.  Scalarizing by Roy evaluation gives the
halo but no nonzero integer return.

```text
LCI_TRIPLE_NORMAL_JETS_BELOW_ORDER_3_DESCEND          TRUE
LCI_TRANSVERSE_ORDER_3_JET_DESCENDS_MOD_p3             FALSE
R2_H3_NORMAL_SYMBOL_MINOR                              4_DELTA_TO_4
RELATION_LCI_CREATES_NEW_ANALYTIC_SCALAR_ROWS           FALSE
MAX_UNIVERSAL_DESCENDED_ROWS_PER_NODE                  SIX
DESCENDED_B3_ALL_NODE_RANK_EXPONENT                    16/15
SHORT_FIBRE_CODIMENSION_EXPONENT                       36/15
DESCENDED_B3_RANK_GREATER_THAN_C                       FALSE
FORMAL_COEFFICIENT_QUOTIENT_RANK_EXPONENT              37/15
LCI_IDENTIFIES_FORMAL_QUOTIENT_WITH_RATIONAL_ROY_ROWS  FALSE
TANGENTIAL_COEFFICIENT_EXTRACTION_IS_INTEGRAL           TRUE
TANGENTIAL_COEFFICIENT_EXTRACTION_HAS_ROY_HALO          FALSE
TANGENTIAL_ROY_EVALUATION_IS_Q_VALUED                   FALSE_IN_GENERAL
HIGH_ORDER_HALO_PACKET_DESCENDS_THROUGH_TRIPLE_IDEAL    FALSE
POSTHOC_TANGENTIAL_MINOR_INVERSE_COST                   CRITICAL_OR_UNDEFINED
SCHANUEL_PROVED                                          FALSE
```

Hence no rank-greater-than-`C_N` integer/rational descended image follows
from relation-prime LCI transversality.  The earliest no-go is structural:
fixed order-three normal truncation permits only B3 descent, while the
`37/15` rank comes from tangential coefficient multiplicity.  LCI does not
provide the arithmetic tangential scalarizations needed to turn that module
rank into Roy evaluation-row rank.

## 2. Exact transverse descent theorem

Let `delta_1,...,delta_r` be derivations.  Any composition of fewer than
three derivations lowers `f`-adic order by at most its total order.  For
`g in S` and `|beta|<3`, Leibniz gives

\[
 \delta^\beta(f^3g)\in(f)^{3-|\beta|},              \tag{2.1}
\]

so evaluation on `V(f)` is zero.  This proves that every B3 row factors
through `S/(f^3)` without requiring tangency.

For a transverse direction, the unique term in the third derivative in
which all three derivatives hit different factors is

\[
 3!(\delta_1f)^3.                                    \tag{2.2}
\]

All remaining terms contain a factor `f`, so (1.4) follows.  This proves the
sharp universal cutoff:

```text
ordinary orbit jets of total order < H descend through (f)^H;
the first transverse jet of total order H does not.
```

The generic-LCI Hasse--Koszul totalization retains higher orders by adding
returned conormal faces.  It does not make those higher raw evaluation rows
factor through `S/(f^3)`.  Confusing these statements would replace an
enlarged complex by a quotient on which its differential is not defined.

## 3. Exact local rank and factorial owner

Choose a split chart with one normal coordinate `f` and one tangent
coordinate `t`, and derivations whose leading symbols are

\[
 \delta_1=u\partial_f+\text{tangent terms},\qquad
 \delta_2=\partial_t.                               \tag{3.1}
\]

On the six normal/tangent symbols

\[
 1,f,t,f^2,ft,t^2,                                  \tag{3.2}
\]

the six ordinary B3 rows are triangular.  The ordinary derivative
factorials contribute

\[
 \det\operatorname{diag}(1,1,1,2,1,2)=4,           \tag{3.3}
\]

and the symmetric conormal return contributes

\[
 \det\left(1\oplus J\oplus\operatorname{Sym}^2J\right)
 =\Delta^4.                                         \tag{3.4}
\]

This proves (1.3).  It is the precise positive relation-specialized theorem:
the six labels, factorial and transverse Jacobian belong to one local
normal-symbol packet.

Its rank is six scalar rows at one node.  Tensoring with a large tangential
coefficient module makes the conormal target a rank-six module over that
ring; it does not create six times its dimension many arithmetic scalar
evaluations.  Such scalar rank appears only after choosing independent
functionals on the tangential ring.

## 4. Why `37/15` is tangential multiplicity

For the actual principal triple ideal

\[
 I_c=(Y_1-c)^3,
\]

the quotient has the integral decomposition

\[
 \Lambda/I_c
 =\bigoplus_{r=0}^2(Y_1-c)^r
   \mathbf Z\{X_1^{i_1}X_2^{i_2}Y_2^{j_2}}.        \tag{4.1}
\]

The factor three is the normal LCI length.  The growing factor

\[
 (A+1)^2(B+1)=N^{2a+b+o(1)}                         \tag{4.2}
\]

is tangential coefficient multiplicity.  This yields total rank
`N^(37/15+o(1))`, but an orbit evaluation at one node applies one functional
to the entire tangential coefficient ring.  B3 supplies six such normal and
tangent derivative combinations, not every coefficient functional in
(4.2).

The exact alternatives are:

1. **Coefficient scalarization.**  Apply coefficient rows to the tangential
   monomial basis.  This gives all integral coordinates in (4.1), but Cauchy
   smallness of `P(z,exp z)` does not bound them.
2. **Roy scalarization.**  Evaluate the tangential functions and their orbit
   derivatives at Roy nodes.  This gives the halo rows, but their values lie
   in the complex residue field and are not integer returns.
3. **Post-hoc interpolation.**  Recover coefficient rows from sufficiently
   many Roy scalarizations.  On a nonzero integral short vector, every
   winning recovery row has logarithmic norm at least `V_N`; if the sampled
   rows do not have full tangential rank, the inverse is not defined at all.

LCI transversality acts in the normal factor and changes none of these three
tangential alternatives.

## 5. Optimized exponent budget

At

\[
 (a,b,h,k,d,u)=(1,7/15,16/15,8/15,1,17/15),         \tag{5.1}
\]

the relevant powers are

| object | exponent |
|---|---:|
| triple-ideal coefficient quotient | `2a+b=37/15` |
| Taylor-fibre exceptional codimension | `3u-d=36/15` |
| B3 rows in a generously stacked nodewise-quotient packet | `2k=16/15` |
| all high grid multijets | `2k+2h=48/15` |
| adapted-coordinate height | `k=8/15` |
| coefficient height | `d=15/15` |
| Roy gain | `u=17/15` |

The attractive high-row count `48/15` cannot be used on `S/(f^3)`, by
(1.4).  The descended rank test instead has deficit

\[
 (3u-d)-2k={36-16\over15}={20\over15}.              \tag{5.2}
\]

Even granting a separate quotient at every node, maximal independence,
rationality and perfect conditioning to all B3 blocks would not cross the
dimension threshold.  A single fixed quotient has fewer eligible rows.
Relation specialization changes their local determinant, not their row count.

Increasing `K` enough would require `2k>36/15`, while the polydisc
basis-growth constraint gives

\[
 b+k<u\quad\Longrightarrow\quad k<10/15.            \tag{5.3}
\]

Thus node multiplication cannot repair the deficit inside the active
architecture.

## 6. Minimal relation-prime counterexample

Take

\[
 S=\mathbf Q[X_1,X_2,Y],\qquad
 p=(Y-c),\qquad c\in\mathbf Z\setminus\{0\},        \tag{6.1}
\]

and evaluate at `(tau_1,tau_2,c)`, where `tau_1,tau_2` are algebraically
independent.  Then `p` is exactly the relation prime over `Q`.  Use

\[
 D_1=\partial_{X_1}+Y\partial_Y,qquad
 D_2=\partial_{X_2}.                                 \tag{6.2}
\]

The chart is principal LCI and maximally transverse:

\[
 D_1(Y-c)|_{Y=c}=c\ne0.                              \tag{6.3}
\]

All six B3 rows descend through `(Y-c)^3`, and their normal-symbol minor is
`4c^4`.  Nevertheless

\[
 D_1^3((Y-c)^3)|_{Y=c}=6c^3\ne0,                    \tag{6.4}
\]

so the high packet does not descend.

Moreover, even the order-zero descended row is not rational-valued on the
tangential coefficient ring:

\[
 X_1\longmapsto\tau_1\notin\mathbf Q.               \tag{6.5}
\]

Coefficient extraction of `X_1` is rational and integral, but is a different
functional.  This one fixed prime therefore satisfies the best LCI and
transverse-Jacobian hypotheses while exhibiting both failures: bounded
descended analytic rank and absence of rational scalar return.

## 7. Relation to the Hasse--Koszul positive theorem

The generic-LCI bridge remains valid and useful.  It provides:

```text
localized regular-sequence presentation;
all-order Hasse--Koszul square-zero coherence;
explicit non-tangent conormal return faces;
subcritical relation-matrix height;
associated-graded return Sym^h(J).
```

None of these claims says that high raw orbit evaluations descend through a
fixed third infinitesimal neighbourhood.  On the enlarged Hasse--Koszul
object, high orders occupy new conormal labels.  To turn them into a
rank-greater-than-`C_N` arithmetic evaluation packet one would still need:

1. integral descent and literal attachment to the actual production object;
2. a growing family of arithmetic tangential scalarizations;
3. Roy halo on those same scalarizations;
4. normalized nonzero finite owners for the same rows.

The current rank-one constant owner cannot normalize this growing packet.
Graph completion preserves a chosen row restriction but does not convert
coefficient extraction into Roy evaluation.

## 8. Minimal next theorem

The relation-specialized packet route would require a stronger object than
LCI descent:

```text
ArithmeticTangentialRoyFrame(N,p):
  on one based actual relation endpoint, emit more than C_N independent
  Q/integer-valued tangential scalar rows;
  each row is simultaneously an actual Roy orbit evaluation with uniform
  exp(-V_N) halo;
  each row has a normalized finite return and subcritical coefficient,
  Jacobian, factorial and descent height;
  no row is obtained by post-selection interpolation.
```

The minimal prime (6.1) shows this does not follow from LCI plus transverse
Jacobian alone.  It requires genuinely new arithmetic structure on the
tangential coordinate ring.

## 9. Reproduction

Run:

```powershell
python computations/check_t4_r2_relation_specialized_triple_ideal_orbit_jet.py
```

The checker verifies B3 descent, sharp failure at order three, the exact
`4c^4` normal-symbol minor, the quotient-rank formula, the optimized exponent
deficit and the report contract.
