# I1 audit: the windowed one-sided Landau theorem

## Scope

This note audits the complete local-source import closure of
`Development.AutomorphicArithmetic.DedekindLFunctions.LandauTheorems.landauWindow`:

```text
16 local Lean modules
1,194 source lines
44 explicit source declarations
```

All 16 modules and all 44 declaration bodies or structure/definition fields
have been read.  Mathlib dependencies are not re-proved here; their exact
proof-term contribution will be recorded after the compiled dependency graph
is available.

## The theorem

Let `g : R -> R`, `Phi : C -> C`, and let `Z` be an isolated set in the
right half-plane.  `PoleData g Phi Z` says:

1. `g` is measurable and `|g(u)| <= C exp(2u)` for `u>=0`;
2. for `Re(s)>2`, `Phi(s)` is the Laplace transform of `g`;
3. `Phi` is holomorphic in `Re(s)>0` away from `Z`;
4. each `rho in Z` is a nonzero simple pole;
5. a real pole has positive real residue.

For `0<theta<1` and `delta>0`, `WindowHypU g theta delta` says that for
every `eta>0` and every lower scale `U0`, there is a later window
`[U,(1+delta)U]` and a nonnegative integrable function `R` such that

```text
g(u) <= R(u),
integral R(u) exp(-theta*u) du <= exp(eta*U).
```

The conclusion of `landau_window` is

```text
rho in Z  ==>  Re(rho) <= theta.
```

Only a one-sided bound on `g` is assumed on a sparse sequence of windows.

## Declaration ledger

### Prime-sum interfaces

- `ramp`, `Gchi`, `G`: corrected first Riesz means.
- `CharFamily`, `Gm`, `ZeroFree`, `WindowHyp`: finite weighted families and
  their multiplicative-variable window hypothesis.
- `gm`, `zeroSet`, `famD`, `GmLevel`, `ZeroFreeAbove`,
  `LandauZeroFreeCriterion`: additive-log-variable and level-family wrappers.
- `PoleData`, `WindowHypU`: the abstract analytic interface actually used by
  `landau_window`.

These definitions introduce no proof assumption beyond the fields explicitly
listed in `PoleData` and `WindowHypU`.

### Gamma-kernel calculus

- `kernel_integral`: exact gamma integral
  `integral u^k exp(-a u)/k! = a^(-k-1)`.
- `landau_kernel_max`: pointwise bound
  `u^k exp(-a u)/k! <= a^(-k)`.
- `landau_tails_integrable`: integrability of the kernel.
- `landau_tails_chernoff`: two-sided exponential tilting outside `[U,V]`.
- `landau_tails_pow`: converts a tilted inverse power to a chosen base.
- `landau_tails`: chooses `sigma>2` and `k>=U` so the full tail outside
  `[U,(1+delta)U]` is `O(sigma^(-k))`.

The constants in `landau_tails` are deliberately very loose.  The proof needs
only a strict separation of exponential bases, not optimal constants.

### Differentiation of the Laplace transform

- `iteratedDeriv_laplace_int`: domination kernel is integrable.
- `iteratedDeriv_laplace_meas`: strong measurability.
- `iteratedDeriv_laplace_bound`: uniform local domination in `Re(s)>2`.
- `iteratedDeriv_laplace_hasDerivAt`: one differentiation under the integral.
- `iteratedDeriv_laplace`: induction to every derivative order.
- `landau_coeff`: normalized high derivatives of `Phi` are gamma-weighted
  Laplace integrals of `g`.

The sign is checked explicitly: multiplying the `k`th derivative by
`(-1)^k` changes `(-u)^k` to `u^k`.

### Window inequality

- `landau_window_ineq_int`: global-growth tail integrability.
- `landau_window_ineq`: combines the shifted derivative norm with the real
  part of the unshifted derivative.

The central algebra is

```text
|g(u)| w(u) + g(u) w(u) = (|g(u)|+g(u)) w(u).
```

On the window, `g<=R` and `R>=0` imply `|g|+g<=2R`; outside the window,
global growth gives the tail bound.  This is why an upper bound alone is
enough.  There is no hidden replacement of `g<=R` by `|g|<=R`.

### Pole geometry and local asymptotics

