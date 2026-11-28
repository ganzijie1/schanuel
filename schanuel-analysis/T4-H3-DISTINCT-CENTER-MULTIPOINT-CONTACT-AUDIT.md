# Distinct-center multipoint contact in integer exponential polynomials

Date: 2026-11-28

## 0. Verdict

Distinct centers remove the common-local-factor counterexample at the level
of the tuple, but they do not provide cheap cross-frequency cancellation.

Let

\[
 F(z)=\sum_{j=0}^{m-1}P_j(z)e^{jz},
 \qquad P_j\in\mathbf Z[z],                       \tag{0.1}
\]

and let `a` be a nonzero algebraic number.  If `F` has order at least `N`
at `a`, then

\[
 \mu_a(z)^N\mid P_j(z)\quad\hbox{for every }j,    \tag{0.2}
\]

where `mu_a` is the minimal polynomial of `a` over `Q`.  Thus the values
`e^{ja}` cannot cancel one another with algebraic, in particular integer,
coefficients.  Every unit of contact is carried by an explicit polynomial
factor in every nonzero frequency block.

There is nevertheless an exact distinct-center construction.  For distinct
integers `a_1,...,a_L`, `N>=L-1`, and a fixed integer frequency `q`, put

\[
 f_l(z)=(z-a_l)^N e^{qz}.                          \tag{0.3}
\]

The tuple has no common local divisor, each member has contact `N` at its own
center, and its exponential-normalized Wronskian is the nonzero integer
polynomial

\[
 e^{-Lqz}W(f_1,\ldots,f_L)
 =\varepsilon C_{N,L}V(\boldsymbol a)
  \prod_{l=1}^L(z-a_l)^{N-L+1},                   \tag{0.4}
\]

where

\[
 C_{N,L}=\prod_{i=0}^{L-1}(N)_i,
 \qquad V(\boldsymbol a)=\prod_{r<s}(a_s-a_r),    \tag{0.5}
\]

and `epsilon` is a sign depending only on the determinant convention.
Hence distinct-center contact really is additive:

\[
 \sum_l\operatorname{ord}_{a_l}W
 =L(N-L+1).                                       \tag{0.6}
\]

The obstruction is arithmetic scale.  For `a_l=l`, the constant coefficient
of (0.4) already has logarithm at least

\[
 (N-L+1)\log(L!),                                 \tag{0.7}
\]

before the positive confluent and Vandermonde factors are counted.  In the
target window `L=t`, `N=t^3`, `m=t`, `d=N+1`, `Q=md=t^4+t`, the accumulated
contact is `t^4-O(t^2)`, whereas the determinant height is
`Theta(t^4 log t)`.

```text
NONZERO_ALGEBRAIC_CENTER_FREQUENCY_SEPARATION:      PROVED
HIGH_CONTACT_FORCES_MINIMAL_POLYNOMIAL_POWER:      PROVED
LOG_ALGEBRAIC_CENTER_SPECTRAL_POWER_DIVISIBILITY:   PROVED
LOG_INTEGER_CENTER_oN_HEIGHT:                       FALSE
DISTINCT_CENTER_NO_COMMON_LOCAL_FACTOR_FAMILY:      CONSTRUCTED
ADDITIVE_NORMALIZED_WRONSKIAN:                      PROVED
TARGET_WINDOW_DETERMINANT_HEIGHT_SUBCONTACT:        FALSE
CROSS_FREQUENCY_INTEGER_CANCELLATION_AT_a_NE_0:     IMPOSSIBLE
ORIGIN_CROSS_FREQUENCY_CANCELLATION:                STILL_POSSIBLE
SCHANUEL_PROVED:                                    FALSE
```

## 1. Frequency separation at a nonzero algebraic center

For `h>=0`, Leibniz gives

\[
 F^{(h)}(a)
 =\sum_{j=0}^{m-1}e^{ja}\bigl((D+j)^hP_j\bigr)(a). \tag{1.1}
\]

The algebraic numbers `0,a,2a,...,(m-1)a` are distinct.  The
Lindemann--Weierstrass theorem says that

\[
 1,e^a,e^{2a},\ldots,e^{(m-1)a}                   \tag{1.2}
\]

are linearly independent over the algebraic numbers.  Therefore
`F^(h)(a)=0` implies

\[
 ((D+j)^hP_j)(a)=0\quad\hbox{for every }j.         \tag{1.3}
\]

If (1.3) holds for `0<=h<N`, induction on `h` gives

\[
 P_j^{(h)}(a)=0\quad(0\le h<N),                   \tag{1.4}
\]

because `(D+j)^hP_j=P_j^(h)` plus a linear combination of lower
derivatives.  Hence `(z-a)^N` divides `P_j` over the algebraic closure.  Since
`P_j` is rational, all conjugates occur with the same multiplicity, proving
`mu_a^N|P_j`.

