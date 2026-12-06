# Amice existence theorems do not bound the primitive-packet lambda invariant

## Status

`IMPORTED`: Amice transforms identify bounded measures with integral power
series; finite-order distribution theorems control coefficient growth;
Lazard--Weierstrass preparation counts zeros of a fixed series; Katz and the
elliptic-polylogarithm constructions interpolate torsion specializations.
`THEOREM`: finite order, rationality, and vanishing `mu` do not, separately or
together, bound the `lambda` invariant of a matrix Wronskian.  `BARRIER`: no
cited theorem supplies an `O(Q^2)` bound for the primitive torsion packet as
`Q` grows.

## 1. The determinant whose order is needed

Let `V_Q` be the two-sheet primitive packet.  For prime `Q`,

\[
 n=|V_Q|=J_2(Q)=Q^2-1.                                         \tag{1.1}
\]

On one Teichmuller component write the component measures as `mu_v` and
their Amice transforms as

\[
 A_v(T)=\int_{\mathbf Z_p}(1+T)^x\,d\mu_v(x)\in O[[T]].         \tag{1.2}
\]

After the triangular coordinate change of Note 487, the higher Bockstein
determinant is an initial-coefficient/Fitting form of the vector `(A_v)`.  A
convenient scalar proxy is its Hasse-Wronskian

\[
 W_Q(T)=\det\bigl(\partial_T^{[i]}A_v(T)\bigr)_
 {0\leq i<n,\ v\in V_Q}.                                       \tag{1.3}
\]

If `W_Q` is nonzero, write

\[
 W_Q(T)=\pi^{\mu_Q}P_Q(T)U_Q(T),                               \tag{1.4}
\]

where `P_Q` is distinguished and `U_Q` is a unit.  The required
Weierstrass order is `lambda_Q=deg P_Q`.  For the aggregate Fitting target,
mere finiteness for every fixed `Q` is useless; one needs at least an
effective estimate comparable with

\[
 \lambda_Q=O(n)=O(Q^2),                                        \tag{1.5}
\]

with compatible control as `p` also varies.

## 2. What Amice and finite-order distribution theory proves

Amice's transform gives an isomorphism between bounded `O`-valued measures
on `Z_p` and `O[[T]]`: the coefficient of `T^m` is
`int binom(x,m)dmu`.  Amice--Velu and Vishik extend interpolation to
finite-order distributions.  Their order hypotheses give growth estimates
for these coefficients, of the form required for convergence on a specified
open disc.

These are **vertical coefficient-growth bounds**.  They do not bound the
first index at which a coefficient is a unit.  For every `N`, the polynomial

\[
 A_N(T)=T^N                                                     \tag{2.1}
\]

is the Amice transform of a bounded measure.  It has distribution order
zero, is rational, has `mu(A_N)=0`, and has

\[
 \lambda(A_N)=N.                                                \tag{2.2}
\]

Thus no bound for `lambda` follows from distribution order, even before a
torsion packet is introduced.

Lazard's zero theorem and Weierstrass preparation say that a fixed nonzero
series has only the number of zeros prescribed by its Newton polygon on a
fixed closed disc.  They identify `lambda(A)` after the coefficients of `A`
are known; they provide no a priori upper bound on it for a family.

## 3. The matrix counterexample

The scalar example survives every entrywise strengthening relevant here.
For arbitrary `n,N>=1`, put

\[
 A_j(T)=T^{N+j},\qquad 0\leq j<n.                               \tag{3.1}
\]

All entries are bounded-measure transforms, polynomials, finite-order
distributions of order zero, and have vanishing `mu`.  The ordinary
Wronskian is exactly

\[
 \det\bigl((d/dT)^iA_j(T)\bigr)_{0\leq i,j<n}
 =\left(\prod_{0\leq a<b<n}(b-a)\right)T^{nN}.                 \tag{3.2}
\]

After removing the constant `p`-content of the Vandermonde, its Weierstrass
degree is

\[
 \lambda=nN,                                                    \tag{3.3}
\]

which is arbitrary.  Hence even a vector of rational, order-zero,
`mu=0` Amice transforms has no entrywise-theoretic Wronskian bound.

Suppose, more optimistically, one proved that every component transform were
a polynomial of degree at most `d_Q`.  The generic degree estimate from
(1.3) would still be

\[
 \deg W_Q\leq nd_Q-{n(n-1)\over2}.                              \tag{3.4}
\]

With both `n` and `d_Q` of order `Q^2`, this is an `O(Q^4)` estimate, not
(1.5).  An `O(Q^2)` result therefore needs a **collective basis or ramification
theorem**, not separate rationality bounds for the entries.

