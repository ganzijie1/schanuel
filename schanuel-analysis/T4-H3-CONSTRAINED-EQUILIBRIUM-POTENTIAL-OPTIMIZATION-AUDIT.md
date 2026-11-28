# Constrained-equilibrium optimization of the corner multiplicity potential

Date: 2026-11-28

## 0. Verdict

The piecewise-constant root density used previously is not close to the best
continuum profile.  For root mass `c=1/2` under the lattice-cap constraint
`0<=alpha<=1`, the natural constrained equilibrium density is

```text
a=(2-sqrt(3))/4,       b=1-a,

alpha_*(x)=1,                                           x in [0,a] union [b,1],
alpha_*(x)=(2/pi) asin(1/(4 sqrt(x(1-x)))),             a<x<b.
```

Its logarithmic potential `U_*(x)=integral alpha_*(y)log|x-y|dy` is constant
on the free band `[a,b]`, and

```text
U_*(1)-U_*([a,b])
  =3/4 log(3)-log(2)
  =log(3^(3/4)/2)
  =0.1308120359411369... > 0.13.                       (0.1)
```

Thus the explicit multiplicity construction can improve its proved jet-ratio
exponent from `0.1` to every fixed `gamma<0.130812...`, after a standard
bounded-discrepancy discretization of `alpha_*`.  This strictly beats all
currently computed evaluation-norm exponents through `s=12`, whose largest
value is `0.114327364566`.

It does **not** yet close the bridge.  There is no proved all-`s` estimate

```text
log sqrt(K_s(s,s)) <= (0.130812-epsilon)s^2+O(s log s), (0.2)
```

and standard constrained-energy theorems do not cover a Hermite sampling
array in which both the node count and derivative order grow like `s`.
Numerical variational calculations converge to (0.1), but are not used as a
proof of global maximality for every admissible non-equilibrium density.

```text
CONSTRAINED_EQUILIBRIUM_DENSITY_MASS_HALF:             PROVED
EQUILIBRIUM_ENDPOINT_FREE_BAND_GAP_EXACT:              THREE_QUARTERS_LOG3_MINUS_LOG2
EQUILIBRIUM_GAP_GREATER_THAN_POINT_13:                 PROVED
BOUNDED_DISCREPANCY_MULTIPLICITY_EXPONENT_BELOW_GSTAR: PROVED
FINITE_EVALUATION_EXPONENT_S4_TO_S12_BELOW_GSTAR:      VERIFIED
ALL_ADMISSIBLE_DENSITY_GLOBAL_GAP_MAXIMALITY:           NOT_PROVED
GROWING_CONFLUENCE_CHEBYSHEV_TRANSFER:                 OPEN
ASYMPTOTIC_EVALUATION_EXPONENT_STRICTLY_BELOW_GSTAR:   NOT_PROVED
SCHANUEL_PROVED:                                       FALSE
```

## 1. General mass and the exact density

It is useful to retain a mass parameter `0<c<1`.  Put

```text
a_c=(1-sqrt(1-c^2))/2,       b_c=1-a_c,

alpha_c(x)=1,                                             x outside (a_c,b_c),
alpha_c(x)=(2/pi) asin(c/(2 sqrt(x(1-x)))),               a_c<x<b_c.       (1.1)
```

Write `u=2x-1` and `d_c=sqrt(1-c^2)`.  Differentiation in `c` gives, including
the cancellation of the moving-boundary terms,

```text
partial_c(alpha_c(x)dx)=du/(pi sqrt(d_c^2-u^2)),  |u|<d_c.                (1.2)
```

The right side is the arcsine probability measure on `[-d_c,d_c]`.
Since `alpha_0=0`, (1.2) proves `integral alpha_c=c`; it also proves
`0<=alpha_c<=1` directly.

For `|u|<=d_c`, the classical arcsine-potential identity is

```text
integral_(-d_c)^(d_c) log(|u-v|/2) dv/(pi sqrt(d_c^2-v^2))
  =log(d_c/4).                                                            (1.3)
```

If `x` lies in the final free band, it lies in the free band for every
parameter between `0` and `c`.  Integrating (1.3) in the mass parameter shows
that `U_c` is constant on `[a_c,b_c]`.  Outside the band the corresponding
arcsine potential is strictly larger, so `U_c` is strictly larger on the
interior of each saturated component.

