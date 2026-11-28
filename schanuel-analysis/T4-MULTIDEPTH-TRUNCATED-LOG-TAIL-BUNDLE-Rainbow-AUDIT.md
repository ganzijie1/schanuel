# T4 multidepth truncated-log tail bundle and rainbow-pivot audit

Date: 2026-11-28

## 0. Verdict

Replacing fixed-depth `(BT_r)` by the full derivative-depth bundle gives a
genuine theorem on the actual deeper Roy-short kernel.

Let

```text
V=Q[Z,W]_(deg_Z<=A,deg_W<=B),
S=S_short subset Lambda_T,
K_A=S intersect Lambda_(T+A).                        (0.1)
```

For `0<=h<=A`, the literal split is

```text
Q_(h,T)(P;X)=J_(<h)A_h(P;X)+X^h E_h(P;X),
deg E_h<B.                                           (0.2)
```

The selected-level derivative-conormal theorem supplies `B+1` admissible
prime nodes `p` for which all rows `(p,h)`, `0<=h<=A`, form an invertible
packet on `V`.  On `Lambda_(T+A)` every clean term in (0.2) vanishes.
Consequently the pure boundary evaluation bundle

```text
mathcal E_A(P)=((p^h E_h(P;p))_(p,h))                (0.3)
```

is injective on `Lambda_(T+A)`, and hence on the actual `K_A`, regardless
of the position of `S_short`.

Partition the boundary labels by derivative depth.  Each depth block has
rank at most `B`.  A matroid-partition argument therefore extracts at least

```text
nu_bd >=ceil((dim K_A-B)/B)                          (0.4)
```

independent boundary rows with pairwise distinct positive depths.  At the
active CommonRoy scales,

```text
dim K_A=N^(9/5+o(1)),
nu_bd=N^(6/5+o(1)) >> r=N^(3/5+o(1)).                (0.5)
```

Thus the multidepth analogue of the boundary-tail gate is proved, including
ample rainbow rank surplus and same labelled prime rows.

It still does not prove a paired clean/boundary frame.  The clean rows at
distinct depths are triangularly independent if the corresponding next
origin jets survive on `S`.  No such flag-transversality theorem is known.
Indeed the current codimension bound permits

```text
S_bad=Lambda_(T+A),                                  (0.6)
```

which has codimension only `A=N^(6/5+o(1))` in `Lambda_T`, below the allowed
`C=N^(17/10+o(1))`.  On `S_bad`, the boundary bundle is injective and the
one-theta/derivative-conormal packet has maximal possible restricted rank,
but every clean row is zero.  This is a sharp literal no-go for deriving
paired pivots from the currently proved rank and codimension data.

The strongest valid endpoint is therefore conditional: multidepth boundary
rainbow rank is proved; pairing follows from a new next-jet flag survival
theorem or from the exact clean/boundary matroid-intersection min-max
inequalities on the actual `S_short`.

```text
FULL_DEPTH_BOUNDARY_BUNDLE_ON_LAMBDA_T_PLUS_A:       INJECTIVE
FULL_DEPTH_BOUNDARY_BUNDLE_ON_ACTUAL_K_A:            INJECTIVE
DISTINCT_DEPTH_BOUNDARY_INDEPENDENT_LABELS:          N^(6/5+o(1))
REQUIRED_BOUNDARY_LABELS:                            N^(3/5+o(1))
MULTIDEPTH_BOUNDARY_RANK_GATE:                       PROVED
SAME_LABEL_FINITE_FACTORS_RETAINED:                  TRUE_WITH_DEPTH_CHARGE
EXACT_ORDER_DERIVATIVE_CHAIN_FORCES_FIXED_E_R_RANK:  FALSE
GENERIC_EXACT_ORDER_CHAIN_FIXED_E_R_RANK:            POSITIVE_IN_TESTS_OPEN_GENERAL
CLEAN_NEXT_JET_FLAG_ON_ACTUAL_S_SHORT:               OPEN
SEPARATE_RANKS_FORCE_COMMON_CLEAN_BOUNDARY_SET:       FALSE
MULTIDEPTH_PAIRED_FRAME:                             CONDITIONAL
SCHANUEL_PROVED:                                     FALSE
```

