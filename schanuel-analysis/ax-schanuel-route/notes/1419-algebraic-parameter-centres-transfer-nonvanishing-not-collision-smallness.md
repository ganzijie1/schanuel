# Algebraic parameter centres transfer nonvanishing, not collision smallness

## 1. Question and verdict

Let `V/overline(Q)` be the algebraic locus of the putative minimal
counterexample and let `q in V(C)` be `overline(Q)`-generic.  Note 1413
isolates the desired separated-weight architecture:

\[
 M_H\asymp H^{m+1}\quad\hbox{arithmetic rows},\qquad
 G_H\asymp H^m\quad\hbox{analytic row types}.           \tag{1.1}
\]

Could one replace the transcendental centre `q` by many algebraic parameter
centres in the Zariski-dense set `V(overline(Q))`, obtain arithmetic
determinants there, and use analytic continuation or a zero estimate to
transport them back to `q` while retaining the collision gain
`M_H^2/G_H asymp M_HH`?

There is one strict positive statement:

> If the determinants at the algebraic centres are specializations of one
> rational function `Delta_H in overline(Q)(V)`, then one good algebraic
> specialization proves `Delta_H` is not identically zero.  Genericity of
> `q` then gives `Delta_H(q) != 0` whenever `q` avoids its denominator.

This transfers **qualitative nonvanishing**.  It gives no lower bound for
`|Delta_H(q)|`, no comparison with the arithmetic heights of the algebraic
specializations, and no preservation of the row-type collision.  Under the
present hypotheses, multiple algebraic centres therefore cannot replace
the transcendental selected centre in Philippon's inequality.

## 2. What Zariski density really proves

Suppose a bounded-degree matrix `M_H(Q)` has entries in
`overline(Q)(V)` and let `Delta_H(Q)` be a fixed square minor.  If there is
an algebraic point `a` outside all poles with

\[
                         \Delta_H(a)\ne0,                \tag{2.1}
\]

then `Delta_H` is a nonzero rational function.  Since `q` is
`overline(Q)`-generic on `V`,

\[
                         \Delta_H(q)\ne0.                \tag{2.2}
\]

This argument is algebraic; analytic continuation is unnecessary.  It is
also the maximum conclusion available from density alone.  Neither (2.1)
nor (2.2) compares the absolute values at `a` and `q`.

If different centres use different selected minors, density proves even
less.  Cauchy--Binet transport can replace one minor by a sum of many
minors, and nonzero summands can cancel at `q`.  A common universal minor,
or a determinant-line identity, must be fixed before specialization.

## 3. A degree-one obstruction to every qualitative zero estimate

The failure of a quantitative lower bound occurs already on
`V=A^1`.  Let

\[
       \xi=\sum_{k\ge1}10^{-k!},\qquad
       a_N=\sum_{k=1}^N10^{-k!}={p_N\over Q_N},
       \qquad Q_N=10^{N!}.                              \tag{3.1}
\]

The point `xi` is transcendental, hence `overline(Q)`-generic on `A^1`.
Define the primitive integral linear polynomial

\[
                         P_N(X)=Q_NX-p_N.                \tag{3.2}
\]

At the two fixed algebraic centres `0` and `1`, both `P_N(0)` and
`P_N(1)` are nonzero integers.  Nevertheless

\[
 0<|P_N(\xi)|
   =Q_N|\xi-a_N|
   <2Q_N^{-N}.                                          \tag{3.3}
\]

Thus a family of `1 by 1` arithmetic determinants can have excellent
nonvanishing at fixed algebraic centres and be smaller at the generic
transcendental point than any prescribed power of its height.

Every `P_N` has degree one and one simple zero.  Hence a zero theorem that
bounds degree, number of zeros, or multiplicity is fully satisfied and
still gives no separation of that zero from `xi`.  A lower bound in (3.3)
would be a transcendence measure for the selected point, not a consequence
of analytic continuation or Zariski density.

The same example also explains the analytic issue.  The maximum principle
transports upper bounds, not lower bounds for a nonzero holomorphic
function.  A lower bound at `q` would require a zero-free connecting domain
and quantitative boundary control; those are precisely the missing
isolation and conditioning data of Notes 1400 and 1406.

## 4. Multiple centres dilute the collision unless types are identified

For one centre, determinant antisymmetry gives the occupancy estimate

\[
        \sum_{\alpha=1}^{G_H}{n_\alpha\choose2}
             \ gtrsim\ {M_H^2\over G_H}
             \ \asymp\ M_HH.                           \tag{4.1}
\]

