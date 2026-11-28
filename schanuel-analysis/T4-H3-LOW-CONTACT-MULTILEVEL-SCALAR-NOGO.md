# Low-contact multilevel scalar carriers: composition and capacity no-go

Date: 2026-11-28

## 0. Verdict

Splitting a positive contact fraction into levels `c_l -> 0` does not create
a scalar low-height window if the final auxiliary object is flattened to one
normalized Hermite--Pade carrier.  The tempting local ledger

\[
 \sum_l G(c_l),\qquad
 G(c)=c\operatorname{atanh}c+\frac12\log(1-c^2),    \tag{0.1}
\]

is not the capacity of the final scalar object.  For additive contact on the
same carrier the final cost is

\[
 G\!\left(\sum_l c_l\right),                        \tag{0.2}
\]

and its recombination penalty obeys

\[
 G\!\left(\sum_lc_l\right)-\sum_lG(c_l)
 \ge\sum_{l<k}c_lc_k.                               \tag{0.3}
\]

Hence even `c_l=C/L` has global cost `G(C)`, although its false local ledger
tends to zero like `C^2/(2L)`.  Direct sums and order-multiplying
substitutions fare no better: their effective contact fractions tend to
zero when every local contact fraction does.

```text
SAME_CARRIER_CONTACT_LAW:                         ADDITIVE
SAME_CARRIER_CAPACITY_LAW:                        G_OF_SUM_NOT_SUM_OF_G
DIRECT_SUM_LOW_CONTACT_MACROSCOPIC_EFFICIENCY:    IMPOSSIBLE
SUBSTITUTION_LOW_CONTACT_MACROSCOPIC_EFFICIENCY:  IMPOSSIBLE
FLATTENED_SCALAR_MACROCONTACT_WITH_HEIGHT_o_Q:    IMPOSSIBLE
SUBMACROSCOPIC_CONTACT_CAPACITY_WINDOW:            NOT_EXCLUDED_BUT_INSUFFICIENT
SCHANUEL_PROVED:                                   FALSE
```

Here “macroscopic contact” means `N/Q >= rho` for a fixed `rho>0`, where
`Q` is the final scalar coefficient dimension.  This is the contact scale
used by the failed half-quadratic carrier and by a dimension-counting zero
estimate.  Merely requiring `N -> infinity` is strictly weaker.

## 1. Single-level rate

For an `m` by `d` scalar rectangle of dimension `Q=md` and contact order
`N~cQ`, the rectangular capacity theorem gives

\[
 \log H\ge (G(c)-o(1))Q                              \tag{1.1}
\]

for fixed `0<c<1`.  The rate has

\[
 G(0)=G'(0)=0,\qquad G'(c)=\operatorname{atanh}c,
 \qquad G''(c)=\frac1{1-c^2}\ge1,                  \tag{1.2}
\]

and

\[
 G(c)=\frac12c^2+\frac1{12}c^4+O(c^6).             \tag{1.3}
\]

The quadratic small-contact law is what makes a many-level split appear
promising.

## 2. Same-carrier refinement: gains add, capacity recombines

Suppose level `l` raises the vanishing order by `Delta N_l=c_l Q` without
changing the final scalar coefficient space.  Contact orders add:

\[
 N_{\rm final}=\sum_l\Delta N_l,qquad
 C=\frac{N_{\rm final}}Q=\sum_lc_l<1.              \tag{2.1}
\]

Once the levels are flattened, however, the output is simply one scalar
carrier of contact fraction `C`.  Applying (1.1) to that output gives

\[
 \log H_{\rm final}\ge(G(C)-o(1))Q.                \tag{2.2}
\]

This statement is independent of intermediate coefficient cancellations or
of how a level is normalized.

The exact recombination penalty follows from (1.2).  For `a,b>=0` and
`a+b<1`,

\[
 \begin{aligned}
 G(a+b)-G(a)-G(b)
 &=\int_0^a\int_0^bG''(u+v)\,dv\,du\\
 &\ge ab.
 \end{aligned}                                      \tag{2.3}
\]

Iteration proves (0.3).  In particular, if `max_l c_l ->0` while
`sum_l c_l -> C>0`, then

\[
 \sum_lG(c_l)\longrightarrow0,qquad
 G\!\left(\sum_lc_l\right)\longrightarrow G(C)>0. \tag{2.4}
\]

