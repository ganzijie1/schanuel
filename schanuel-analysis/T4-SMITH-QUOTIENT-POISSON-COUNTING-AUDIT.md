# T4 Smith-quotient Poisson counting audit

Date: 2026-11-27

## 0. Verdict

Let `Lambda` be the saturated origin-jet lattice.  At each level write
`ell_c R_c=D_c g_c` with primitive integral source row `g_c`, explicitly
choose a source modulus `m_c`, let `Gamma` be the intersection of the
kernels of `g_c mod m_c`, and put

```text
q=[Lambda:Gamma].
```

This typing is essential: the target cokernel character `ell_c/D_c` pulls
back to the integral row `g_c` and is trivial as a `Q/Z` character on
`Lambda`.  The reduction `g_c mod m_c` is a second, separately owned source
quotient.  Choosing `m_c=D_c` is possible when `g_c` is primitive, but the
target Smith index is not automatically a source-escape gain.

Poisson summation gives an exact quotient-sensitive replacement for the
coefficient-blind volume argument.  If `f>=0` is smooth and supported in
the actual Waldschmidt body `K`, then

```text
sum_(x in Lambda\Gamma) f(x)>0                         (0.1)
```

as soon as the zero-frequency density gap dominates two explicitly named
dual theta tails.  This is a genuine sufficient condition for
`TopSmithShortBodyEscape`, and it can also be used with a discrete Gaussian
plus an explicit outside-`K` tail.

The available Roy/Waldschmidt estimates do **not** verify that condition.
They control the number and span of short integral points but do not bound
the anisotropic shifted-dual distances of the nontrivial characters of
`Lambda/Gamma`.  A single quotient character may be supported on a thin
direction.  Then the boundary/Fourier error is as large as the density main
term, independently of the volume in all other directions.

At the active tuple, the possible obstruction is also visible on
logarithmic scale.  The rigorously known critical quantity is the full
return index (or the raw last-jet divisor), not a proved asymptotic for one
largest Smith factor and not an automatically owned source modulus:

```text
coefficient radius                  H_N=exp(N^(1+o(1))),
full return-index/divisor scale     Q_N=exp(Theta(N^(27/20))),
smallest shift allowed by index-only data  1/Q_N,
H_N/Q_N                             ->0.                (0.2)
```

Thus index-only data permit an abstract primitive character to be almost
constant throughout the coefficient box.  This does not assert that the
actual largest cyclic factor has size `Q_N`: only the total index has that
proved scale.  The large finite index is not a mixing advantage unless one
proves both the size and the anisotropic separation of the **specific**
top-Smith covector in a direction on which `K` is thick.

```text
POISSON_QUOTIENT_ESCAPE_IDENTITY:                 PROVED
COMPACT_BUMP_FOURIER_ESCAPE_CRITERION:             PROVED
DISCRETE_GAUSSIAN_TAIL_ESCAPE_CRITERION:           PROVED
VOLUME_WITHOUT_THIN_DIRECTION_CONTROL:             INSUFFICIENT
DAVENPORT_LIPSCHITZ_UNIFORM_ERROR_AT_ACTIVE_BODY:   NOT SUPPLIED
LARGE_SIEVE_WITHOUT_CHARACTER_SEPARATION:          INSUFFICIENT
ACTIVE_INDEX_ONLY_SHIFT_TIMES_WIDTH_LOWER_BOUND:   NONE
QUOTIENT_AWARE_WALDSCHMIDT_PIGEONHOLE:             FAILS_BY_LOG_EXPONENT_3/100
CURRENT_TOP_SMITH_POISSON_ESCAPE:                  OPEN
SCHANUEL_PROVED:                                   FALSE
```

## 1. Exact quotient Poisson identity

Write `Lambda*` and `Gamma*` for the dual lattices.  Since
`Gamma subset Lambda` has index `q`,

```text
Lambda* subset Gamma*,       covol(Gamma)=q covol(Lambda).
```

For every Schwartz function `f` on the real span, Poisson summation gives

```text
W_f := sum_(x in Lambda\Gamma) f(x)
     = 1/covol(Lambda) [
          (1-1/q) sum_(y in Lambda*) fhat(y)
          -(1/q) sum_(y in Gamma*\Lambda*) fhat(y)
       ].                                                (1.1)
```

The same formula follows from character orthogonality.  A character
`chi` of `Lambda/Gamma` is represented by a coset
`alpha_chi+Lambda*` in `Gamma*/Lambda*`, and

```text
sum_(x in Lambda) chi(x)f(x)
 = 1/covol(Lambda)
   sum_(y in alpha_chi+Lambda*) fhat(y).                 (1.2)
```

This identifies the exact datum missing from a homogeneous-minima theorem:
the shifted dual cosets, not merely `q` or the ordinary minima of `Lambda`.

## 2. A compactly supported sufficient theorem

Suppose `f>=0`, `f` is smooth, is not identically zero, and
`supp(f) subset K`.  Define

