# The restricted logarithmic jet matrix has a quadratic finite rank defect

## 1. Purpose

Note 1469 computed the restricted differential powers for

\[
 I=(a,b,c)=(x_2-x_1,y_1-1,y_2-1),
 \qquad
 \delta_i=\partial_{x_i}+y_i\partial_{y_i}.              \tag{1.1}
\]

Its dimension count guaranteed contact of order about `D^(3/2)` for some
polynomial of degree at most `D`, but left open whether the leaf-jet matrix
has additional structured rank defect.  This note computes that matrix over
`Q` for `D=1,...,8`, saturates its integer kernel, and measures the shortest
primitive coefficient vector at the last nonzero-kernel level.

The finite result is unexpectedly favorable: the last contact orders are

\[
 2,4,6,9,12,16,20,25
 =\left\lfloor{(D+2)^2\over4}\right\rfloor
 \quad(1\le D\le8).                                      \tag{1.2}
\]

Thus this toy model has a genuine quadratic Hermite--Pade-type defect, not
merely the dimension-forced `D^(3/2)` defect.  Equation (1.2) is an observed
finite pattern, not an all-`D` theorem.

## 2. The exact matrix

Let

\[
 {cal P}_D=\langle a^i b^j c^k:i+j+k\le D\rangle_{\mathbf Q},
 \qquad N_D=\dim{cal P}_D={D+3\choose3}.                 \tag{2.1}
\]

Restriction to the exponential leaf through the curve is

\[
 a=z_2-z_1,\qquad b=e^{z_1}-1,qquad c=e^{z_2}-1.         \tag{2.2}
\]

For total jet order `T`, define `A_(D,T)` by taking all coefficients of
total degree below `T` in (2.2).  It has

\[
 M_T={T+1\choose2}                                       \tag{2.3}
\]

rows and `N_D` columns.  Its kernel is exactly the degree-`D` part of `J_T`.

For exact computation it is better to change target coordinates.  The maps

\[
 b=e^{z_1}-1,\quad c=e^{z_2}-1,qquad
 z_1=L(b),\quad z_2=L(c),\quad L(q)=\log(1+q)             \tag{2.4}
\]

are mutually inverse unitriangular automorphisms on every finite jet algebra.
They change neither rational rank nor the kernel in the source coefficient
space.  Hence the computed matrix is

\[
 A_{(u,v),(i,j,k)}
 =[b^u c^v]\,(L(c)-L(b))^i b^j c^k,qquad u+v<T.          \tag{2.5}
\]

Explicitly,

\[
 \sum_{r=0}^i(-1)^{i-r}{i\choose r}
 [b^{u-j}]L(b)^{i-r}\,[c^{v-k}]L(c)^r.                  \tag{2.6}
\]

The checker forms (2.6) with exact rational arithmetic, clears the
denominator of each row, and divides out the row content.  These nonzero row
scalings preserve both the rational rank and the integral coefficient kernel.

## 3. Rank data

Let `T_cross` be the first `T` with `M_T>=N_D`; pure dimension forces a kernel
only through `T_cross-1`.  Let

\[
 \tau_D=\max\{T:\ker A_{D,T}\ne0\}.                      \tag{3.1}
\]

`rankX` is the rank at `T_cross`, `defX=N_D-rankX`, and `extra` is
`tau_D-(T_cross-1)`.  At `T=tau_D+1` every matrix below has full column rank.

| `D` | `N_D` | `T_cross` | `rankX` | `defX` | dimension-forced last `T` | `tau_D` | `M_(tau)` | rank at `tau` | nullity | extra levels |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 4 | 3 | 4 | 0 | 2 | 2 | 3 | 3 | 1 | 0 |
| 2 | 10 | 4 | 9 | 1 | 3 | 4 | 10 | 9 | 1 | 1 |
| 3 | 20 | 6 | 18 | 2 | 5 | 6 | 21 | 18 | 2 | 1 |
| 4 | 35 | 8 | 30 | 5 | 7 | 9 | 45 | 34 | 1 | 2 |
| 5 | 56 | 11 | 50 | 6 | 10 | 12 | 78 | 54 | 2 | 2 |
| 6 | 84 | 13 | 69 | 15 | 12 | 16 | 136 | 83 | 1 | 4 |
| 7 | 120 | 15 | 91 | 29 | 14 | 20 | 210 | 118 | 2 | 6 |
| 8 | 165 | 18 | 123 | 42 | 17 | 25 | 325 | 164 | 1 | 8 |

