# Mesoscopic local packets and the rank-one spanning criterion

Date: 2026-11-28

## 0. Verdict

For the literal raw-derivative jet matrix

```text
J[h;(i,j)]=(h)_i j^(h-i),
0<=h<T, 0<=i<m, 0<=j<W,
```

the Bombieri--Vaaler product estimate does give many integral vectors at the
rank-one target scale.  Put

```text
V_W=ker_Z(J),  d_W=mW-T,
P_W=(2^d_W/vol(B_2^d_W)) covol(V_W),
H_N=exp(log(covol(L_B))/d_B+N/log N).
```

If `U_W(H_N)` is the rational span of all `v in V_W` with
`||v||_2<=H_N`, then

```text
codim_(V_W,Q) U_W(H_N) <= log P_W/log H_N.          (0.1)
```

At the active schedule

```text
m=N^(6/5+o(1)), T=N^(27/20+o(1)),
W=N^(11/20+o(1)), log P_W=N^(27/10+o(1)),
```

this is at most `N^(17/10+o(1))`.  In particular the first `m`
successive minima satisfy

```text
log lambda_m(V_W)
 <=log P_W/(d_W-m+1)=N^(19/20+o(1)).                (0.2)
```

Thus every stationary mesoscopic packet contains at least `m` independent
integral vectors with

```text
max log ||v||_2
 <=log(covol(L_B))/d_B+o(N).                        (0.3)
```

This is a genuine positive result.  It does **not** yet prove that the
translations of those vectors rationally span the global literal kernel.
The remaining assertion is an exact block-Toeplitz controllability condition,
not another covolume estimate.

Write a packet vector as the polynomial column

```text
c(X)=(sum_(j<W)c_(i,j)X^j)_(0<=i<m).
```

The jet condition is

```text
ord_(z=0) sum_(i<m) z^i c_i(exp z) >= T.            (0.4)
```

Translation of the window by `s` is exactly multiplication by `X^s`.
For a short packet family `u_1,...,u_r`, let `Toeplitz_B(u)` be the matrix
whose columns are all allowed shifts `X^s u_a`, `0<=s<=B-W+1`, embedded in
the global coefficient rectangle.  Then the desired rank-one supplier is
equivalent to

```text
rank_Q Toeplitz_B(u)=d_B=m(B+1)-T.                  (0.5)
```

The already proved local-window generation theorem says (0.5) when the
whole `V_W` is used.  Equations (0.1)--(0.3) do not say it after `V_W` is
replaced by its short subspace.  A subspace can contain many independent
short vectors while omitting a polynomial channel.  A non-reflection-stable
selection can also omit a terminal boundary shift.  Hence average covolume
has not been substituted for a maximum norm:
the maximum bound is proved only on the displayed short subspace, while
(0.5) remains open.

```text
LOCAL_SHORT_SUBSPACE_CODIMENSION_BOUND:             PROVED
M_INDEPENDENT_TARGET_SCALE_LOCAL_VECTORS:           PROVED
FULL_LOCAL_KERNEL_NEEDED_FOR_GLOBAL_SPAN:           FALSE
FULL_LOCAL_WINDOW_TRANSLATES_SPAN_GLOBAL_KERNEL:    PROVED
SHORT_PACKET_GLOBAL_SPAN_EQUIVALENT_TO_TOEPLITZ_RANK: PROVED
BV_PRODUCT_IMPLIES_SHORT_PACKET_TOEPLITZ_RANK:      FALSE
SHORT_SPACE_IS_WINDOW_REFLECTION_INVARIANT:         PROVED
ZK_F_T_MINUS_K_PROPER_STABLE_CHANNEL:               PROVED
Z_W_A_REFLECTION_CLOSURES_FORCE_FULL_CHANNEL_RANK:  FALSE
FILTRATION_BREAKING_B_OPERATOR_PRESERVES_F_T:       PROVED
B_ITERATION_BUDGET_CLOSES_CURRENT_MISSING_CHANNELS: FALSE
M_X_DELTA_R_SUBLINEAR_SPECTRAL_BREAKER:             IMPOSSIBLE
ACTIVE_SHORT_PACKET_TOEPLITZ_CONTROLLABILITY:       OPEN
ACTIVE_RANK_ONE_NEAR_SEMISTABILITY:                 OPEN
SCHANUEL_PROVED:                                    FALSE
```