```text
E_0(f)=sum_(y in Lambda*, y!=0) |fhat(y)|,
E_1(f)=sum_(y in Gamma*\Lambda*) |fhat(y)|.              (2.1)
```

Taking absolute values only after separating the zero frequency in (1.1)
proves

```text
(q-1) fhat(0) > (q-1)E_0(f)+E_1(f)                      (2.2)
```

implies `W_f>0`.  Positivity and support then give

```text
K intersects (Lambda\Gamma) != empty.                   (2.3)
```

This is a deterministic theorem, not an equidistribution heuristic.  It
also records the thin-direction price exactly: shrinking `f` in one primal
direction broadens `fhat` in the corresponding dual direction and enlarges
`E_1`.

For several Smith levels, `Gamma*/Lambda*` already contains all joint
characters.  One must estimate the theta mass of this **joint** finite set;
adding separate one-level estimates and multiplying their density gains is
not justified.

## 3. Discrete Gaussian version and the exact tail correction

Let `D` be an invertible real operator and take

```text
g_D(x)=exp(-pi ||D^(-1)x||_2^2),
ghat_D(y)=det(D) exp(-pi ||D y||_2^2).                   (3.1)
```

Put

```text
Theta_0(D)=sum_(y in Lambda*) exp(-pi||Dy||^2),
Theta_1(D)=sum_(y in Gamma*\Lambda*) exp(-pi||Dy||^2).
```

Then (1.1) is the exact identity

```text
W_D=det(D)/(q covol(Lambda))
       ((q-1)Theta_0(D)-Theta_1(D)).                     (3.2)
```

The Gaussian is not compactly supported, so `W_D>0` alone is not enough.
However, with

```text
Tail_K(D)=sum_(x in Lambda\K) g_D(x),                    (3.3)
```

the strict inequality

```text
W_D>Tail_K(D)                                            (3.4)
```

forces a point of `K intersect (Lambda\Gamma)`: all nonzero-quotient
Gaussian mass outside `K` is at most `Tail_K(D)`.  Formulae (3.2)--(3.4)
are a directly checkable `theta-series + truncation` interface for a future
proof.

A useful geometric summary is the shifted-dual separation

```text
delta_D(Gamma/Lambda)
 = min{||Dy||_2 : y in Gamma*\Lambda*}.                 (3.5)
```

Theta-tail estimates require not just `delta_D` but also packing control for
`D Gamma*`; nevertheless any theorem based on Gaussian Fourier decay must
first prevent `delta_D` from tending to zero.  Neither the present Smith
index formula nor the Waldschmidt short-span theorem does so.

## 4. Exact thin-axis countermodel

The obstruction can be isolated without asymptotics.  Let

```text
Lambda=Z^d,
Gamma={x in Z^d : x_d=0 mod q},
K_R=product_i [-R_i,R_i].                               (4.1)
```

Then

```text
#(K_R intersect Lambda)=product_i (2 floor(R_i)+1),
#(K_R intersect Gamma)
 =(product_(i<d)(2 floor(R_i)+1))
   (2 floor(R_d/q)+1).                                  (4.2)
```

Consequently

```text
K_R intersects (Lambda\Gamma) iff R_d>=1.               (4.3)
```

Take `R_1,...,R_(d-1)` arbitrarily large and `0<R_d<1`.
The body is full-dimensional and its volume can be arbitrarily large, while
every integral point lies in `Gamma`.  The known short points span a
codimension-one space, and no amount of volume in the wide coordinates
repairs the missing quotient direction.

The nontrivial characters are represented by
`a e_d/q+Z^d`, `1<=a<q`.  Their anisotropic dual distances contain
`R_d min(a,q-a)/q`; for `R_d<1` the lowest Fourier modes do not decay.
This is exactly the Poisson form of (4.3).

The example extends with `C` thin coordinates and any quotient supported
inside them.  Hence it matches the logical information in the active
affine-box estimate

```text
dim S_short >= d_N-O(N^(17/10+o(1))):                   (4.4)
```

the entire selected top-Smith packet, of rank at most
`N^(33/50+o(1))`, is allowed to live in the uncontrolled complement.

## 5. Why standard boundary estimates do not close the gap

For an axis-aligned box relative to `Z^d`, the elementary
Davenport/Lipschitz expansion has boundary terms obtained by deleting one
or more side lengths.  Relative to the volume term its first error contains

```text
sum_i 1/R_i.                                            (5.1)
```

Thus one side below the lattice scale makes the error at least comparable
with the main term.  General lattice versions replace `R_i` by suitable
successive widths or projected covolumes; they do not remove this
dependence.  Blichfeldt and Minkowski applied to `Gamma` only produce points
of `Gamma`, while applying them to `Lambda` does not choose a nonzero
quotient class.

The Waldschmidt body has coefficient bounds of logarithmic radius `Delta`
and simultaneous analytic strips of target size `exp(-U_target)`.  Its
pigeonhole theorem proves many integral points despite those strips, but it
does not prove that a Smith character is transverse to them.  Therefore no
uniform projection-volume or Lipschitz-boundary estimate needed for (2.2)
is presently available.