The exception `a=0` is essential: all exponential values equal one there,
and the different frequency blocks can cancel.  This is exactly why the
origin contact lattice in the existing low-contact construction is large,
while its direct translation to a nonzero algebraic center is not.

## 2. Log-algebraic centers: the complementary triangular separation

The centers most relevant to the logarithm route are not algebraic.  Let

\[
 \alpha=\log\beta,
 \qquad\beta\in\overline{\mathbf Q}^{\,*},
 \quad\beta\ne1,                                   \tag{2.1}
\]

for a fixed logarithm branch, and write the same exponential polynomial in
the transposed form

\[
 F(z)=\sum_{r=0}^{d-1}z^rS_r(e^z),
 \qquad S_r\in\mathbf Z[y].                        \tag{2.2}
\]

Hermite--Lindemann implies that `alpha` is transcendental.  Expanding at the
center gives

\[
 F(\alpha+u)=\sum_{k=0}^{d-1}\alpha^kT_k(u),       \tag{2.3}
\]

where

\[
 T_k(u)=\sum_{r=k}^{d-1}{r\choose k}u^{r-k}
                 S_r(\beta e^u).                  \tag{2.4}
\]

Every Taylor coefficient of every `T_k` is algebraic.  If the left side is
`O(u^N)`, then for each `h<N` its `u^h` coefficient is a polynomial in the
transcendental number `alpha` with algebraic coefficients.  Hence every
coefficient vanishes and

\[
 T_k(u)=O(u^N)\quad(0\le k<d).                    \tag{2.5}
\]

Now descend from `k=d-1`.  Equation (2.4) first gives
`S_(d-1)(beta e^u)=O(u^N)`.  At the next step every higher-index term already
has an extra power of `u`, so it is `O(u^N)`, and one obtains the same
statement for `S_(d-2)`.  Continuing proves

\[
 S_r(\beta e^u)=O(u^N)\quad\hbox{for every }r.     \tag{2.6}
\]

Since `u -> beta e^u-beta` has a simple zero, (2.6) is equivalent to

\[
 (y-\beta)^N\mid S_r(y)
 \quad\hbox{over }\overline{\mathbf Q}[y].         \tag{2.7}
\]

For rational `S_r`, this becomes `mu_beta(y)^N|S_r(y)`.  In particular, at
`alpha=log 2`, every nonzero integer spectral block contains `(y-2)^N`, so

\[
 \deg S_r\ge N,
 \qquad
 \log H(S_r)\ge N\log2-\tfrac12\log(m+1).         \tag{2.8}
\]

Thus an `o(N)`-height high-contact object at `log 2` cannot be obtained by
mixing integer exponential frequencies.  At orbit centers
`alpha_l=l log 2=log(2^l)`, the forced factor is `(y-2^l)^N` and the lower
bound becomes `Nl log 2-O(log m)` per object.  Distinct logarithmic centers
therefore make the aggregate height worse, not better.

This triangular separation is complementary to Section 1:

* algebraic nonzero `a` separates the exponential frequencies `e^(ja)`;
* log-algebraic `a=log beta` separates the polynomial powers of `a` and
  forces a spectral factor at `beta`.

## 3. Degree-height dichotomy forced by the center

Equation (0.2) gives an immediate degree charge

\[
 \deg P_j\ge N\deg\mu_a                              \tag{2.1}
\]

for every nonzero block.  It also gives a height charge.  If `P_j` is a
nonzero integer polynomial of degree at most `d`, multiplicativity of Mahler
measure and `M(P_j)<=sqrt(d+1)H(P_j)` give

\[
 \log H(P_j)
 \ge N\deg(\mu_a)h(a)-\tfrac12\log(d+1).           \tag{2.2}
\]

For an integer center this specializes to

\[
 \log H(P_j)
 \ge N\log\max(1,|a|)-\tfrac12\log(d+1).          \tag{2.3}
\]

Thus small-height algebraic centers can only move the cost into
`deg(mu_a)`.  Conjugate centers do not give distinct cheap factors: assigning
two conjugates forces the same rational factor `mu_a^N` in both objects and
reintroduces a common divisor.

For `L` distinct integers, order them by absolute value.  At most `2R+1`
lie in `[-R,R]`, so

\[
 \sum_{l=1}^L\log\max(1,|a_l|)=\Omega(L\log L).    \tag{2.4}
\]

Consequently `L` separate order-`N` contacts have aggregate coefficient
height at least `Omega(NL log L)`, up to the harmless degree logarithms,
whenever each object is nonzero.

## 4. Exact additive Wronskian construction

The polynomials `(z-a_l)^N` are pairwise coprime, so the family (0.3) has
gcd one in every local analytic ring: at `a_l`, precisely the `l`th object
vanishes and all other objects are nonzero.