## 1. Literal multidepth tail formula

Put `X=W-1` and

```text
ell_T(X)=sum_(1<=k<T)(-1)^(k-1)X^k/k,
u_i^(T)(X)=ell_T(X)^i mod X^T.                       (1.1)
```

If

```text
D^hP(Z,1+X)=sum_(i=0)^A Z^i q_(h,i)(X),
D=partial_Z+W partial_W,                             (1.2)
```

then

```text
Q_(h,T)(P;X)
 =X^(-(T-h))sum_(i=0)^A u_i^(T)(X)q_(h,i)(X).        (1.3)
```

For `P in Lambda_(T+A)` and `h<=A`, all next `h` origin jets vanish, so
(0.2) and (1.3) give

```text
E_h(P;X)
 =X^(-T)sum_(i=0)^A u_i^(T)(X)q_(h,i)(X).            (1.4)
```

This is the multidepth log-Toeplitz tail bundle.  The depth transition is
not a collection of unrelated maps: the invariant derivative gives

```text
D(Z^iW^j)=i Z^(i-1)W^j+j Z^iW^j,                    (1.5)
```

so the `q_(h,i)` form one block-Krylov/Forney orbit.  Formula (1.4) retains
the exact truncation boundary at every depth.

## 2. Injectivity after passing to the deep kernel

The proved selected-level theorem chooses `B+1` levels

```text
c_p=p+1,              N^3<p<2N^3,                   (2.1)
```

such that the square derivative-conormal stack

```text
(a_(c_p,T) R_(c_p)D^h)_(p,0<=h<=A)                 (2.2)
```

is invertible on `V`.  Primitive clearing only rescales all rows in one
node block by a nonzero rational number.

For `P in Lambda_T`, the literal divisibility identity identifies (2.2),
up to those nonzero row scalars, with

```text
p^(T-h)(J_(<h)A_h(P;p)+p^hE_h(P;p)).                (2.3)
```

On `Lambda_(T+A)`, the first term is zero for every `h<=A`.  Thus the
restriction of (2.2) is a nonzero diagonal row scaling of (0.3).  Since
(2.2) is injective on all of `V`, (0.3) is injective on
`Lambda_(T+A)` and on every subspace `K_A`.

This is the decisive difference from fixed-depth `(BT_r)`.  One fixed
`E_r` has target dimension only `B` and can be annihilated by a codimension-
`B` short subspace.  The full bundle is already injective before restriction,
so no orientation of `S_short` can kill a nonzero vector of `K_A`.

## 3. Rainbow compression by depth

Discard depth `h=0`, whose clean partner is identically zero.  This removes
at most `B` from the boundary rank.  Hence the positive-depth boundary rows
have total rank at least

```text
D_+=dim K_A-B.                                       (3.1)
```

Each depth class

```text
J_h={(p,h):p in Pcal}
```

has rank at most `B`, because it factors through `E_h(K_A) subset
Poly_(<B)`.

Let `I` be a maximum boundary-independent set using at most one row from
each depth, and put `nu=|I|`.  Every unused depth class lies in the closure
of `I`; otherwise one more row could be added.  The union of the `nu` used
depth classes has rank at most `nu B`.  Adding unused classes changes no
rank, so

```text
D_+<=nu B.                                           (3.2)
```

Equations (3.1)--(3.2) prove (0.4).  This is the relevant matroid-union /
partition compression: a large boundary rank cannot hide in fewer than
`D_+/B` derivative depths.

The dimension estimate is

```text
dim K_A
 >=dim Lambda_T-C-A
 =(A+1)(B+1)-T-C-A.                                  (3.3)
```

For

```text
A=N^(6/5+o(1)), B=N^(3/5+o(1)),
T=N^(27/20+o(1)), C=N^(17/10+o(1)),                  (3.4)
```

the leading term in (3.3) has exponent `9/5`; all subtractions are lower
power.  Division by `B` gives exponent `6/5`, proving (0.5).