Indeed `G(x)<=x^2/(2(1-x^2))`, so the first limit follows from
`sum c_l^2 <= (max c_l) sum c_l`.  The missing mixed terms are not an
arithmetic defect; they are the real-place scalar capacity interaction.

## 3. Disjoint levels: dimensions and contacts both add

If levels retain disjoint coefficient blocks, then

\[
 Q_{\rm final}=\sum_lQ_l,qquad
 N_{\rm final}=\sum_lc_lQ_l,qquad
 C_{\rm final}
 =\frac{\sum_lc_lQ_l}{\sum_lQ_l}.                  \tag{3.1}
\]

Therefore

\[
 C_{\rm final}\le\max_lc_l.                        \tag{3.2}
\]

If all local rates tend uniformly to zero, the aggregate contact fraction
also tends to zero.  Disjoint levels can retain their small local capacity
cost only by giving up macroscopic contact.

For products of scalar auxiliary functions the vanishing orders likewise
add exactly, while exponent-node and polynomial-degree supports add by
Minkowski sum.  After collecting equal monomials, the resulting scalar
function again falls under the dichotomy: either its final contact fraction
vanishes, or the final scalar capacity (1.1) is extensive.  Coefficient
cancellation during convolution cannot evade a lower bound applied to the
flattened output itself.

## 4. Order-multiplying substitution: efficiencies multiply

For genuine nested substitution, if an outer scalar germ has order `N_1`
in its argument and the inner germ has order `N_2` in `z`, then

\[
 \operatorname{ord}_0(F_1\circ F_2)=N_1N_2.        \tag{4.1}
\]

In the natural tensor capacity ledger, coefficient dimensions multiply as
well.  Iterating gives

\[
 Q_{\rm final}=\prod_lQ_l,qquad
 C_{\rm final}=\prod_lc_l.                          \tag{4.2}
\]

Thus `c_l ->0` cannot produce a fixed positive final contact fraction.  If
the substitution is subsequently compressed to a smaller scalar support,
then its actual final `N/Q` must be recomputed; a positive limiting value
again triggers (1.1).  Formula (4.2) is therefore the favorable uncompressed
case, not an extra obstruction assumption.

Coefficient heights under substitution obey a weighted additive upper
ledger of the form

\[
 h(F_1\circ F_2)
 \le h(F_1)+\deg(F_1)h(F_2)+O(\deg(F_1)\deg(F_2)),  \tag{4.3}
\]

but this does not repair the multiplicative loss of contact efficiency.

## 5. Complete scalar dichotomy

Consider any multilevel construction whose final output is one normalized
scalar rectangular Hermite--Pade relation of dimension `Q` and order `N`.
Put `C=N/Q`.

* If `liminf C>=rho>0`, the final-object capacity theorem gives
  `log H >= (G(rho)-o(1))Q`; hence `log H=o(Q)` is impossible.
* If the construction keeps the local capacity density small by forcing
  `C->0`, it loses macroscopic contact and leaves `Q-N=(1-o(1))Q`
  unconstrained scalar directions.

This proves that there is no parameter interval with both macroscopic total
contact and `o(Q)` height inside the flattenable scalar class.  The result
does not assume that local heights add, and so it survives cancellations
between levels.

There is a genuinely submacroscopic capacity-compatible regime.  For
example, formally taking `C=Q^(-1/3)` gives

\[
 N=Q^{2/3}\to\infty,qquad QG(C)\sim\frac12Q^{1/3}=o(Q). \tag{5.1}
\]

This is not an existence theorem for integral approximants, and it is not
enough for the dimension-scale zero estimate.  Accumulating enough such
increments on one scalar output returns to Section 2 and restores `G(C)`.

## 6. Architectural consequence

A useful multilevel construction must stop being one flattenable scalar
relation before its contact becomes macroscopic.  At least one of the
following must occur:

1. several anchors remain coupled and the endpoint pairing is signed or
   matrix-valued;
2. the final object is a determinant/exterior power whose zero order grows
   without a scalar dimension-proportional capacity;
3. a zero estimate consumes submacroscopic contacts from different objects
   without concatenating them into one scalar coefficient space.

Merely splitting the scalar contact into more theta levels cannot work.

## 7. Reproduction

Run

```powershell
python computations/check_t4_h3_low_contact_multilevel_scalar.py
```

The checker verifies the exact direct-sum and substitution ledgers,
superadditivity samples, equal-mesh collapse of the false local budget, and
the submacroscopic scaling example.  The no-go theorem itself is the convex
capacity argument above and uses no large matrix computation.
