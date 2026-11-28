# T4-R2 Taylor-kernel covering and transference audit

## Verdict

The multicolor repair requires an inhomogeneous covering theorem for the
actual Taylor map, not another homogeneous pigeonhole argument.  Encoding
that problem as an anisotropic augmented lattice gives an exact dual
requirement:

\[
 \operatorname{dist}(A^Tq,\mathbf Z^r)
 \ge \exp(-N^{d+o(1)})
\]

uniformly for every nonzero integer frequency

\[
 \|q\|\le \exp(N^{u+o(1)}).
\]

Here `A` is the normalized high-Taylor map on the relevant integral kernel
directions, `r` is the source rank, the coefficient radius is
`X=exp(Delta)`, and the target Taylor radius is `epsilon=exp(-V)`.

For the optimized tuple `d=1<u=17/15`.  Existing arithmetic lower-bound
technology does not provide separation `exp(-N^d)` for frequencies of height
`exp(N^u)`.  Even in a hypothetical fixed-degree algebraic model, the direct
Liouville scale is `exp(-N^(u+o(1)))`, which is too weak.  For the actual map,
entries also involve the transcendental Roy/Taylor data, so that hypothetical
algebraic estimate is not directly applicable.

Banaszczyk transference, Fourier discrepancy, and large-sieve formulations
all expose the same missing dual inequality.  Inhomogeneous Minkowski does
not bypass it.  Moreover, any attempt to identify the resulting tiny complex
B3 determinant with its nonzero integral coefficient owner through an inverse
incurs logarithmic cost at least `6V-o(V)`, exactly the determinant-line
interpolation obstruction already proved.

```text
AUGMENTED_TAYLOR_LATTICE_DUAL_FORMULA: PROVED
BANASZCZYK_REQUIRED_DUAL_SEPARATION_SCALE: EXP_MINUS_N_TO_D
DUAL_FREQUENCY_HEIGHT_SCALE: EXP_N_TO_U
CURRENT_D_LT_U: TRUE
LIOUVILLE_BAKER_SCALE_SUFFICIENT_FOR_COVERING: FALSE
FOURIER_LARGE_SIEVE_AVOIDS_DUAL_SEPARATION: FALSE
INHOMOGENEOUS_MINKOWSKI_FROM_VOLUME_ALONE: FALSE
ACTUAL_TAYLOR_KERNEL_DUAL_MINIMUM_BOUND: OPEN
COVERING_ALONE_SUPPLIES_FIXED_B3_SAME_OWNER: FALSE
INVERSE_OWNER_TRANSFER_COST: AT_LEAST_6V_MINUS_O_V
SCHANUEL_PROVED: FALSE
```

## 1. Augmented lattice

Let

\[
 A:\mathbf R^r\longrightarrow\mathbf R^m
\]

be the real normalized high-Taylor map after splitting real and imaginary
parts.  Let

\[
 X=e^\Delta,\qquad \epsilon=e^{-V}.
\]

To solve

\[
 \|x\|\lesssim X,
 \qquad
 \|Ax-y-z\|\lesssim\epsilon,
 \quad x\in\mathbf Z^r,\ z\in\mathbf Z^m,            \tag{1.1}
\]

for every target `y` modulo `Z^m`, introduce the full-rank lattice

\[
 \Lambda_A=
 \left\{
 \left({x\over X},{Ax-z\over\epsilon}\right):
 x\in\mathbf Z^r,\ z\in\mathbf Z^m
 \right\}\subset\mathbf R^{r+m}.                    \tag{1.2}
\]

In block-column convention its basis is

\[
 G=
 \begin{pmatrix}
 X^{-1}I_r&0\\
 \epsilon^{-1}A&-\epsilon^{-1}I_m
 \end{pmatrix}.                                      \tag{1.3}
\]

Solving `G^T v=(p,q)` gives the exact dual lattice