The difference is not a marginal square-matrix accident.  For `D=8`, pure
dimension only guarantees contact `17`, and the first dimensionally
overdetermined matrix already has column-rank defect `42`; nevertheless a
nonzero kernel survives through contact `25` and disappears exactly at `26`.

For even `D` in the tested range, the terminal kernel is one-dimensional.
For odd `D>=3` it is two-dimensional.  This parity pattern, and the exact
quadratic sequence (1.2), strongly suggest a structured logarithmic
Hermite--Pade system.  The computation alone does not identify or prove its
general determinantal formula.

## 4. Saturated integer kernels and exact coefficient height

Clearing a rational nullspace basis column by column need not give the full
integer kernel.  The checker instead computes

\[
 H=U A_{D,\tau_D}^{\mathsf T}                              \tag{4.1}
\]

in row Hermite normal form with unimodular `U`.  The final zero rows of `H`,
equivalently the corresponding rows of `U`, are a saturated basis of
`ker_Z(A)`.  LLL is then applied to this saturated lattice.

At nullity one the primitive vector is unique up to sign, so its height is
exact.  At nullity two, the checker uses the LLL basis only to obtain an
initial bound and then exhausts a rigorously bounded two-dimensional
coefficient box.  Thus the reported

\[
 H_D=\min\{\|v\|_\infty:0\ne v\in\ker_{\mathbf Z}A,
                         \gcd(v)=1\}                     \tag{4.2}
\]

is exact for every displayed row, not merely an LLL upper bound.

| `D` | `tau_D` | terminal nullity | exact `H_D` | `log H_D` | log height of raw HNF basis |
|---:|---:|---:|---:|---:|---:|
| 1 | 2 | 1 | 1 | 0.00 | 0.00 |
| 2 | 4 | 1 | 2 | 0.69 | 0.69 |
| 3 | 6 | 2 | 6 | 1.79 | 3.40 |
| 4 | 9 | 1 | 5,250 | 8.57 | 8.57 |
| 5 | 12 | 2 | 16,170 | 9.69 | 11.70 |
| 6 | 16 | 1 | 7,751,520 | 15.86 | 15.86 |
| 7 | 20 | 2 | 2,558,822,400 | 21.66 | 27.80 |
| 8 | 25 | 1 | 1,191,269,772,000,000 | 34.71 | 34.71 |

For comparison, the observed ratios `log(H_D)/D^2` for `D=3,...,8` are
approximately

\[
 0.20,\ 0.54,\ 0.39,\ 0.44,\ 0.44,\ 0.54.                \tag{4.3}
\]

Thus the finite data are compatible with quadratic logarithmic coefficient
height and, a fortiori, with an `O(D^2 log D)` allowance.  Eight levels are
far too few to prove either asymptotic statement.  In particular, (4.3) is
not a height theorem and gives no uniform constant beyond the tested range.

Because (2.4) changes only target jet coordinates, the vectors measured in
(4.2) are the actual coefficients in the original monomial basis
`a^i b^j c^k`; no inverse target transformation has been silently omitted
from their height.

## 5. The decisive next-jet lattice

Short coefficients and long exact contact are not yet the relevant adelic
gain.  Let `K_(D,T)=ker_Z A_(D,T)` and define the first surviving **raw** jet

\[
 B_T:K_{D,T}\longrightarrow\mathbf Z^{T+1},\qquad
 F\longmapsto
 \bigl(\partial_1^u\partial_2^{T-u}F|_{\rm leaf}(0)\bigr)_{u=0}^T.
                                                               \tag{5.1}
\]

The entries are integers because the original exponential derivations
preserve the integral polynomial ring.  The log-coordinate matrix (2.5) gives
the same leading homogeneous form; multiplying its `(u,T-u)` row by
`u!(T-u)!` recovers (5.1).

For the saturated kernel basis, let `Delta_j` be the gcd of all `j`-minors of
the matrix of `B_T`.  These determinantal divisors do not depend on the chosen
unimodular kernel basis.  When the terminal kernel has rank two, its Smith
invariants are

\[
 d_1=\Delta_1,\qquad d_2=\Delta_2/\Delta_1.                \tag{5.2}
\]

For the exact shortest primitive coefficient vector `F_D` of Section 4, put

\[
 g_D=\gcd_u B_T(F_D)_u,qquad
 c_D=\gcd_{\mathbf Q,u}
 {B_T(F_D)_u\over u!(T-u)!}.                              \tag{5.3}
\]

Here the rational gcd means the unique positive rational scalar whose quotient
leaves a primitive integer vector.  The comparison relevant to factorial
normalization is `g_D/T!`, not `g_D` by itself.  For example the canonical
truncated logarithm has normalized leading coefficient `1/T`, raw content
`(T-1)!`, and hence only `(T-1)!/T!=1/T` after normalization.

