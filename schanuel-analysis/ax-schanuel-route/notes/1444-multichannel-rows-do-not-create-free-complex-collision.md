# Multichannel rows do not create free complex collision

## 1. Channel-labelled terminal rows

Fix one terminal group (the labels `a` or `beta` are suppressed).  Let a
channel `c` supply an analytic row-vector series

\[
                         F_c(t)=\sum_{k\geq0}v_{c,k}t^k,
                         \qquad v_{c,k}\in E,           \tag{1.1}
\]

where `E` is the source-column space.  A row `(c,s)` is the coefficient
vector `v_(c,s)`.  Several channels may use the same coefficient order
`s`.

For selected channels `c_1,...,c_m` and nonnegative radius weights
`lambda_1,...,lambda_m`, define the collision support function

\[
 \mathcal C(\boldsymbol\lambda)=
 \min\left\{\sum_{r=1}^m k_r\lambda_r:
 v_{c_1,k_1}\wedge\cdots\wedge v_{c_m,k_m}\ne0\right\}. \tag{1.2}
\]

If no such wedge exists, the corresponding channel packet has zero rank.
For a common radius, put `lambda_r=1`; then (1.2) is the first total degree
in the exterior series with **independent variables**

\[
                         F_{c_1}(t_1)\wedge\cdots\wedge F_{c_m}(t_m). \tag{1.3}
\]

This, rather than the pointwise wedge with all `t_r=t`, is the collision
order available to a triangle-norm/Cauchy argument.

## 2. Multichannel Cauchy ledger theorem

Suppose the selected coefficient rows are independent:

\[
                         v_{c_1,s_1}\wedge\cdots\wedge v_{c_m,s_m}\ne0. \tag{2.1}
\]

Then `(k_1,...,k_m)=(s_1,...,s_m)` is one feasible tuple in (1.2).  Hence,
for every nonnegative radius vector,

\[
 \boxed{\mathcal C(\boldsymbol\lambda)
        \leq\sum_{r=1}^m s_r\lambda_r.}               \tag{2.2}
\]

The right side is exactly the coefficient-extraction exponent.  Therefore
the net complex collision credit is never positive.  With a common radius,

\[
                         \mathcal C(1,\ldots,1)\leq\sum_rs_r. \tag{2.3}
\]

This is the multichannel version of Note 1443, and it permits repeated
orders.  It is an exact support inequality, not an asymptotic estimate.
Summing (2.2) over terminal groups gives the same result for a complete
determinant term.  Tail powers and source growth remain separate charges.

Cancellation among different tuples of the same total degree can raise
the order of the single-variable specialization `t_1=...=t_m`.  A
triangle-norm estimate cannot claim that cancellation as forced smallness.
Using it would require a separate signed noncancellation/cancellation
identity and a new coefficient-extraction analysis.

## 3. The two honest channel regimes

### Independent terminal directions

If `F_1(0),...,F_m(0)` are independent, then

\[
                         \mathcal C=0.                 \tag{3.1}
\]

The repeated order `s=0` conditions may be independent, but there is no
cross-channel Taylor collision.  Channel dimension has supplied rank, not
vanishing.

### A common terminal direction

If channels have the same initial direction, their order-zero rows are
dependent.  For two identical series

\[
                         F_1(t)=F_2(t)=e_0+te_1+\cdots, \tag{3.2}
\]

the first nonzero coefficient wedge uses orders `0` and `1`; its collision
order is one.  The coefficient rows at `(s_1,s_2)=(0,1)` also cost one.
Using `(0,0)` gives determinant zero.

More generally, if several copies are literally identical and their first
`m` coefficient vectors are independent, the first exterior support uses
orders `0,...,m-1` and has order `binom(m,2)`.  Any nonzero selected row
packet supplies another feasible exterior support and must pay at least as
much in the precise weighted sense (2.2).

Repeated positive orders can be independent when channels split in higher
jets.  For example

\[
 F_1=e_0+te_1,\qquad F_2=e_0+te_2                  \tag{3.3}
\]

has independent `s=1` rows, but their extraction cost is two while the
first collision support has total degree one.  This is worse, not an
escape.

## 4. Why pointwise terminal lines are dangerous bookkeeping

Consider

\[
                         F_1(t)=F(t),\qquad
                         F_2(t)=(1+t)F(t).              \tag{4.1}
\]

The two vectors lie on the same line for every `t`, so the pointwise wedge
`F_1(t) wedge F_2(t)` is identically zero.  Nevertheless, if
`F(t)=e_0+te_1+...`, the coefficient rows of orders zero and one include