## 6. Active-scale Fourier obstruction

For the active parameters

```text
Delta=N,       u=27/20,       T=N^(u+o(1))/log N.
```

At a useful geometric return level `c=3^n` with `n asymp log N`, the full
return index and raw last-jet divisor have

```text
log Q_N = Theta(T log c)=Theta(N^u).                    (6.1)
```

The determinant/index alone can distribute this content among the Smith
factors and does not control their covectors.  In particular it supplies no
lower bound better than the worst possible shifted-dual scale `1/Q_N`.
Even along a wide
coefficient direction of radius `H_N=exp(N+o(N))`,

```text
H_N/Q_N
 =exp(N+o(N)-Theta(N^(27/20))) ->0.                     (6.2)
```

Thus an index-compatible character may vary by `o(1)` across the whole
wide axis.  This is a no-go for an argument using only the full index; it is
not an asymptotic claim about the actual top Smith character.  A large sieve
also needs separation of the character frequencies in
the metric dual to `K`; the index-only spacing `1/Q_N` is far below the
Fourier resolution `1/H_N`.  Quoting a large-sieve inequality therefore
replaces the missing transversality by an unverified separation hypothesis.

This does **not** prove that the actual top-Smith covector is badly aligned,
or that its modulus equals `Q_N`.  It proves that the current index, height,
dimension, and short-minima data do not exclude bad alignment.  A positive
proof must exploit the explicit confluent-exponential matrix and must not
replace its largest cyclic factor by the full determinant.

## 7. Putting the quotient into the Waldschmidt pigeonhole

There is a second exact counting attempt which avoids smooth boundary
errors.  Let `C` be the original integer coefficient cube, let
`X=C intersect Lambda`, and partition `X` into the `B_box` analytic cells
used in Waldschmidt's lemma.  Put

```text
M_Gamma(C)=max_(a in Lambda/Gamma)
             #(C intersect (a+Gamma)).                  (7.1)
```

If

```text
#X > B_box M_Gamma(C),                                  (7.2)
```

then the largest analytic cell contains two points in distinct quotient
classes.  Their difference is simultaneously Roy-small and outside
`Gamma`.  Thus (7.2) is a clean quotient-sensitive strengthening of the
original affine-box argument.

It does not pass the active exponent ledger.  Even under ideal uniformity,

```text
M_Gamma(C) approximately #X/q,
```

condition (7.2) requires `q>B_box`.  Waldschmidt's cell count has

```text
log B_box = N^(2u+o(1)),
```

For one useful level `n asymp log N`, even granting the extra source
reduction and crediting the entire periodic-return index as its cyclic
modulus gives only

```text
log q <= log Q_N = N^(u+o(1)).                          (7.3)
```

The strongest optimistic multilevel upper bound is closer but still
subcritical.  Take every real-grid level
`1<=n<=L=N^(s1+o(1))`.  Since the level-`n` full index has logarithm at most
`N^(u+o(1)) n/log N`, even pretending that all these full indices are
independent cyclic quotients gives

```text
log q_joint
 <=sum_(n<=L) log Q_(3^n)
 =N^(u+2s1+o(1)).                                      (7.4)
```

At `u=27/20` and `s1=33/50`,

```text
u+2s1=267/100 < 270/100=2u,                            (7.5)
2u-(u+2s1)=u-2s1=3/100.                                (7.6)
```

The actual largest cyclic factors can only be smaller than the full
indices, the source moduli require separate declaration, and independence
can only fail.  Therefore a largest-cell argument
cannot force quotient mixing, even after granting perfect global
equidistribution and the product of all full return indices at every real
grid level.  A successful proof must use correlation/cancellation inside
analytic cells, not only their number.  The small `3/100` deficit also shows
that this is a sharp active-parameter obstruction, not a coarse comparison.

## 8. Exact next interface

Either of the following would convert this audit into an escape theorem.

```text
SmithFourierTransversality(N):
  construct f_N>=0 supported in K_N and prove
  (q_N-1) fhat_N(0)
   >(q_N-1)E_0(f_N)+E_1(f_N).                           (7.1)
```

or

```text
SmithGaussianEscape(N):
  construct D_N adapted to K_N and prove
  det(D_N)/(q_N covol Lambda_N)
    ((q_N-1)Theta_0(D_N)-Theta_1(D_N))
   >Tail_(K_N)(D_N).                                    (7.2)
```

The structural input needed for either is a lower bound for the anisotropic
distance of every relevant top-Smith shifted dual coset, or a blockwise
cancellation theorem strong enough to replace that pointwise bound.  This
is strictly more precise than asking for generic quotient equidistribution
and strictly weaker than covering every residue class.

## 9. Reproduction

Run:

```powershell
python computations/check_t4_smith_quotient_poisson_counting.py
```

The checker verifies character orthogonality, the quotient count identity
on finite boxes, the thin-axis no-escape model, the active exponent ledger,
and the required report contracts.
