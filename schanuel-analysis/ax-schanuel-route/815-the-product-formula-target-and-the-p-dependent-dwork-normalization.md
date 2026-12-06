# The product-formula target, and why the raw Dwork row is not yet adelic

## Status

- **THEOREM:** a primitive rank-one Fitting section over a number field is
  constrained by an explicit finite-place/archimedean product-formula
  inequality.
- **THEOREM:** the usual cubic Dwork splitting parameter has local valuation
  (v_p(\pi_p)=1/(p-1)). If all primes are used simultaneously, the raw rows
  do not form one algebraic section; for a *fixed* prime, however, \(\pi_p\)
  is algebraic and may be put in \(K_p=\mathbf Q(\pi_p)\).
- **THEOREM:** at a fixed prime the resulting \(\pi_p\)-Tate charge is
  exactly product-formula neutral, so it cannot be the desired surplus.
- **REDUCTION:** the Airy row can enter the Ax--Schanuel argument only after
  a comparison theorem removes the product-neutral Tate factor and leaves a
  common algebraic (or syntomic) determinant line.
- **OPEN:** construct that period-normalized comparison line and identify its
  first Fitting divisor with the theta/circuit divisor.

## 1. A usable rank-one product-formula inequality

Let (K) be a number field and let (s_N\in K^\times) be a nonzero section
of a rank-one Fitting line.  Normalize the absolute values by the product
formula and write

\[
 D_S(s_N)=\sum_{v\in S_f} n_vv(s_N)\log N v
\]

for a finite set (S_f) of finite places.  Assume that (s_N) is integral
outside (S_f), and choose one complex embedding \(\sigma_0\).  If

\[
 D_S(s_N)\ge \alpha N-O(1),
\qquad
 -\log|\sigma_0(s_N)|\ge \beta N-O(1),
\]

while all other archimedean and finite-outside-(S_f) contributions are
bounded above by (\gamma N+O(1)), then the product formula gives

\[
 0=\sum_v n_v\log|s_N|_v
 \le -\alpha N-(\beta)N+\gamma N+O(1).
\]

Consequently, if \(\alpha+\beta>\gamma\), no such nonzero section can
exist for all sufficiently large (N).  This is the precise inequality the
Airy second Smith layer must feed; a local slope by itself is not a surplus.

The same statement applies to a non-principal Fitting ideal after replacing
`s_N` by its Arakelov determinant norm.  Thus principalizing the second
elementary divisor before the comparison loses exactly the ideal norm that
the product formula must retain.

## 2. The raw cubic Dwork normalization and the fixed-prime correction

For an odd prime (p\ne3), the standard splitting function is

\[
 \theta_p(t)=\exp(\pi_p(t-t^p)),
 \qquad v_p(\pi_p)=\frac1{p-1}.
\]

Already the coefficient of (t) is \(\pi_p\), and the marked relative
Frobenius row in Notes 802--804 contains the same period charge.  If a single
number-field element \(c\) had these localizations up to units at every odd
prime, its normalized valuations would have to satisfy

\[
 v_p(c)=\frac1{p-1}+O_p(1)
\]

with the (O_p(1)) term zero outside a fixed finite set.  This is impossible:
the left side is zero for all but finitely many finite places for a fixed
algebraic number, whereas (1/(p-1)>0) for infinitely many (p).

If one insists on using every prime simultaneously, this gives a family of
local period sections rather than one global algebraic section. This is not,
however, an obstruction to a fixed-prime product formula: \(\pi_p\) satisfies
\(\pi_p^{p-1}=-p\), hence belongs to the number field
\(K_p=\mathbf Q(\pi_p)\).

For that fixed field, every complex conjugate of \(\pi_p\) has modulus
\(p^{1/(p-1)}\), while its normalized finite valuation at the unique ramified
prime is \(1/(p-1)\). Therefore a factor \(\pi_p^m\) contributes

\[
 -m\frac{\log p}{p-1}
 \quad\text{at the finite place, and}\quad
 +m\frac{\log p}{p-1}
\]

after summing the archimedean embeddings. The two terms cancel exactly.
Thus the period charge must be removed from the surplus ledger, but it does
not prevent a fixed-prime adelic construction.

## 3. The corrected comparison target

The required object is therefore a period-normalized line (or, at fixed \(p\),
an explicitly Tate-twisted determinant line)

\[
 \mathcal L_{\mathrm{syn}}
 \longrightarrow
 \mathcal L_{\mathrm{dR}}\otimes\mathcal L_{\mathrm{cris}}^{-1}
\]

whose local trivialization records the Dwork row modulo the product-neutral
\(\pi_p\)-Tate factor, while its transition functions are algebraic and
satisfy the restricted product condition. The desired first/second Fitting comparison must then
have the form

\[
 I_1(\mathcal B_N)=I_{\theta,N},
 \qquad
 I_2(\mathcal B_N):I_1(\mathcal B_N)
   \supseteq (\text{period-normalized Airy row})_N,
\]

with the second quotient measured as an ideal, not as a separately
principalized element.  Only this normalized ideal can supply the finite
divisor \(\alpha N\) in §1 while the complex realization supplies \(\beta N\).

This identifies the exact missing theorem: a fixed-prime
syntomic/crystalline comparison for the *marked relative Airy extension*,
compatible with the Hasse--Hermite chain map and preserving the primitive
Yoneda class after quotienting the neutral Tate factor. Neither the local
Dwork calculation nor the generic relative exponential fixed-part theorem
provides this comparison by itself.

## 4. Consequence for the Ax--Schanuel route

The route remains logically viable, but the next proof obligation is now
unambiguous.  One must construct the period-normalized adelic bordered
complex before invoking the product formula.  If it is constructed with
\(\alpha+\beta>\gamma\), the resulting contradiction is the minimal-circuit
residual-arc contradiction of Note 814, and hence proves the desired
Ax--Schanuel instance.  If the normalized second quotient is only balanced
(\(\alpha+\beta=\gamma\)), the Airy slopes merely reproduce the determinant
weight and no contradiction follows.