Let `J_H` algebraic centres be used.  If translated rows at distinct
centres are not tests of the same analytic vector function, the centre is
part of the type label.  There are now `J_HG_H` possible types.  Splitting
the original `M_H` rows among them yields only

\[
             \sum_{c,\alpha}{n_{c,\alpha}\choose2}
             \ \gtrsim\ {M_H^2\over J_HG_H}
             \ \asymp\ {M_HH\over J_H}.                \tag{4.2}
\]

The full collision scale survives only for `J_H=O(1)`.  But a general
parameter polynomial of degree `E_H` in `d` variables needs at least

\[
                         {E_H+d\choose d}               \tag{4.3}
\]

unisolvent values or jets.  When `E_H` grows, parameter-jet completion and
the one-power analytic type drop are incompatible unless there is an
additional low-dimensional representation or equivariance theorem.

One can instead repeat all `M_H` rows at each centre.  Then there are
`J_HM_H` rows and `J_HG_H` types, so the collision per row remains of order
`H`.  The resulting arithmetic object is a product or norm over the
centres.  It is not `Delta_H(q)`, and Note 1414 shows that taking its norm
does not improve the order/height ratio.  Replication therefore preserves
a local collision while abandoning the selected value it was meant to
control.

## 5. Algebraic centres are on different exponential leaves

In one copy of `G_a times G_m`, the logarithmic leaves have analytic first
integral

\[
                         c(x,y)=y e^{-x}.                \tag{5.1}
\]

The distinguished exponential graph is the leaf `c=1`.  If `(a,b)` has
algebraic coordinates and lies on this leaf, then `b=e^a`; by
Hermite--Lindemann this forces `a=0`, `b=1`.  Thus, apart from the identity,
the dense algebraic points of `V` lie on different leaves from the selected
exponential point.

Leafwise translation at two such centres produces functions depending on
different values of (5.1).  Without a global balanced-character identity,
they are different analytic row types.  Continuing them transversely
mixes the type filtration and introduces exactly the centre label counted
in (4.2).  A zero estimate on `V` does not identify these functions.

## 6. The exceptional positive transport theorem

There is an exact situation in which a centre can be removed.  Let `E` be
a finite-dimensional translation-stable polynomial space and use a
complete consecutive jet block.  For `E=F[X]_{<r}`, put

\[
 J(c)_{i,j}=\left.{d^i\over dX^i}X^j\right|_{X=c},
                         \qquad0\le i,j<r.              \tag{6.1}
\]

Taylor translation gives

\[
                         J(q)=T(q-c)J(c),                \tag{6.2}
\]

where `T` is triangular unipotent.  Hence

\[
                         \det J(q)=\det J(c)
                           =\prod_{j=0}^{r-1}j!.         \tag{6.3}
\]

The same holds type by type for complete jet blocks.  If all torus
characters also have total weight zero, one obtains the centre-independent
balanced Wronskian of Note 1389.  This genuinely preserves both
nonvanishing and repeated-degree collision.

But (6.2)--(6.3) require all of the following:

1. one global translation representation on the column space;
2. complete consecutive jet blocks, not a selected defect minor;
3. a common analytic leaf, or cancellation of every leaf character;
4. a determinant of total character zero.

When these conditions hold, the determinant is already a constant
arithmetic invariant and multiple algebraic centres add nothing.  The
current defect packet has no proved translation closure, its kernel minors
can mix characters as in Note 1407, and its algebraic centres are not on
the selected leaf.  The exceptional theorem therefore does not apply to
the proposed parameter completion.

## 7. Exact feasibility boundary

Algebraic parameter centres can replace `q` only if one proves one of the
following genuinely new statements:

* a balanced, translation-equivariant determinant identity reducing the
  entire family to a centre-independent constant;
* a fixed-dimensional parameter representation, so `O(1)` algebraic jets
  are unisolvent for every `H` and do not enlarge the type count;
* a quantitative transcendence measure separating `q` from every relevant
  determinant divisor, together with a bounded-condition transport that
  preserves the separated-weight type filtration.

Zariski density proves none of these.  Analytic continuation proves only
identity/nonidentity, and ordinary zero estimates prove only multiplicity
or counting.  Therefore the proposed multicentre replacement transfers
qualitative nonvanishing but does not supply the arithmetic lower bound or
the `H^(m+1)/H^m` collision needed by Philippon.

## 8. Verification

`tools/check-algebraic-centre-collision-transfer.py` verifies the exact
Liouville linear-polynomial bound, nonzero integral values at two fixed
algebraic centres, the `1/J_H` collision dilution, the replication ledger,
and the unipotent complete-jet transport identity (6.2)--(6.3).