- `landau_finite`: local isolation plus compactness makes the pole set finite
  in a closed ball contained in the positive half-plane.
- `eq_ofReal_sub_of_dist_le_of_le_sub_re`: equality case forcing the nearest
  point to be real.
- `landau_dichotomy`: either an off-axis candidate exists closer than the
  real boundary, or the unique nearest obstruction is a real pole.
- `landau_nearest_equi`: except at one explicit ordinate, two distinct poles
  cannot be equidistant from `sigma+i*gamma`.
- `landau_nearest`: avoids the finite set of exceptional ordinates and obtains
  a ball with exactly one pole.
- `landau_cauchy`: Cauchy estimate for normalized iterated derivatives.
- `landau_pole_asym_deriv`: exact derivatives of `c/(s-rho)`.
- `landau_pole_asym`: subtracts the principal part, fills the removable
  singularity, and applies the Cauchy estimate to the holomorphic remainder.
- `landau_pole_re_le_bound`, `landau_pole_re_le`: the Laplace growth
  representation first confines all poles to `Re(rho)<=2`.

The off-axis isolation is not an assumption: it is constructed from the
finite pole set.  The real-pole branch explicitly uses positivity of the
real residue; the nonreal branch uses the norm of the principal part.

### Final comparison

- `landau_growth_contra`: if `0<d<e`, a sufficiently small exponential loss
  in `U` cannot compensate for the ratio `(e/d)^k` when `k>=U`.
- `landau_window_contra`: accommodates two upper bases `e` and `E`, with
  `e<=E`.
- `landau_window_key`: packages the window inequality and tail estimate into
  a derivative upper bound uniform in the vertical shift `gamma`.
- `landau_window_re_pos`: ensures every local ball used remains in the
  positive half-plane.
- `landau_window`: isolates a hypothetical pole with `Re(rho)>theta`, applies
  the principal-part lower bound, and contradicts `landau_window_key`.

## Informal proof

Choose `sigma>2` far enough to the right.  For each large selected window,
choose an integer `k>=U` so the normalized gamma kernel

```text
K_k(u)=u^k exp(-sigma*u)/k!
```

has negligible mass outside the window.  Differentiation under the Laplace
integral gives

```text
(-1)^k Phi^(k)(s)/k! = integral g(u) u^k exp(-s*u)/k! du.
```

At `s=sigma+i*gamma`, add the norm of this integral to the real part of the
same integral at `s=sigma`.  On the window the integrand is bounded by
`(|g|+g)K_k <= 2 R K_k`; outside it is bounded by the global `exp(2u)`
growth.  Consequently, for every `eta>0`, arbitrarily far out there are
`U,k` such that, uniformly in `gamma`,

```text
|Phi^(k)(sigma+i*gamma)|/k!
  + Re((-1)^k Phi^(k)(sigma))/k!
    <= C exp(eta U)/(sigma-theta)^k.
```

Assume a pole has real part greater than `theta`.  Local finiteness gives two
cases.  If the closest relevant obstruction can be taken off the real axis,
move vertically to a generic ordinate so a ball contains exactly one pole.
If not, the nearest pole is a unique real pole.  Subtracting its simple
principal part and applying Cauchy's estimate to the holomorphic remainder
gives a lower term `c/d^k` plus an error `M/e^k`, where

```text
0 < d < e <= sigma-theta.
```

For a nonreal pole the lower term comes from a norm at the shifted point; for
a real pole it comes from the positive real residue at `sigma`.  Thus

```text
c/d^k <= M/e^k + C exp(eta U)/(sigma-theta)^k.
```

Choose `eta` smaller than half the logarithmic gap between the bases.  Since
`k>=U`, the right side is eventually strictly smaller than the left side, a
contradiction.

## Audit result

At source level, all 44 declarations in the local closure support the stated
theorem and the advertised one-sided mechanism.  No unused hypothesis is
being smuggled into the conclusion, and the two cancellation-sensitive pole
cases are distinct in the proof.

Remaining before I1 is globally closed:

1. compile these modules at the pinned revisions;
2. obtain their exact axiom and proof-term dependency closures;
3. reconcile the abstract `PoleData` and `WindowHypU` fields with the later
   concrete Dirichlet-family construction (this belongs mainly to I3/I4).