## 1. Product-to-short-subspace lemma

Let `1<=lambda_1<=...<=lambda_d` be the Euclidean successive minima of an
integral lattice and suppose

```text
product_(a=1)^d lambda_a <= P.                      (1.1)
```

For `H>1`, put

```text
r_H=dim_Q span_Q{v in L: ||v||_2<=H}.
```

If `r_H<d`, then `lambda_(r_H+1)>H`, and monotonicity gives

```text
P>=product lambda_a>H^(d-r_H).
```

This proves (0.1), with an immaterial endpoint rounding.  More generally,

```text
lambda_q^(d-q+1)<=P.                                (1.2)
```

because every minimum from `q` through `d` is at least `lambda_q`.
For the Euclidean ball, Minkowski's second theorem gives the rigorous
product constant

```text
P_W=(2^d_W/vol(B_2^d_W)) covol(V_W),
covol(V_W)=sqrt(det(JJ^t))/Delta_T(J).               (1.3)
```

where `Delta_T` is the gcd of the maximal minors.  Taking `q=m` proves
(0.2).  Here

```text
log(2^d_W/vol(B_2^d_W))=O(d_W log(d_W+1)),          (1.4)
```

whose power `7/4` is below the covolume-log power `27/10`; hence it changes
neither (0.2) nor any later exponent.  Equivalently one may apply the
Bombieri--Vaaler height product in the sup norm and then pay the standard
Euclidean norm comparison.  Since the right side of (0.2) has power
`19/20<1`, it is of the
form required in (0.3).  This argument produces `m` independent integral
vectors; it does not claim a basis and does not use the false implication
`lambda_d<=covol(V_W)^(1/d_W)`.

With the more permissive but still legal defect `N/log N`, (0.1) gives

```text
k_N:=codim U_W(H_N)<=N^(17/10+o(1)).                (1.5)
```

Thus almost all local directions are short when `beta>1/2`.  This sharpens
the earlier statement that one short vector per packet is insufficient.

## 2. Exact shift-module formulation

Define

```text
M_T={c(X) in Q[X]^m:
     ord_0 sum_i z^i c_i(exp z)>=T}.                (2.1)
```

It is a `Q[X]`-submodule: multiplication by `f(X)` multiplies the analytic
expression by `f(exp z)` and cannot lower its zero order.  It has rank `m`;
the jet quotient has rational dimension `T`.  The degree-`<W` part of
`M_T` is exactly `V_(W),Q` under the coefficient identification.

Let `U subset V_(W),Q`.  For a global last node `B`, define

```text
S_B(U)=sum_(s=0)^(B-W+1) X^s U.                    (2.2)
```

Every summand lies in the global kernel.  Consequently

```text
S_B(U)=ker_Q J_(m,B+1,T)
 iff dim_Q S_B(U)=m(B+1)-T,                         (2.3)
```

which is exactly (0.5).  This is the finite, boundary-correct statement.
Passing only to the infinite module can lose terminal shifts.

If `G(X)` is a polynomial basis of `M_T` and the columns of `U` are written
as `G(X)H(X)`, then a necessary infinite-window condition is that `H` have
full row rank over `Q(X)`.  Equality `Q[X]U=M_T` is equivalent to the gcd of
its maximal minors being a nonzero constant.  Even this right-unimodularity
condition must be supplemented by the finite degree coverage in (2.3).
The missing theorem can therefore be stated without HN terminology:

> At the active scales, the degree-`<W` integral vectors of norm at most
> `H_N` contain a finite family whose truncated shift matrix has rank `d_B`.

This is strictly weaker than bounding the last minimum of one local window,
because different translates may supply different global directions.

There is one useful structure beyond dimension.  Define the window
reflection

```text
(Rc)_(i,j)=(-1)^i c_(i,W-1-j).                      (2.4)
```

It is an integral Euclidean isometry, and

```text
E_(Rc)(z)=e^((W-1)z) E_c(-z).                       (2.5)
```

