# Scalar rectangular Hermite--Pade carriers have an extensive height barrier

Date: 2026-11-28

## 0. Verdict

Fix `0<c<1`. Let `m` tend to infinity, let `d=d_m>=1` satisfy
`log d=o(m)`, and put `N=floor(c m d)`. If

\[
 e^{mz}+\sum_{0\le j<m,\ 0\le r<d}a_{j,r}z^re^{jz}=O(z^N),       \tag{0.1}
\]

then every real, rational, or integral normalized relation satisfies

\[
 \log\max(1,|a_{j,r}|)
 \ge \bigl(G(c)-o_{m\to\infty}(1)\bigr)md,                       \tag{0.2}
\]

for that natural rectangular growth regime, where

\[
 G(c)=c\operatorname{arctanh}(c)+\frac12\log(1-c^2)>0.           \tag{0.3}
\]

Thus changing the old square into a uniform rectangle does not remove the
height obstruction when contact consumes a fixed positive fraction of the
coefficient dimension. At `c=1/2`, (0.3) is
`3/4 log(3)-log(2)=0.130812...`; the earlier proved constant `0.1` was a
convenient nonoptimal witness.

```text
SCALAR_RECTANGLE_FIXED_CONTACT_FRACTION:             EXTENSIVE_HEIGHT
RECTANGULAR_ASPECT_RATIO_CHANGE_ALONE:               INSUFFICIENT
CAPACITY_RATE_G_OF_C:                                POSITIVE_FOR_0_C_1
CONTACT_FRACTION_TENDING_TO_ZERO:                    NOT_EXCLUDED
MATRIX_OR_SIGNED_MULTI_ANCHOR_CARRIER:               NOT_EXCLUDED
SCHANUEL_PROVED:                                     FALSE
```

## 1. Exact dual identity

For every polynomial `P` of degree less than `N`, pairing its coefficients
with the first `N` Taylor equations of (0.1) gives

\[
 P(m)+\sum_{j,r}a_{j,r}P^{(r)}(j)=0.                 \tag{1.1}
\]

It is enough to find a polynomial of degree `N-1` whose value at the marked
endpoint `m` exponentially dominates all sampled jets.

## 2. Capped equilibrium witness at general mass

The companion constrained-equilibrium audit proves that, for every
`0<c<1`, there is a density `0<=alpha_c<=1` of mass `c`. It is saturated
near both endpoints and has a free middle band. Its logarithmic potential
is constant on that free band and obeys

\[
 U_c(1)-U_c(\text{free band})=G(c).                  \tag{2.1}
\]

That audit derives (0.3) from `G'(c)=atanh(c)` and `G(0)=0`. In particular
`G'(c)>0` for `c>0`, hence `G(c)>0` without numerical input.

Choose a bounded-discrepancy subset of `{0,...,m-1}` approximating
`alpha_c`. Give selected sites full root multiplicity `d`. Adjust one site
in the free band to a multiplicity in `{0,...,d-1}` so that the total is
exactly `N-1`. Write

\[
 P_{m,d}(x)=\prod_{j=0}^{m-1}(x-j)^{n_j},
 \quad 0\le n_j\le d,
 \quad \sum_j n_j=N-1.                              \tag{2.2}
\]

Every site in the saturated endpoint bands has `n_j=d`, so all sampled
jets there vanish. Every surviving jet is based in the free middle band.
Bounded-discrepancy Abel summation, with the nearest lattice cell and the
single partial site removed explicitly, yields uniformly at those sites

\[
 \log\frac{|P_{m,d}(m)|}{|Q_j(j)|}
 \ge mdG(c)-O(d\log(md)),                             \tag{2.3}
\]

where `P(x)=(x-j)^{n_j}Q_j(x)`. The implied constant may depend on fixed
`c`, but not on `d`.

## 3. Derivatives and coefficient lower bound

For `n_j<=r<d`, Leibniz expansion and elementary symmetric bounds give

\[
 |P^{(r)}(j)|\le |Q_j(j)|\exp(O(d\log(md))).          \tag{3.1}
\]

Equations (2.3) and (3.1) imply

\[
 \max_{j,r}\frac{|P^{(r)}(j)|}{|P(m)|}
 \le \exp\{-mdG(c)+O(d\log(md))\}.                   \tag{3.2}
\]

Insert this in (1.1), use at most `md` terms, and take logarithms. Since
`d log(md)=o(md)` under `log d=o(m)`, this proves (0.2). This includes fixed,
polynomial, and all usual comparable-aspect growth. No claim is made here
for derivative depth superexponential in the number of nodes.

## 4. Design consequence

The small-contact expansion is

\[
 G(c)=\frac12c^2+\frac1{12}c^4+O(c^6).               \tag{4.1}
\]

Therefore `c=c_m -> 0` has the weaker predicted barrier `N^2/(2md)` and is
not excluded. Such a carrier must recover lost contact through a genuine
multilevel composition. The other surviving route replaces (1.1) by a
matrix, determinant, or exterior-power pairing in which several anchors can
cancel signed leading potentials.

Every new proposal should be tested against its continuum dual capacity
before finite-place saturation work begins.

## 5. Dependencies and reproduction

The equilibrium density and exact gap are proved in
`T4-H3-CONSTRAINED-EQUILIBRIUM-POTENTIAL-OPTIMIZATION-AUDIT.md`. The
degree-defect placement and jet estimate specialize at `m=d=s`, `c=1/2` to
`T4-H3-FULL-SQUARE-MONIC-HEIGHT-OBSTRUCTION.md` and the independent
`T4-H3-SQUARE-MIDDLE-PARTIAL-DUAL-AUDIT.md`.

Run

```powershell
python computations/check_t4_h3_scalar_rectangular_capacity_nogo.py
```

The checker verifies the exact rate identities, positivity, small-contact
expansion, and degree bookkeeping. The theorem itself uses the analytic
equilibrium and bounded-discrepancy argument above.
