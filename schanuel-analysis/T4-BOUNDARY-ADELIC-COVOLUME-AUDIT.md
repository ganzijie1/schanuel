# T4 boundary adelic/covolume audit

Date: 2026-11-27

## 0. Verdict

There is a canonical same-object adelic lattice, but its purely integral and
Euclidean covolume ledger is neutral: the selected finite factors occur with
exactly the same homogeneity in the archimedean Pluecker coordinates.

Let `Lambda_T` be the saturated origin kernel, of rank `r`, and index the
selected derivative-conormal rows by `alpha=(p,h)`.  Put

```text
m_alpha=p^(T-h),
M=diag(m_alpha),
Gamma=(gamma_alpha|Lambda_T)_alpha,
Beta=M^(-1) Gamma.                                   (0.1)
```

The quotient-polynomial theorem proves that `Beta` is integral.  For every
row-labelled `r`-subset `I`, one has the exact same-minor identity

```text
Delta_I(Gamma)=m_I Delta_I(Beta),
m_I=product_(alpha in I)m_alpha.                     (0.2)
```

Cauchy--Binet puts all these coordinates into one archimedean covolume:

```text
det(Gamma^T Gamma)
 =sum_(|I|=r) m_I^2 Delta_I(Beta)^2.                 (0.3)
```

Thus the lower bound on the Gram norm contributed by the same coordinate
`I` is already `m_I |Delta_I(Beta)|`.  Dividing by the finite factor `m_I`
leaves the nonzero integer `Delta_I(Beta)`.  No Smith normalization,
unimodular source change or Euclidean covolume inequality can make that
integer have absolute value below one.

```text
SAME_MINOR_LABELLED_FACTOR:                       EXACT
GRAM_CAUCHY_BINET_LEDGER:                         EXACT
NORMALIZED_BOUNDARY_PACKET_INTEGRAL:              TRUE
PURE_LATTICE_SUBCRITICAL_INDEX_TRANSFORM:         IMPOSSIBLE
NORMALIZED_PACKET_SELECTED_PRIME_CONTENT:         ABSENT_IN_SAMPLES
ROY_ANALYTIC_PAIRING_GAIN:                        OPEN
TAUTOLOGICAL_BETA_INVERSE_METRIC_GAIN:            EXACTLY_CANCELLED
SCHANUEL_PROVED:                                  FALSE
```

The negative conclusion is specifically about a transform using only the
integral lattice and a homogeneous Euclidean/Gram pairing.  A genuinely
anisotropic Roy analytic pairing could still improve the archimedean bound,
but it must control the `r-A` boundary directions identified in the cross-h
audit.  Such a pairing has not been constructed.

## 1. The same adelic object

The lattice map is

```text
Beta: Lambda_T -> Z^S,
```

where `S` is the selected row-label set.  At the finite place belonging to
`p`, the original map `Gamma` carries the row `(p,h)` into
`p^(T-h) Z`.  Equation (0.1) removes precisely that labelled local lattice
index and no other factor.

For a fixed nonzero maximal coordinate, (0.2) is an equality in the same
integral bases.  It therefore avoids the invalid operation of taking a
finite factor from one minor and an archimedean estimate from another.

The primitive exterior content of the full rectangular `Beta` packet is the
gcd of its maximal Pluecker coordinates.  It need not contain any selected
prime.  This is expected: those primes have already been removed row by row
in (0.1), and different coordinates use different label sets.

## 2. Exact Smith/Gram experiments

On saturated origin-kernel bases, the checker obtains:

| `(A,B,T)` | normalized Smith factors | Pluecker content |
|---|---|---:|
| `(1,2,3)` | `[1,2,4]` | `8` |
| `(2,2,4)` | `[1,2,4,4,8]` | `256` |
| `(2,3,6)` | `[1,2,2,4,48,864]` | `663552` |

The selected primes are respectively `{5,7,11}`, `{5,7,11}` and
`{7,11,13,17}`.  Every displayed content is coprime to its selected primes.
The exact Gram determinants are also checked directly against the sum of
squared maximal minors in (0.3).

These experiments show two things.  First, normalization produces a genuine
integer lattice rather than a rational proxy.  Second, there is no hidden
selected-prime index left in its primitive exterior content that could fund
an additional gain.

## 3. Why integral changes do not help

A source change `V in GL_r(Z)` multiplies every maximal minor by
`det V=+-1`; it changes neither (0.2) nor exterior content.  A unimodular
target change mixes row labels.  It preserves the target lattice, but a new
coordinate no longer owns the product of the old coprime row labels.  To
force that ownership, its coefficients must carry the missing prime powers.

A non-unimodular target transform can concentrate divisibility, but its
determinant is exactly an index of the transformed target lattice.  The same
index multiplies its covolume.  Hence it is paid once at the archimedean
place and supplies no subcritical gain.

This is also immediate from homogeneity.  Scaling a row by `m_alpha` scales
both its finite ideal and every Pluecker coordinate containing that row by
`m_alpha`.  A homogeneous Gram norm records the same scaling.  Pure lattice
operations cannot distinguish the two.

## 4. What remains possible

The no-go does not apply to a non-homogeneous estimate coming from the
special functions themselves.  To progress, one needs a pairing or convex
body in which

```text
|Delta_I(Gamma(P_1,...,P_r))|_infinity
```

is bounded through the same Roy-small analytic exponential polynomials more
sharply than the operator/Gram norm of `Gamma`.  By the cross-h rank theorem,
this estimate must cover at least `r-A` independent boundary directions.

Without that extra analytic input, the normalized determinant is simply the
nonzero integer `Delta_I(Beta)`, and the product formula reads the tautology
`|Delta_I(Beta)|>=1`.

There is also no gain from defining an anisotropic metric tautologically
through the inverse selected minor.  For an invertible `Beta_I` and any
source Gram `G_src`, the transported target metric

```text
G_tgt=Beta_I^(-T) G_src Beta_I^(-1)
```

satisfies

```text
Beta_I^T G_tgt Beta_I=G_src,
det G_tgt=det G_src/det(Beta_I)^2.
```

The apparent small operator norm is therefore paid exactly by the target
metric covolume.  A useful Roy metric must be constructed independently
from analytic kernels or period estimates and then proved coercive on the
boundary quotient; it cannot be defined by transporting the desired bound
through `Beta_I^(-1)`.

## 5. Reproduction

Run:

```powershell
python computations/check_t4_boundary_adelic_covolume.py
```