## 4. Conditional clean pairing

For one label `(p,h)`, the clean row has the form

```text
L_(p,h)=sum_(0<=k<h)c_(h,k)p^k b_(T+k),
c_(h,h-1)!=0.                                       (4.1)
```

Suppose the next `A` jets

```text
(b_T,...,b_(T+A-1)):S -> Q^A                        (4.2)
```

are onto.  Any labels with pairwise distinct positive depths become clean-
independent after ordering them by depth: in the columns
`b_(T+h_i-1)` the matrix (4.1) is triangular with nonzero diagonal
`c_(h_i,h_i-1)p_i^(h_i-1)`.

Choose any `r` labels from the boundary rainbow set in Section 3.  Their
boundary rows are independent on `K_A`, while their clean rows are
independent on `S/K_A`.  The filtered common-label lemma then gives

```text
rank([L_I;R_I]|S)=2r.                                (4.3)
```

Full surjectivity in (4.2) is stronger than necessary.  The exact weakest
condition is the linear-matroid-intersection inequality between:

```text
M_L: independence of L_(p,h) on S/K_A,
M_R: independence of p^hE_h(-;p) on K_A.             (4.4)
```

The boundary theorem proves a large rainbow independent set in `M_R`; it
does not prove the ranks of `M_L` after restriction to `S`.

## 5. Sharp clean-flag no-go

Take

```text
S_bad=Lambda_(T+A).                                  (5.1)
```

Then

```text
codim_(Lambda_T) S_bad=A,                            (5.2)
```

assuming the next `A` origin rows have their usual full rank.  This is far
below the allowed short-space codimension `C` in (3.4).  On this literal
subspace:

```text
all L_(p,h)=0 for h<=A;
the boundary bundle (0.3) is injective;
the combined rows L+R have the same maximal restricted rank as R;
no nonempty clean/boundary paired frame exists.       (5.3)
```

Thus ambient invertibility, adaptive one-theta rank, full multidepth
boundary survival, many individually short vectors, and the codimension
bound are all logically compatible with complete clean failure.

A unit-coordinate scalable model makes the same point without height:

```text
V=U_clean direct_sum K,
Lambda_(T+A)=K,
S_bad=K,
L factors through U_clean,
R is injective on K.                                 (5.4)
```

Both summands have standard integral unit bases.  What is missing is not
another boundary-rank theorem but a theorem about the actual affine-box
short span's position in the next-jet flag.

## 6. Finite-factor ledger

At label `(p,h)`, retain the literal factorization

```text
Gamma_(p,h)=p^(T-h)(L_(p,h)+R_(p,h)),
R_(p,h)=p^hE_h(-;p).                                 (6.1)
```

For `r` selected labels of distinct depths `h_i`, the declared diagonal
gain is

```text
sum_i (T-h_i)log p_i.                                (6.2)
```

Do not count the additional `p_i^h_i` inside `R` as a second independent
owner without a local lattice theorem.

Unlike the common-depth Vandermonde design, the triangular clean minor in
(4.1) contains the same-node factors `p_i^(h_i-1)`.  Conservatively charging
this local nonprimitivity leaves at least

```text
sum_i (T-2h_i+1)log p_i                              (6.3)
```

before fixed factorial/content charges.  Since `h_i<=A=o(T)`, the loss is
subcritical.  With `r=N^(3/5+o(1))` and `log p_i=O(log N)`,

```text
main gain:       rT log N =N^(39/20+o(1)),
depth/pivot loss:rA log N =N^(9/5+o(1)),
margin:          39/20-9/5=3/20.                    (6.4)
```

This numerical margin is valid, but it cannot be used until the clean
matroid condition in Section 4 is proved on the same labels.  Primitive
row content, exterior saturation and metric costs remain separate owners.

## 7. Audit of the exact-order derivative-chain candidate

A proposed way to return from the multidepth bundle to one fixed `E_r` is:

```text
ord_0 f_P=nu,
Q_h=D^hP,                 0<=h<r,
T=nu-2r+1.                                          (7.1)
```