## 4. Rational-function measures and the Gamma transform

Sinnott's rational-function-measure method must not be conflated with (1.2).
It starts from a rational function with controlled poles, constructs a
measure, and then applies a p-adic `Gamma`/Mellin transform.  The resulting
p-adic `L`-function is generally not itself the original rational function.
Sinnott's theorem controls the `mu` invariant by reduction of the rational
function.  Rosenberg subsequently proves an upper bound for `lambda` in this
scalar rational-input setting.

This is the one imported result that is genuinely quantitative about
`lambda`, but it does not apply automatically to `W_Q`:

1. no cited Katz or theta theorem identifies `W_Q` as the scalar
   `Gamma`-transform of one rational function;
2. a determinant of `n` translated component transforms is not the transform
   of their determinant, since the transform is linear rather than
   determinantal;
3. the rational input and its pole set would vary with the full primitive
   level-`Q` packet; and
4. the theorem is not stated as a conductor-uniform packet estimate, so one
   still needs a uniform complexity bound for the level-dependent rational
   inputs and proof that determinant formation preserves it.

Even granting entrywise rational-function presentations would return to the
`O(Q^4)` generic determinant bound in (3.4).

## 5. Torsion specialization and elliptic polylogarithms

Katz constructs a universal Eisenstein measure and proves its moment
interpolation, including level structure.  Bannai--Kobayashi construct the
two-variable Eisenstein--Kronecker measure from translated reduced theta
functions in the ordinary CM setting.  Bannai--Kobayashi--Tsuji identify
prime-to-`p` torsion specializations of the p-adic elliptic polylogarithm with
p-adic Eisenstein--Kronecker numbers.  Bannai--Kings give the corresponding
ordinary modular-curve/syntomic relation with Katz's measure.

These theorems provide:

1. existence and integrality of the measures;
2. interpolation of every fixed torsion specialization;
3. distribution relations under isogenies and torsion translation; and
4. compatibility with Gauss--Manin and Frobenius structures.

They do not provide:

1. linear independence of all primitive level-`Q` Amice transforms;
2. a nonzero formula for their Wronskian;
3. a bound for the first unit coefficient of that Wronskian; or
4. constants uniform in a packet of `J_2(Q)` torsion components.

Distribution relations control sums and traces between levels.  They do not
bound the ramification divisor of the complete determinant and may themselves
create relations among components.  Torsion specialization is therefore an
existence theorem, not a Weierstrass-order estimate.

## 6. What Iwasawa theory adds, and what it does not

Ferrero--Washington proves `mu=0` for cyclotomic p-adic `L`-functions of
abelian number fields.  In power-series terms this says that **some**
coefficient is a unit.  It gives no bound for the index of the first such
coefficient, which is `lambda`.  The cyclotomic main conjecture can identify
that degree with the corresponding Iwasawa-module invariant, but does not
bound it uniformly as the character conductor grows.

Known calculations and random-matrix laws for varying Dirichlet characters
do not repair this gap: they are either finite computations or heuristics,
not a theorem for the primitive elliptic packet.  Nor can scalar
`p`-adic-`L`-function bounds simply be summed: `W_Q` measures joint linear
dependence and may have zeros not present in any individual entry.

The precise comparison is therefore:

| Input theorem | What it yields | Missing for `W_Q` |
|---|---|---|
| Amice / finite order | convergence and coefficient growth | first unit index |
| Weierstrass / Lazard | zero count of a known series | family bound |
| Katz measure | integral moments | determinant primitivity |
| torsion polylog specialization | values and distribution | joint Wronskian bound |
| Ferrero--Washington | `mu=0` | any `lambda` bound |
| Sinnott--Rosenberg | scalar bound from rational pole data | rational determinant model and uniform `Q` count |

## 7. Refined target

The needed new theorem can be stated without invoking all p-adic
`L`-functions:

### TARGET 7.1 (primitive-packet Weierstrass bound)

For the two vertical primitive level-`Q` sheets and every good ordinary
prime, prove that the normalized determinant (1.3) is nonzero and

\[
 \lambda(W_Q)\leq C Q^2                                      \tag{7.1}
\]

with `C` independent of `Q` and with sufficient uniformity in `p` to sum the
local Fitting losses.

Possible mechanisms are a common-pole linear-series theorem with bounded
total ramification, a primitive character diagonalization reducing the
determinant to controlled scalar factors, or an integral unitriangular basis
of component Amice transforms.  None is supplied by the original
Amice--Velu, Katz, elliptic-polylogarithm, Ferrero--Washington, Sinnott, or
Rosenberg theorems.  Until one of these collective structures is proved,
Note 487's `O(Q^2)` Weierstrass target remains genuinely new.
