# Depth-one EAJLB: minimal quantitative specification

> **REJECTED TARGET (2026-11-24).**  The universal jet lower bound specified
> below is false.  Waldschmidt's auxiliary-function theorem, as used in Roy
> (2001), constructs nonzero Roy-box polynomials with the forbidden small jets
> for every actual exponential tuple, including `(log 2,log 3)`.  This file is
> retained only as an audit trail.  The corrected logical target and proof
> interface are in `EAJLB-INVALIDATION-AND-CORRECTED-TARGET.md`.

## 1. Certified input

Fix `l >= 1`.  Let

```text
F_1,...,F_l in Z[X_1,...,X_l,Y_1,...,Y_l]
```

and let `xi in C^l`, `eta_i=exp(xi_i)`, satisfy

```text
F_i(xi,eta)=0  for every i.
```

Write

```text
partial_exp,j = partial/partial X_j + Y_j partial/partial Y_j
J_exp(F)(xi,eta) = det((partial_exp,j F_i)(xi,eta))_(i,j).
```

The depth-one Khovanskii certificate condition is

```text
J_exp(F)(xi,eta) != 0.
```

The certificate `K=(F,xi,eta)` is fixed.  Constants may depend arbitrarily on
its finite algebraic description, on `abs(J_exp)^(-1)`, and on a fixed local
isolation radius.  They may not depend on the growing Roy parameter `N` or on
the auxiliary polynomial.

## 2. Roy grid and jets

For `m=(m_1,...,m_l)` put

```text
z_m = sum_j m_j xi_j,
w_m = product_j eta_j^(m_j) = exp(z_m).
```

On `G_a x G_m` use the invariant derivation

```text
D = partial/partial Z + W partial/partial W.
```

Fix the already verified admissible exponents

```text
t_0=1.2, t_1=0.5, s_0=1.25, s_1=0.7, u=1.3.
```

For a nonzero `P in Z[Z,W]` in the Roy box

```text
deg_Z P <= N^t_0,
deg_W P <= N^t_1,
log H(P) <= N,
```

define

```text
Jet_N(P;xi) = max abs((D^k P)(z_m,w_m)),
```

where `0 <= k <= N^s_0` and `0 <= m_j <= N^s_1`.

## 3. Minimal separation theorem

The required depth-one statement is:

> **D1-EAJLB(l).**  If the coordinates of `xi` are linearly independent over
> `Q` and `K` is a depth-one Khovanskii certificate, then there are
> `epsilon>0`, `C_K>0`, and `N_K` such that, for every `N>=N_K` and every
> nonzero `P` in the Roy box,
>
> ```text
> Jet_N(P;xi) >= exp(-C_K*N^(u-epsilon)),
> ```
>
> after excluding only exact-zero alternatives proved by a separate
> bidegree-preserving multiplicity theorem.

This exponent is deliberately stronger than `exp(-N^u)`: any fixed `C_K` is
eventually absorbed by `N^epsilon`.  Consequently D1-EAJLB contradicts the
auxiliary polynomials supplied by failure of Schanuel, after Kirby's reduction
to an essential exponentially algebraic counterexample.

## 4. Required factorization of a proof

A proof counts as non-circular only if it factors through explicit objects of
the following kind.

1. **Jet lattice.**  Construct the integral coefficient lattice, the full
   grid-jet evaluation map, and its saturated kernel filtration while
   preserving `deg_Z` and `deg_W` separately.
2. **Exact multiplicity.**  Prove that total exact vanishing forces the
   permitted algebraic-subgroup alternative or `P=0`; a total-degree single
   point estimate is insufficient.
3. **Certificate propagation.**  Use the equations `F_i` and the nonzero
   exponential Jacobian to turn small values at the chosen complex point into
   a global arithmetic object with a product-formula lower bound.  The output
   must retain a main gain of order strictly above `N^(u-epsilon)`.
4. **Slope/determinant comparison.**  Apply the lower bound on every saturated
   quotient that can carry the kernel, not only to the full evaluation matrix.
5. **Explicit budget.**  Pay coefficient height, both bidegrees, derivative
   factorials, grid growth, denominator clearing, and the determinant or
   resultant height.  The final inequality must be strict for the fixed
   parameter tuple above.

The third item is the new theorem.  Items 1, 2, 4, and 5 can reuse the Roy,
Ghidelli, multigraded resultant, and local lattice-slope toolchains, but none
of those results supplies certificate propagation.

## 5. Non-circularity test

The following do not prove Item 3:

- applying an arithmetic Nullstellensatz directly to `(xi,eta)`, because its
  coordinates need not be algebraic;
- using the analytic inverse-function theorem, because isolation gives no
  product-formula lower bound;
- assigning an atom to the chosen complex embedding without independently
  bounding the height cost at every other place;
- assuming injectivity of the numerical period map or motivic weight
  stability, since the two-logarithm instance is already equivalent to the
  required algebraic independence;
- invoking RH, GRH, Frobenius purity, or automorphic nonvanishing without a
  theorem that produces the grid-jet arithmetic object above.

A valid certificate-propagation lemma must display its nonzero global object
and prove both its upper bound from the small jets and its lower bound from a
product formula or an independently established transcendence measure.

## 6. Mandatory two-logarithm instance

Take

```text
xi=(log 2,log 3),  eta=(2,3),
F_1=Y_1-2,         F_2=Y_2-3.
```

Then

```text
J_exp(F)(xi,eta)=det(diag(2,3))=6 != 0.
```

Thus this is the simplest perfectly conditioned depth-one certificate.  Any
proof of D1-EAJLB(2) immediately proves the algebraic independence of
`log 2` and `log 3`; in particular it proves `log 2 * log 3` irrational.

This pressure test shows exactly why local conditioning is not the missing
ingredient: the Jacobian is already the integer `6`.  The missing information
is global arithmetic separation of values along the exponential grid.

## 7. Literature boundary

Roy's 2001 criterion supplies the Schanuel-equivalent grid formulation, and
his 2013 theorem supplies a single-point small-value estimate on
`G_a x G_m`.  Known multiplicity bounds for exponential polynomials control
exact zeros, not the arithmetic size of a nonzero value at a specified
transcendental isolated zero.  Arithmetic Nullstellensatz and arithmetic
Bernstein--Kushnirenko estimates apply to algebraic polynomial systems over
product-formula fields and therefore do not establish Item 3.

Primary references:

- D. Roy, *An arithmetic criterion for the values of the exponential
  function*, Acta Arith. 97 (2001), 183--194.
- D. Roy, *A small value estimate for `G_a x G_m`*, Mathematika 59 (2013),
  333--363.
- M. Sombra, *A sparse effective Nullstellensatz*, Adv. Appl. Math. 22
  (1999), and the later intrinsic arithmetic Nullstellensatz estimates.
- C. D'Andrea, T. Krick, and M. Sombra, *Heights of varieties in multiprojective
  spaces and arithmetic Nullstellensatze*.

## 8. Research decision

The Schanuel proof phase starts only after certificate propagation is proved
at least for the two-logarithm instance with a mechanism that plausibly scales
to arbitrary fixed depth-one systems.  Until then, RH-corpus extraction is
restricted to candidate product-formula, height, determinant, and
local-to-global components that could instantiate Item 3.