\[
 \Lambda_A^*=
 \left\{
 \bigl(X(p+A^Tq),-\epsilon q\bigr):
 p\in\mathbf Z^r,\ q\in\mathbf Z^m
 \right\}.                                          \tag{1.4}
\]

Signs are immaterial.  Formula (1.4) is the central obstruction ledger.

## 2. Banaszczyk threshold

For the Euclidean covering radius and shortest dual vector, Banaszczyk
transference gives

\[
 \mu(\Lambda_A)\lambda_1(\Lambda_A^*)\le {n\over2},
 \qquad n=r+m.                                       \tag{2.1}
\]

Norm-equivalent product bodies change only polynomial factors in `n`, whose
logarithms are `O(log N)` here.  A sufficient route to constant covering
radius is therefore

\[
 \lambda_1(\Lambda_A^*)\gg n.                       \tag{2.2}
\]

The terms with `q=0,p!=0` have length at least `X`.  For `q!=0`, (1.4)
shows that (2.2) requires

\[
 \max\left{
 X\operatorname{dist}(A^Tq,\mathbf Z^r),
 \epsilon\|q\|
 \right}\gg n.                                     \tag{2.3}
\]

The second term does not help while

\[
 0<\|q\|\lesssim n\epsilon^{-1}
 =\exp(V+o(V)).                                      \tag{2.4}
\]

Consequently the needed dual nonresonance is

\[
 \operatorname{dist}(A^Tq,\mathbf Z^r)
 \gg {n\over X}
 =\exp(-\Delta+o(\Delta))                            \tag{2.5}
\]

uniformly through the frequency range (2.4).

The inequality (2.1) is an upper bound for the covering radius once a dual
minimum is known.  It does not prove (2.5); all arithmetic content has moved
into that lower bound.

## 3. Exact entropy and frequency scales

For the optimized parameters

\[
 (a,b,h,k,d,u)=\left(1,{7\over15},{16\over15},
 {8\over15},1,{17\over15}\right),
\]

the real source rank and high-Taylor rank have exponents

\[
 r=N^{2a+2b+o(1)}=N^{44/15+o(1)},
 \qquad
 m=N^{2u+o(1)}=N^{34/15+o(1)}.                       \tag{3.1}
\]

The volume/entropy comparison is favorable:

\[
 r\Delta\ \hbox{ has exponent }{59\over15},
 \qquad
 mV\ \hbox{ has exponent }{51\over15},              \tag{3.2}
\]

with margin `8/15`.  This proves homogeneous abundance.  It says nothing
about the dual minimum.

The two scales in (2.4)--(2.5) are

\[
 \log\|q\|\le N^{17/15+o(1)},
 \qquad
 -\log\operatorname{dist}\le N^{1+o(1)}.            \tag{3.3}
\]

Thus one needs exceptionally strong nonresonance: integer frequencies of
height `exp(N^(17/15))` must stay at least `exp(-N)` away from the integral
dual source lattice.

## 4. Why standard arithmetic estimates do not meet (2.5)

Suppose, more favorably than the actual situation, that all entries of `A`
lay in one fixed-degree number field with subcritical height.  A direct
Liouville estimate for a nonzero coordinate of `A^Tq-p` has logarithmic lower
bound proportional to

\[
 -C(\log\|q\|+h(A))=-N^{u+o(1)}.                    \tag{4.1}
\]

This only excludes distances below `exp(-N^(u+o(1)))`.  It does not imply the
much larger lower bound `exp(-N^(d+o(1)))` required by (2.5), because `d<u`.
Standard Baker-type bounds, when the entries are logarithmic linear forms to
which they apply, retain the frequency-height scale `log||q||`; logarithmic
factors do not reverse the strict power inequality.

The actual normalized Taylor matrix contains Roy-node and translated Taylor
data and is not supplied as a fixed-degree algebraic matrix.  Therefore even
(4.1) is only a favorable diagnostic, not an available theorem.

