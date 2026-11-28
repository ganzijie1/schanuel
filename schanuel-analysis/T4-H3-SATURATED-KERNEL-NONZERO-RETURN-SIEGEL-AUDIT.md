# Saturated-kernel nonzero returns: Siegel and successive-minima audit

Date: 2026-11-28

## 0. Verdict

Bombieri--Vaaler gives many short vectors in the saturated integral kernel
of the deleted-row matrix.  It does not ensure that any of the very short
vectors has nonzero return under the distinguished row.

If

\[
K=\ker_{\mathbf Z}B,
\qquad K_0=K\cap\ker c,
\qquad \operatorname{rank}K=t,
\]

then `K_0` has rank `t-1`.  Avoiding it is a last-successive-minimum problem:

\[
\mu_{\rm ret}:=min\{\|z\|:z\in K,\ c(z)\ne0\}
\le \lambda_t(K),                                  \tag{0.1}
\]

not a first-minimum problem.  In the worst case the first `t-1` minima are
one and the only returning direction has size `H^r`, where `r=rank B` and
`H` is the entry height.  This remains possible when `B` is surjective over
`Z`, all of its Smith invariants are one, and arbitrarily many extra kernel
directions are present.

Thus Siegel lemma, oversampling, saturation of `ker B`, and Smith control of
`B` alone cannot yield

\[
\log\|z\|,\ \log|c(z)|=o(N^{1.3}).                \tag{0.2}
\]

At the active Roy scale their generic bound has exponent at least
`t_0+1=2.2`, and with the full jet-entry height it is `t_0+s_0=2.45`.
The required improvement is exactly a relative-minimum/primitive-return
theorem for the actual orbit matrix.

```text
SATURATED_KERNEL_BOMBIERI_VAALER_APPLIES:           YES
FIRST_MINIMUM_ENSURES_NONZERO_RETURN:               NO
NONZERO_RETURN_CONTROLLED_BY_LAST_MINIMUM:          YES
BOUNDARY_SMITH_INVARIANTS_ALL_ONE_SUFFICIENT:       NO
ARBITRARY_KERNEL_OVERSAMPLING_SUFFICIENT:           NO
GENERIC_RETURN_HEIGHT_EXPONENT_SUBCRITICAL:         NO
ROY_SPECIFIC_RELATIVE_MINIMUM_BOUND:                OPEN
SCHANUEL_PROVED:                                    FALSE
```

## 1. Exact relative-minimum formulation

Assume `rank[c;B]=rank(B)+1`.  The saturated kernel `K` is free, and

\[
c(K)=a\mathbf Z,
\qquad
a={\Delta_{r+1}([c;B])\over\Delta_r(B)}.           \tag{1.1}
\]

Every nonzero return therefore satisfies