These are precisely the Frostman inequalities for the logarithmic-energy
problem with upper constraint `dx`.  Existence, uniqueness, the variational
characterization, and saturation are instances of Dragnev--Saff's constrained
energy theorem [Constrained energy problems with applications to orthogonal
polynomials of a discrete variable](https://www.math.vanderbilt.edu/saffeb/texts/168.pdf),
Theorem 2.1 and the subsequent saturation results.  Their potential has the
opposite sign, `log(1/|x-y|)`.

## 2. Exact endpoint-to-band gap

At the endpoint `u=1`, the arcsine identity becomes

```text
partial_c U_c(1)=log((1+c)/4),
partial_c U_c(free band)=log(sqrt(1-c^2)/4).                              (2.1)
```

Hence the gap `G(c)` satisfies

```text
G'(c)=log((1+c)/sqrt(1-c^2))=atanh(c),       G(0)=0,
G(c)=c atanh(c)+(1/2)log(1-c^2).                                      (2.2)
```

At `c=1/2`, this is exactly

```text
G_*=3/4 log(3)-log(2)=0.1308120359411369... .                            (2.3)
```

The checker proves `G_*>13/100` using rational upper and lower bounds for
logarithms from the `atanh` series.  Floating-point quadrature is used only to
check the shape of (1.1)--(1.3), not the strict inequality.

## 3. Transfer to an explicit multiplicity polynomial

The density is monotone on each half of the free band and has only integrable
square-root edge behavior.  Quantile rounding, or cumulative floor rounding,
therefore gives subsets `E_s` of the grid with

```text
#(E_s intersect [0,x])-s integral_0^x alpha_*(t)dt=O(1)                  (3.1)
```

uniformly in `x`; the endpoint can be included by changing `O(1)` sites.
Abel summation with the nearest cell split off then yields

```text
(1/s) sum_(j in E_s, j!=i) log(|i-j|/s)
  =U_*(i/(s-1))+O(log(s)/s).                                             (3.2)
```

The same full-multiplicity and parity-correction construction from
`T4-H3-CORNER-EXPLICIT-MULTIPLICITY-UPPER-BOUND.md` consequently gives, for
every fixed `gamma<G_*`,

```text
rho_s <= exp(-gamma s^2+O(s log s)),
q_s   <= exp(-2 gamma s^2+O(s log s)).                                  (3.3)
```

The strict loss `gamma<G_*` avoids making an unjustified claim about the
coefficient hidden in the discretization error.  Any fixed value such as
`gamma=0.13` is rigorous.

## 4. What is optimized, and what is not

The profile (1.1) is the unique minimizer of the capped logarithmic energy,
and therefore the unique profile satisfying the associated constrained
Frostman system.  In that equilibrium class, (2.3) is exact and sharp.

The stronger statement

```text
U_alpha(1)-ess sup_(alpha<1) U_alpha <= G_*                              (4.1)
```

for every measurable `0<=alpha<=1` of mass `1/2` is not taken from the
energy-minimization theorem alone: its objective includes a marked endpoint
and a free set depending on `alpha`.  A discretized maximin linear program,
with saturated edge cells and cell-averaged logarithmic kernels, converges
toward `G_*` and the density (1.1).  This is strong evidence for (4.1), not an
analytic proof.  A rigorous proof should be formulated as a marked-point
weighted Chebyshev duality theorem or an obstacle-problem comparison theorem.

There is an equally important second missing transfer.  Dragnev--Saff,
Theorem 3.3, relates constrained equilibrium measures to ordinary discrete
`L^p` extremal polynomials.  R. Pierre's
[Extremal Properties of Constrained Tchebychev Polynomials](https://doi.org/10.4153/CJM-1986-044-1)
gives derivative extremal results for incomplete polynomials with prescribed
endpoint factors.  Neither theorem is uniform in the present triangular
regime of `s` nodes, derivative orders `0,...,s-1`, and degree `s^2/2`.

The closest discrete asymptotic precedents are Kuijlaars--Van Assche,
[Extremal Polynomials on Discrete Sets](https://doi.org/10.1112/S0024611599011864),
which derives constrained-energy asymptotics for ordinary discrete extremal
polynomials, and Baik--Kriecherbauer--McLaughlin--Miller,
[Uniform Asymptotics for Polynomials Orthogonal With Respect to a General
Class of Discrete Weights](https://arxiv.org/abs/math/0212149), which turns a
meromorphic discrete Riemann--Hilbert problem into a jump problem and treats
bands and saturated regions.  The exact research target is a block/confluent
extension of that pole-removal transformation in which each node carries a
Jordan jet of size `s`.

## 5. Consequence for the height inequality

The bridge from the multiplicity polynomial to the corner coefficient is

```text
|w_s-p(s)/p_corner| <= sqrt(K_s(s,s)) rho_s.                             (5.1)
```

The exact finite computations give

```text
max_(4<=s<=12) log(sqrt(K_s(s,s)))/s^2
  =0.114327364566 < 0.13 < G_*.                                          (5.2)
```

Thus the optimized density wins on every audited finite case.  The remaining
theorem is asymptotic, not numerical:

```text
limsup_(s->infinity) log(sqrt(K_s(s,s)))/s^2 < G_*.                      (5.3)
```

The observed increase in the finite exponents makes equality with `G_*` a
serious possibility.  If equality holds, global Cauchy--Schwarz is
asymptotically sharp and cannot close the height bridge; one would then need
a signed/reflection-block correlation estimate for the actual non-corner jet
vector.  This identifies the most relevant disciplines and tools:

1. constrained logarithmic potential and obstacle problems, for (4.1);
2. weighted/incomplete Chebyshev theory, for a marked endpoint dual;
3. discrete orthogonal polynomials and Riemann--Hilbert steepest descent, for
   the node-discrete transfer;
4. Sobolev and matrix orthogonal polynomials with growing derivative order,
   for the confluent Christoffel function;
5. determinantal ensembles and boundary free-energy large deviations, for
   the exact exponent and its next-order signed correction.

## 6. Reproduction

Run

```powershell
python computations/check_t4_h3_constrained_equilibrium_potential.py
```

The checker keeps only `O(n^2)` floating-point entries for optional grids up
to `n=120` and otherwise uses constant memory.  Exact rational log intervals
certify (2.3); quadrature and linear programming are explicitly labelled as
numerical diagnostics.