Exact rational resonances illustrate the issue.  If `A` has an integer row
combination, choose `q!=0` and `p=-A^Tq`.  Then (1.4) contains

\[
 (0,-\epsilon q),                                    \tag{4.2}
\]

which is exponentially short.  In the primal problem, the corresponding
dual character is constant on `A(Z^r)` and obstructs targets in the wrong
congruence class.  Full real rank or injectivity of `(B,H)` does not remove
such arithmetic characters.

## 5. Fourier and large-sieve reformulations

Let `N(y)` count coefficient vectors in the box whose high image lies in an
`epsilon`-neighborhood of `y` modulo `Z^m`.  Poisson/Fourier expansion has
main term at frequency `q=0`; every nonzero frequency contains a product of
Dirichlet kernels controlled by

\[
 X\operatorname{dist}(A^Tq,\mathbf Z^r).             \tag{5.1}
\]

Uniform positivity of `N(y)` through Fourier truncation
`||q||lesssim epsilon^(-1)` therefore needs precisely the separation regime
(2.4)--(2.5), or an averaged substitute strong enough to dominate all seven
target phases.  A large sieve changes pointwise estimates into a dual-energy
estimate, but its spacing constant is again the minimum separation of the
dual frequencies `A^Tq mod Z^r`.

Minkowski's convex-body theorem proves a nonzero homogeneous point from the
favorable volume (3.2).  Covering every translate is governed by the covering
radius, hence by (2.1) and the same dual characters.  Calling the argument
"inhomogeneous Minkowski" does not eliminate the dual-minimum hypothesis.

For six particular colors, cancellation of Fourier phases might be exploitable
and full uniform covering is stronger than necessary.  No such phase identity
is currently present in the actual Taylor residue classes.  Cardinality alone
does not provide it, as the multicolor triangular countermodel shows.

## 6. Strict connection to the determinant-line no-go

Assume a covering theorem nevertheless produces six integral coefficient
columns `v_1,...,v_6` with independent integral quotient owner

\[
 D_{\rm coeff}\in\mathbf Z\setminus\{0\}
\]

and all fixed B3 entries bounded by `epsilon=e^(-V)`.  Hadamard gives

\[
 |D_{B3}|\le6^3e^{-6V}.                              \tag{6.1}
\]

Any scalar based comparison identifying these determinant lines must send
`D_B3` to `D_coeff`.  Since `|D_coeff|>=1`, its operator norm is at least

\[
 {1\over|D_{B3}|}
 \ge6^{-3}e^{6V},
\]

so

\[
 \log\|C_{\det}\|\ge6V-3\log6.                     \tag{6.2}
\]

This is exactly the critical determinant-line inverse cost.  Consequently:

* geometric covering could solve the existence of six small transverse
  columns;
* it would not, by itself, attach their tiny complex B3 determinant to the
  integral owner;
* proving the dual separation by explicitly inverting the analytic Taylor
  map back to integral coefficient coordinates recreates (6.2), rather than
  producing an `o(V)` comparison.

The only possible escape is a genuinely adelic or chain-level identity in
which finite and infinite owners are two local realizations of one class,
not a complex interpolation inverse.

## 7. Status of the route

The transference calculation is useful because it isolates a precise new
arithmetic target:

\[
 \min_{0<\|q\|\le e^{V+o(V)}}
 \operatorname{dist}(A^Tq,\mathbf Z^r)
 \ge e^{-\Delta+o(\Delta)}.                          \tag{7.1}
\]

No current supplier proves (7.1).  The strict inequality `d<u` shows why
generic height-based lower bounds at frequency height `e^V` do not suffice.
Even a proof of (7.1) and the resulting covering would leave the independent
same-owner problem (6.2).

## Reproduction

Run

```powershell
python computations/check_t4_r2_taylor_kernel_covering_transference.py
```

The checker verifies the exact dual-basis formula, optimized exponents, a
rational-character obstruction, the Banaszczyk threshold algebra, and the
critical six-column inverse bound.