\[
|c(z)|\ge a.                                       \tag{1.2}

Let `lambda_i(K)` be the Euclidean successive minima.  A ball containing
`t` independent vectors cannot have all of them in the rank-`t-1` lattice
`K_0`; hence (0.1).  Conversely `K_0` can contain every vector below
`lambda_t(K)`.  No bound for `lambda_1(K)`, or even for the first `t-1`
minima, controls a return.

The rank-one orthogonal quotient `K/K_0` has covolume

\[
{a\over \|\operatorname{Proj}_{\ker B}c\|},        \tag{1.3}
\]

which is the same intrinsic adjacent primitive quotient already isolated in
the curve-certificate formulation.  Thus passing to relative geometry of
numbers does not bypass the open invariant; it identifies it exactly.

## 2. What Bombieri--Vaaler actually proves

The Bombieri--Vaaler form of Siegel's lemma supplies `t` independent integer
kernel vectors whose product of sup norms is bounded, up to the conventional
dimension normalization, by

\[
\operatorname{covol}(K)
={\sqrt{\det(BB^t)}\over\Delta_r(B)}.              \tag{2.1}
\]

At least one of these independent vectors lies outside `K_0`.  Since every
nonzero integer vector has sup norm at least one, this yields the rigorous
but coarse estimate

\[
\mu_{\rm ret,\infty}
\ll_n {\sqrt{\det(BB^t)}\over\Delta_r(B)}.         \tag{2.2}
\]

For a returned vector furnished this way,

\[
|c(z)|\le\|c\|_1\|z\|_\infty.                    \tag{2.3}

If `B` has `r` rows, `n` columns, and entries of absolute value at most `H`,
Hadamard gives

\[
\log\mu_{\rm ret}
\le r\bigl(\log H+\tfrac12\log n\bigr)
   -\log\Delta_r(B)+O_n(1).                       \tag{2.4}

The Smith divisor can improve this, but saturation only says that the kernel
is primitive; it gives no lower bound for `Delta_r(B)` large enough to cancel
the rank factor.

## 3. Sharp saturated counterfamily

Fix integers `r>=1`, `H>=2`, and append any number `q>=0` of free columns.
Let `B` impose the chain

\[
x_0-Hx_1=0,\quad x_1-Hx_2=0,\quad\ldots,\quad
x_{r-1}-Hx_r=0,                                   \tag{3.1}
\]

and let `c(x)=x_0`.  The first `r` columns of `B` form a unit triangular
minor.  Therefore

\[
\Delta_r(B)=1,                                    \tag{3.2}
\]

all nonzero Smith invariants of `B` are one, and its image is already the
entire target lattice.

The kernel is the orthogonal direct sum of the `q` appended coordinate axes
and the primitive chain vector

\[
v=(H^r,H^{r-1},\ldots,H,1,0,\ldots,0).            \tag{3.3}
\]

Every appended unit vector lies in `K_0`.  A vector returns nontrivially iff
its coefficient of `v` is nonzero.  Consequently

\[
a=H^r,
\qquad
\mu_{\rm ret,\infty}=H^r,
\qquad
\mu_{\rm ret,2}^2=1+H^2+\cdots+H^{2r}.            \tag{3.4}
\]

The first `q` successive minima are exactly one, while the final returning
minimum is (3.4).  Increasing the source dimension by arbitrary
oversampling has no effect.

If `H=p^h`, then

\[
v_p(a)=hr                                           \tag{3.5}
\]

despite `Delta_r(B)=1`.  Hence even perfect Smith control and exact reduction
of the saturated kernel modulo every `p^e` do not bound the adjacent depth;
one must control the distinguished return map itself.

This family also shows that (2.2)--(2.4) have the correct rank-times-height
order in complete generality.

## 4. Active Roy exponent budget

For the intrinsic curve endpoint, the target row rank is of order

\[
r=N^{t_0+o(1)}=N^{1.2+o(1)}.                      \tag{4.1}
\]

Even if one charges only the original auxiliary height

\[
\log H(P)\le N,                                    \tag{4.2}
\]

the generic determinant/kernel estimate costs

\[
r\log H(P)=N^{2.2+o(1)},                           \tag{4.3}
\]

well above `N^u=N^1.3`.  Charging the actual differentiated and translated
entry height gives

\[
h_{\rm entry}=N^{s_0+o(1)}=N^{1.25+o(1)},
\qquad
r h_{\rm entry}=N^{2.45+o(1)}.                    \tag{4.4}
\]

The large source nullity does improve the first Siegel minimum, but Section
3 proves that it cannot improve the last minimum needed to escape `K_0`.
Primewise Smith information does not change this budget unless it proves a
large common divisor cancellation specifically in (1.1).

## 5. Consequence for the actual Roy program

The general tools become sufficient under either of the following genuinely
new inputs:

1. a Roy-specific bound
   `log lambda_t(K_N)=o(N^u)`;
2. a rank-`t-1` sublattice of short orbit syzygies whose complement contains
   an explicit short returned vector;
3. a direct primitive relation `z_N` with
   `c_N(z_N) != 0` and both logarithmic sizes subcritical;
4. an adjacent Smith theorem proving `log a_N=o(N^u)` together with a
   subcritical covering-radius bound for `K_0`.

These are different forms of the same relative-minimum gate.  A bound only
for `lambda_1(K_N)`, `Delta_r(B_N)`, the number of kernel generators, or the
set of bad primes is insufficient.

There is a positive model: for `P=Z^d`, the terminal derivative column gives
`z=e_d`, `||z||=1`, and return `d!`, so

\[
\log|c(z)|=O(d\log d)=N^{1.2+o(1)}<N^{1.3}.        \tag{5.1}
\]

The missing theorem must reproduce this one-chain cost for an arbitrary Roy
auxiliary polynomial without paying once for every target row.

The general selected-`P_N` adjacent endpoint is still not emitted as a
literal labelled matrix in the AFREC pipeline.  Therefore no numerical
Bombieri--Vaaler computation on the existing small exterior packet can be
identified with the production return problem.  The theorem and
counterfamily above apply to every future emitted endpoint and specify the
exact test it must pass.

## 6. Reproduction

Run

```text
python computations/check_t4_h3_saturated_kernel_return_siegel.py
```

The checker verifies `Delta_r(B)=1`, `a=H^r`, the primitive chain kernel,
the exact minimum returning norm, arbitrary extra unit minima, and arbitrary
`p`-adic depth.