It therefore preserves `V_W`, zero order, and norm.  The canonical space
`U_W(H)` spanned by **all** short vectors is consequently reflection
invariant.  This automatically rules out some purely one-sided choices, but
it does not exclude a common polynomial factor or a missing matrix channel.

## 3. Why the present dimension estimate does not force controllability

For any polynomial subspace `U` of degree `<W`, if its `Q(X)`-span has rank
`rho`, then

```text
dim_Q U<=rho W.                                     (3.1)
```

Combining this only with (1.4) gives

```text
m-rho <=ceil((T+k_N)/W).                            (3.2)
```

At `W=N^(11/20+o(1))`, the bound on the possibly missing channel count has
power

```text
max(27/20-11/20,17/10-11/20)=23/20.                (3.3)
```

This is below the total channel power `6/5=24/20`, but is not zero.  After
allowing `B=N^(3/5+o(1))` shifts, the naive unresolved dimension again has
power `23/20+3/5=7/4`, the full ambient-kernel power.  Therefore neither
dimension counting nor continuity of the windows proves (0.5).  One needs
a literal jet-specific PBH/Popov/Toeplitz determinant, or a recursive theorem
showing that the omitted channels are supplied at another window scale.

## 4. Two exact failures of the automatic inference

Take the literal evaluation jet with

```text
m=1, T=1, W=3, B=5.
```

The local kernel consists of polynomials divisible by `X-1` and has basis

```text
u_0=X-1,  u_1=X(X-1).                               (4.1)
```

Both are primitive integral vectors of norm `sqrt(2)`.  All allowed shifts
of both vectors have rank five, equal to the global kernel dimension, so the
proved whole-window generation statement is visible exactly.

First, the shifts of `u_0` alone have rank four.  The vector `u_0` already
generates the full infinite ideal `(X-1)` over `Q[X]`, is primitive, is as
short as possible, and supplies the required one independent vector
`m=1`; it nevertheless misses the last finite boundary direction because a
width-three packet may be shifted only through `B-W+1`.

Second, take the reflection-invariant one-dimensional packet

```text
U_bad=span_Q{X^2-1}=span_Q{(X-1)(X+1)}.             (4.2)
```

Its primitive generator again has norm `sqrt(2)`, and reflection changes it
only by sign.  Its allowed shifts still have rank four rather than five,
now because the extra factor `X+1` omits a genuine polynomial channel.  Thus
even reflection invariance, `m` independent target-scale vectors, and
stationary continuous translation do not force (0.5).

These examples do not refute the active claim: the full short space in this
small example contains both (4.1) and repairs both defects.  They refute the
proposed automatic implication from a BV dimension/minimum statement to
global rational spanning.  The exact extra datum is the truncated Toeplitz
rank (0.5); for the canonical all-short space it remains a literal
jet-specific question.

## 5. The natural operator closures still allow proper channels

The canonical short spaces have more structure than reflection.  In the
unbounded bivariate polynomial model, multiplication by `Z` and `W`
preserves or raises origin order.  Also put

```text
D=Z(partial_Z+W partial_W),  A_T=D-T.                (5.1)
```

If `f(z)=P(z,exp z)=z^T g(z)`, then

```text
(A_TP)(z,exp z)=z f'(z)-T f(z)=z^(T+1)g'(z).        (5.2)
```

Thus `A_T` maps `F_T` into `F_(T+1)`, with coefficient norm growth only
polynomial in the degrees.  On a fixed additive box, `A_T` may create the
next `Z`-layer, so this is a compatible map between successive boxes rather
than an endomorphism after silently discarding the top layer.

These closures do not force full `Q(W)`-rank.  For every `0<=k<m`, define

```text
C_k(m,W,T)=Z^k F_(T-k)(m-k,W) subset F_T(m,W).      (5.3)
```

This is a literal proper channel of `Q(W)`-rank `m-k`.  It is stable under
`Z` and `W`, stable under window reflection, and satisfies the exact
intertwining identity

```text
A_T(Z^k Q)=Z^k A_(T-k)(Q).                          (5.4)
```

Whenever the displayed jet matrices have full row rank, its local dimension
and codimension are