Indeed

```text
ord_0 f_(Q_h)=nu-h>=T+r,                            (7.2)
```

so every `Q_h` belongs to `Lambda_(T+r)`.  If the boundary map used the
*exact* logarithm, then

```text
X^(-T) f_P^((r+h))(log(1+X))
```

would have exact lowest degree

```text
nu-r-h-T=r-1-h.                                     (7.3)
```

The `r` rows would consequently have distinct lowest degrees and be
independent.

The literal `E_r` does not use the exact logarithm.  Put

```text
v_i(X)=log(1+X)^i,
u_i(X)=v_i(X) mod X^T,
w_i(X)=(v_i(X)-u_i(X))/X^T.                         (7.4)
```

If `D^(r+h)P=sum_i Z^i q_(r+h,i)(X)`, formula (1.4) gives the exact formal-
series identity

```text
E_r(Q_h;X)
 =X^(-T) f_P^((r+h))(log(1+X))
  -sum_i w_i(X)q_(r+h,i)(X).                        (7.5)
```

The correction in (7.5) generally has a nonzero constant term because

```text
w_i(0)=[X^T]log(1+X)^i.                             (7.6)
```

It therefore occurs at exactly the scale removed by division by `X^T` and
can destroy the staircase (7.3).

This is not only a logical possibility.  In the literal packet

```text
(A,B,r,nu,T)=(3,4,2,8,5),                           (7.7)
```

the checker chooses an integral `P` with exact origin order `8` and obtains

```text
E_2(P;X)=58,
E_2(DP;X)=24.                                       (7.8)
```

Both expected rows are nonzero but they span only one constant-polynomial
direction; the predicted first row order `1` is false.  Similar failures of
the predicted lowest degrees occur at `(4,4,3,10)` and `(5,5,3,12)`.

The candidate is not useless.  Generic deterministic combinations of the
exact-order kernel basis have rank `r` in every tested packet.  The corrected
target is a nonvanishing theorem for

```text
wedge_(h=0)^(r-1) E_r(D^hP) !=0                    (7.9)
```

on the actual Roy-small exact-order slice, with the correction (7.5)
included.  Exact order alone does not prove (7.9).

If (7.9) is supplied and the prime pool contains at least `B` distinct
nodes, evaluation is injective on `Poly_(<B)` and preserves its rank `r`.
Thus prime evaluation is not the obstruction; truncated-log boundary
contamination and selection of the same actual Roy object are.

The finite ranges required even for the corrected candidate are

```text
T=nu-2r+1>=1,
r<=A,
nu<=(A+1)(B+1)-1,
dim Lambda_nu>=1,                                   (7.10)
```

together with `B>=r` for `r` independent tail polynomials.  They hold in
the active exponent rectangle, but do not remove (7.5).

## 8. Strongest next theorem

The multidepth boundary half no longer needs research.  The shortest
remaining theorem is:

```text
RoyShortNextJetFlagMatroid(N):
  retain the actual S_short and the selected derivative-conormal prime pool;
  form K_A=S_short intersect Lambda_(T+A);
  use the proved injective boundary bundle on K_A;
  prove the clean/boundary matroid-intersection min-max value is at least
    r=N^(3/5+o(1));
  equivalently, a sufficient stronger form is rank of the next A jets on
    S_short equal to A;
  select r same labels and charge the depth-dependent factors as in (6.1)-
    (6.4);
  retain one primitive exterior section through the T4/T2 metric bridge.
```

Proving only more Toeplitz/Forney boundary rank cannot establish this
theorem, because (5.1) already has perfect boundary rank.

## 9. Reproduction

Run:

```powershell
python computations/check_t4_multidepth_truncated_log_tail_bundle_rainbow.py
```

The checker verifies the literal deep-kernel clean vanishing, injective
boundary restriction, distinct-depth matroid compression on exact packets,
the sharp literal clean-flag obstruction, triangular clean pivots under a
next-jet hypothesis, the exact-order derivative-chain counterexample and
generic samples, and the active exponent/finite-factor ledger.