The common exponential factor can be removed exactly:

\[
 W(e^{qz}p_1,\ldots,e^{qz}p_L)=e^{Lqz}W(p_1,\ldots,p_L). \tag{3.1}
\]

Moreover

\[
 D^i(z-a_l)^N=(N)_i(z-a_l)^{N-i}.                 \tag{3.2}
\]

Factor `(z-a_l)^(N-L+1)` from column `l` of the Wronskian matrix.  The
remaining determinant is

\[
 \left(\prod_{i=0}^{L-1}(N)_i\right)
 \det((z-a_l)^{L-1-i})_{i,l},                     \tag{3.3}
\]

which is, up to sign, the Vandermonde in the `a_l`.  This proves (0.4).

Formula (0.4) is a genuine integer interpolation determinant accumulating
contact from pairwise distinct centers.  It shows exactly what distinct
centers repair: the common scalar factor `z^N` of the previous counterfamily
has been replaced by coprime local factors.

## 5. Target-scale ledger

Choose

\[
 L=t,\quad N=t^3,\quad a_l=l\ (1\le l\le t),
 \quad m=t,\quad d=N+1.                            \tag{4.1}
\]

The functions (0.3) lie in the integer exponential-polynomial space
`E_(m,d)`.  Although only one frequency is used, the ambient dimension is

\[
 Q=md=t(t^3+1)=t^4+t,
 \qquad N/Q\sim1/t.                                \tag{4.2}
\]

There is no dimension obstruction and no common local divisor.  The exact
contact read by (0.4) is

\[
 L(N-L+1)=t^4-t^2+t.                               \tag{4.3}
\]

On the other hand, the constant coefficient of the normalized Wronskian is

\[
 |C_{N,L}V(1,\ldots,L)|(L!)^{N-L+1}.              \tag{4.4}
\]

Therefore

\[
 \log H(e^{-Lqz}W)
 \ge(N-L+1)\log(L!)
 =\Theta(t^4\log t).                               \tag{4.5}
\]

The input height already has the same problem:

\[
 \sum_l\log H((z-l)^N)
 \ge N\sum_l\log l=N\log(L!).                    \tag{4.6}
\]

The confluent factor contributes only `O(L^2 log N)` and is not the main
loss.  The moving-center arithmetic is the dominant charge.  Hence the
construction is algebraically valid but cannot serve as a subcontact-height
integer certificate in the target window.

## 6. Why varying the frequencies does not repair the ledger

One may replace (0.3) by

\[
 f_l=(z-a_l)^Ne^{q_lz}.                            \tag{5.1}
\]

The Wronskian factors as `e^{(sum q_l)z}` times an integer polynomial, and
it still contains every factor `(z-a_l)^(N-L+1)`.  Thus a normalized
integer determinant still exists.  However, its inputs retain the same
center-height lower bound.

More importantly, varying frequencies cannot construct the contact in the
first place: Section 1 forces `(z-a_l)^N` into every nonzero frequency block
of `f_l`.  The raw local evaluation matrix contains transcendental entries
`e^{q_j a_l}`; factoring exponentials from a Wronskian can normalize a
determinant already built from explicit center factors, but it does not turn
those transcendental values into an integer linear cancellation mechanism.

This distinguishes two statements:

* cross-frequency integer cancellation at a nonzero algebraic center is
  impossible;
* exponential normalization of a Wronskian after explicit factors are
  inserted is possible, but its center height is supercritical.

For logarithmic centers, Section 2 gives the dual obstruction: every
polynomial-in-`z` block must contain the spectral factor
`(y-beta_l)^N`.  Thus neither orientation of the coefficient rectangle
permits a cheap integer cancellation at the active centers.

## 7. Surviving entry points

Distinct-center contact could still help only if an external arithmetic
mechanism supplies centers whose total minimal-polynomial degree and height
is subcritical while keeping their factors pairwise coprime, or if the final
consumer amortizes the full center divisor rather than its coefficient
height.  Concretely one would need one of:

1. nonalgebraic centers with separately controlled exponential values;
2. an adelic/divided-power basis in which the center factors have a single
   global height owner;
3. a same-source determinant identity cancelling the center divisor before
   coefficient height is estimated;
4. a finite-characteristic/Frobenius compression unavailable to ordinary
   characteristic-zero Hermite interpolation.

Without such input, moving from a common center to distinct algebraic
centers trades the common-factor no-go for a degree-height no-go.

## 8. Reproduction

Run

```powershell
python computations/check_t4_h3_distinct_center_multipoint_contact.py
```

The checker verifies the triangular frequency-block jet transform, the
exact Wronskian formula, absence of a common polynomial factor, local
orders, and the target-scale height ledger.