At `T=tau_D` the exact data are:

| `D` | `T` | determinantal divisors | Smith invariants | `g_D` for shortest vector | normalized content `c_D` | `g_D/T!` | top exterior `Delta_k/(T!)^k` |
|---:|---:|---|---|---:|---:|---:|---:|
| 1 | 2 | `[1]` | `[1]` | 1 | `1/2` | `1/2` | `1/2` |
| 2 | 4 | `[2]` | `[2]` | 2 | `1/4` | `1/12` | `1/12` |
| 3 | 6 | `[2,144]` | `[2,72]` | 18 | `1/8` | `1/40` | `1/3600` |
| 4 | 9 | `[432]` | `[432]` | 432 | `3/280` | `1/840` | `1/840` |
| 5 | 12 | `[864,53747712]` | `[864,62208]` | 2,592 | `1/30800` | `1/184800` | `1/4268880000` |
| 6 | 16 | `[497664]` | `[497664]` | 497,664 | `1/700700` | `1/42042000` | `1/42042000` |
| 7 | 20 | `[4478976,36110206815436800000]` | `[4478976,8062156800000]` | 1,289,945,088 | `3/565815250` | `3/5658152500` | `1/163915211331872000` |
| 8 | 25 | `[644972544000000]` | same | 644,972,544,000,000 | `25/8016470462` | `1/24049411386` | `1/24049411386` |

The final column uses `(T!)^k` as the common factorial benchmark requested
for a rank-`k` image lattice.  The actual symmetric Taylor basis has the
row-dependent weights `u!(T-u)!`; its primitive rational content is therefore
recorded separately in the `c_D` column rather than being identified with
that benchmark ratio.

This is the main arithmetic verdict.  The raw contents are large, but every
tested `g_D/T!` is a proper fraction, and the top exterior ratios are smaller
still in rank two.  Thus the quadratic rank defect does **not** carry a hidden
full-factorial finite-place surplus.  At `D=8`, for instance, the raw content
is about `6.45*10^14`, but relative to `25!` it is only
`1/24049411386`.

Equivalently, prime by prime the net valuation is that of the displayed
fraction.  The `D=8` denominator factors as

\[
 24049411386=2\cdot3\cdot7^3\cdot11^2\cdot13\cdot17\cdot19\cdot23, \tag{5.4}
\]

so there is a loss, not a gain, at precisely these factorial primes.  Large
Smith entries before dividing by `T!` must therefore not be booked as an
adelic saving.  The normalized contents remain moderately sized, but they
are denominator costs that must be paid in any Massold/product-formula ledger.

## 6. Consequence for the current route

The rank calculation changes the qualitative assessment of restricted
differential powers.  The excess line plus integrability does not merely give
the canonical degree-`T-1` truncated logarithm, nor only the `D^(3/2)` kernel
forced by dimension.  In this exact toy model it supports primitive
degree-`D` polynomials with contact about `D^2/4`, while their observed
coefficient log-height remains on the quadratic scale.  Section 5 supplies
the necessary correction: after the first surviving tensor is normalized,
the observed factorial divisibility becomes a denominator rather than an
adelic surplus.

This is still not the missing Schanuel step:

1. the result is proved only for one split linear curve and `D<=8`;
2. the constant `1/4` is below the full `(D+1)^2` one-variable window in
   Note 1466 unless the degree parameters are rebalanced;
3. exact vanishing at this algebraic toy centre has not been transported to
   a uniformly small, generator-invariant window at the transcendental
   exceptional point; and
4. no general Smith-height theorem yet controls the kernel after changing
   the conormal chart or the defining generators of the minimal locus.

The next useful target is now concrete: prove an all-`D` rank and primitive
height formula for (2.5), then determine which part survives an arbitrary
smooth exceptional conormal chart.  The finite data justify pursuing that
theorem; they do not substitute for it.

## 7. Reproducible checker

`tools/check-restricted-jet-smith-height.py` independently performs:

- exact construction of (2.5)--(2.6) for `D=1,...,8`;
- primitive row-wise denominator clearing;
- exact FLINT ranks from the dimension crossing through the first full-column
  level;
- saturated integer-kernel extraction from a unimodular HNF transform;
- LLL reduction, primitivity and exact-contact checks;
- a certified rank-two enumeration when the terminal nullity is two; and
- the first raw and normalized jet contents, determinantal divisors, Smith
  invariants, and their ratios to the appropriate powers of `T!`.

The checker also verifies, only as a finite regression assertion, the eight
values in (1.2).  It does not assert that formula beyond `D=8`.