\[
                         e_0,\qquad e_1+e_0,            \tag{4.2}
\]

and are independent.  Calling the pointwise zero an “infinite collision
gain” would therefore be false.

The channel weight has mixed lower coefficient rows.  Triangularly
resolving those weights recovers the ordinary sequence `e_0,e_1,...`; the
required derivatives or weight jets pay the same order that makes the rows
independent.  Constant proportional weights give genuinely repeated rows
and determinant zero.  Nonconstant weights may restore rank, but then
(2.2) charges their jet order.

Thus forcing channels onto one terminal line has only two outcomes:

1. no distinguishing weight/derivative data: repeated rows and zero
   determinant;
2. distinguishing jet data: nonzero rows, with all collision credit paid
   by coefficient extraction.

## 5. The regular rank-r formula

There is a useful intermediate model.  Suppose the channel jet filtration
has at most `r` new independent directions per Taylor level:

\[
                         \dim E_{\leq q}\leq r(q+1),    \tag{5.1}
\]

and suppose the bound is attained regularly.  For `m` independent rows,
the sorted coefficient orders must then satisfy

\[
                         s_{k+1}\geq\left\lfloor{k\over r}\right\rfloor.
                                                               \tag{5.2}
\]

The balanced collision/extraction number is

\[
 \boxed{C_r(m)=\sum_{k=0}^{m-1}\left\lfloor{k\over r}\right\rfloor.} \tag{5.3}
\]

Indeed, at most `r` independent conditions can occur at each order.  The
cheapest order multiset is

\[
                         0^r,1^r,2^r,\ldots,           \tag{5.4}
\]

truncated after `m` entries, and its extraction sum is (5.3).  A regular
rank-`r` carrier frame has its first nonzero exterior support at exactly
the same number.  Hence its net surplus is zero.

For `r=1`, (5.3) is `binom(m,2)`: forcing all copies into one carrier line
requires distinct successive orders.  For `r>=m`, it is zero: independent
leading channels provide rank but no collision.

The qualification (5.1) matters.  Merely knowing that the order-zero
vectors have rank `r` does not prevent many channel derivatives from
creating more than `r` new directions at order one.  In that case the true
collision support is **smaller** than (5.3), which only makes the attempted
complex gain worse.  The unconditional statement remains (2.2).

## 6. Relation to multilevel theta lifting and multiplicity

A multilevel theta lift may overcome multiplicity through congruences,
Frobenius or Hecke operators, or an explicit `p`-adic valuation.  Such a
gain belongs to an arithmetic ledger.  Schematically, for a normalized
algebraic determinant `Delta`, it can prove

\[
                         v_p(\Delta)\geq M,             \tag{6.1}
\]

which contributes `M log p` in a product-formula or denominator/gcd
estimate.  It does not imply an additional complex Taylor order in
`|Delta|_infinity`.

Conversely, (1.2) concerns archimedean coefficient extraction and complex
Cauchy radii.  The two gains may be combined only after identifying the
same integral normalization of `Delta` and writing the full product-
formula ledger.  The same multiplicity cannot be counted once as
`p`-adic divisibility and again as complex collision.

Therefore a theta mechanism could still help the factorial-Schur
divisibility problem of Note 1433 or another arithmetic height bound.  It
does not by itself evade (2.2).  To do so, one needs either a proven
`p`-adic gain large enough in the separate arithmetic ledger or a genuinely
new complex functional not represented by coefficient rows of (1.1).

## 7. Minimal genuine escape mechanisms

Within ordinary channel-labelled coefficient extraction there is no
escape: nonzero determinant implies (2.2).  A genuinely new mechanism must
add information outside this support problem, such as

1. an arithmetic `p`-adic divisibility theorem for the normalized minor;
2. a signed identity that exploits cancellations before absolute values,
   with its own height control;
3. a nonlocal interpolation functional whose norm is smaller than the
   coefficient-functional norm; or
4. an algebraic relation coupling channels and reducing the source height
   without being a duplicate terminal row.

“Several independent conditions at the same coefficient order” alone is
not such a mechanism.  If their terminal directions are independent there
is no collision; if they collide, (2.2) pays for whatever higher-jet data
restores their independence.

`tools/check-multichannel-collision-ledger.py` verifies the model examples,
the weighted support inequality for exhaustive small coefficient arrays,
the identical-channel `binom(m,2)` law, the regular rank-`r` formula
(5.3), and the pointwise-line warning.