```text
dim C_k=(m-k)W-(T-k),
codim_(F_T) C_k=k(W-1).                             (5.5)
```

Consequently a short subspace with the currently proved codimension
`k_N=N^(17/10+o(1))` could, without contradicting any of these closures, lie
in a channel with

```text
k<=k_N/(W-1)=N^(23/20+o(1)).                        (5.6)
```

This exactly matches the missing-channel exponent in (3.3).  Hence adding
`Z`, `W`, `A_T`, and reflection closure does not improve the dimensional
argument to controllability.  A successful theorem must prove that the
**canonical norm cutoff** is not trapped in any nonzero additive-order
filtration (5.3), or must couple the quotient channels by an operator which
does not preserve that filtration.

There is a natural filtration-breaking operator.  Put

```text
delta=partial_Z+X partial_X,
B=(X-1)delta.                                       (5.7)
```

Here `X` is the spectral polynomial variable.  Evaluation gives

```text
(BP)(z,exp z)=(exp z-1) d/dz[P(z,exp z)].           (5.8)
```

Thus `B:F_T(m,W)->F_T(m,W+1)` exactly.  Moreover

```text
B(Z^kQ)=k Z^(k-1)(X-1)Q+Z^k(X-1)delta Q,            (5.9)
```

so it genuinely lowers the additive filtration unless the leading term
vanishes.  Its coefficient norm grows by only a polynomial factor per
application.

This does not yet close the active gap.  Each application consumes one
spectral degree and lowers at most one `Z`-layer.  The present dimension
bound permits

```text
k=N^(23/20+o(1))                                    (5.10)
```

missing layers, whereas the whole mesoscopic spectral width has only power
`11/20` (and the global spectral width only `3/5`).  In addition, `k`
polynomial operator losses cost `Omega(k log N)`, not `o(N)`.  Therefore
`B` can repair a thin omitted filtration but cannot be iterated far enough
under the current codimension estimate.  A useful upgrade would need either
a much smaller initial missing-channel bound, or a divided/high-order
filtration breaker whose spectral degree and norm cost are sublinear in the
number of layers lowered.

The most direct high-order version is impossible.  Consider

```text
M(X) delta^r.                                       (5.11)
```

Applied to arbitrary `f(z)=z^Tg(z)`, the `r`-th total derivative can have
exact order `T-r`.  Therefore preservation of `F_T` for every `g` requires

```text
ord_(z=0) M(exp z)>=r.                              (5.12)
```

Since `exp z-1` is a local parameter, (5.12) is equivalent to

```text
(X-1)^r divides M(X),                               (5.13)
```

and hence `deg M>=r`.  Divided derivatives may improve coefficient size but
do not change this spectral-degree lower bound.  Thus no operator of the
form (5.11) lowers `r` layers at sublinear spectral cost.  A genuinely new
breaker would have to use matrix coupling between additive layers, quotient
cancellation specific to the literal kernel, or non-polynomial data whose
finite-place cost is separately controlled.

## 6. Consequence for the Schanuel route

The local-packet idea has improved the open target.  It is no longer
necessary to prove near-semistability, a short basis, or the last minimum of
every stationary window.  It suffices to prove (0.5) for vectors in the
already large short subspace `U_W(H_N)`.  Possible tools are:

1. a PBH observability theorem excluding a polynomial channel orthogonal to
   all target-scale local relations;
2. a shifted-Popov minimal-basis theorem with a norm cutoff, including both
   boundary Forney indices;
3. a multiscale window recursion which uses a second width to fill the
   at-most `(T+k_N)/W` missing channels.

None of these is currently proved for the literal active jet matrix.  Hence
the packet construction is a sharper reduction, not yet a proof of the
rank-one inequality or of Schanuel's conjecture.

## 7. Reproduction

Run

```powershell
python computations/check_t4_mesoscopic_local_packet_rational_span.py
```

The checker verifies exact whole-window generation on small literal jet
matrices, the truncated-Toeplitz boundary counterexample, the product-tail
lemma on exhaustive monotone samples, the proper stable channel (5.3), the
intertwining (5.4), the filtration-breaking identity (5.8), and every active
exponent comparison used above.
