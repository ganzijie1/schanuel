# 752. Triangle cumulants point to a `D^(-4)` chamber

The first correction in Note 751 is not an isolated coincidence. For the
complete triangle, the second determinant coefficient cancels at leading
quadratic order after taking a logarithm, and high-precision determinants
at the `1/T_d` scale converge rapidly to an exponential profile.

## 1. The second coefficient

Let `Q_d(r)` be the complete degree-`d` normalized cusp polynomial after
dividing by its leading coefficient and power, so `Q_d(0)=1`. Put

```text
M_d=binom(d+2,2),
S_d=binom(d+2,3),
T_d=binom(M_d,2)-S_d,
kappa=(log 2)(log 3),  b=log 3.                                 (1.1)
```

The first two relative coefficients are

```text
Q_d(r)
 =1+(T_d/b)r
   +T_d(T_d-2+kappa)/(2b^2) r^2+O(r^3).                        (1.2)
```

The first identity is Note 751. The second follows from the order-two trace
expansion of the same confluent Vandermonde perturbation; the two trace
terms are respectively the disconnected pair contribution `T_d^2` and the
connected correction `T_d(kappa-2)`.

Equivalently,

```text
log Q_d(r)
 =(T_d/b)r+T_d(kappa-2)/(2b^2)r^2+O(r^3).                      (1.3)
```

Thus the nominal `T_d^2` term cancels from the logarithm. This is the first
connected-cluster cancellation needed for a uniform zero-free chamber.

## 2. Scaling diagnostic

At

```text
r=s/T_d,                                                       (2.1)
```

(1.3) predicts

```text
Q_d(s/T_d)=exp(s/b+O(s^2/T_d)).                                (2.2)
```

Direct high-precision determinants give the following values for `s=1`:

```text
d=2  2.37140819193
d=3  2.44757361606
d=4  2.46956134686
d=5  2.47750064725
d=6  2.48090498761
d=7  2.48255877347

exp(1/log 3) = 2.484...                                       (2.3)
```

The same convergence occurs at `s=0.05` and `s=0.2`. These values use the
actual `log 2,log 3` reciprocal kernel, not a surrogate polynomial. They are
evidence for (2.2), not a proof of uniform convergence.

## 3. Connected-cluster target

Write formally

```text
log Q_d(r)=sum_(nu>=1) K_(d,nu) r^nu.                           (3.1)
```

The exact first two cumulants satisfy

```text
K_(d,1)=T_d/b,
K_(d,2)=T_d(kappa-2)/(2b^2).                                  (3.2)
```

A sufficient all-order estimate is

```text
|K_(d,nu)| <= T_d C^nu d^(p(nu-1))                             (3.3)
```

for absolute `C,p` and all `nu` up to the degree of `Q_d`. If `p<=4`, then
on a sufficiently small interval `0<r<c d^(-4)` the logarithmic series is
uniformly controlled and `Q_d(r)` cannot vanish. A stronger extensive bound
`|K_(d,nu)|<=T_d C^nu` would give the limiting exponential (2.2) directly.

The appropriate proof object is therefore not a coefficientwise absolute
majorant for `Q_d`, which discards the cancellations, but a connected
cluster expansion for `log Q_d`. The block interactions in (1.4) of Note
751 are pair potentials on the ordered spectral levels `j`; (1.3) shows
that disconnected pairings exponentiate and cancel exactly as this picture
predicts.

## Machine checks

- `tools/check_triangle_second_cusp_coefficient.py` verifies (1.2) exactly
  in the complete triangles through degree three.
- `tools/check_triangle_cusp_scaling.py` recomputes the high-precision
  scaling diagnostic through degree six and checks convergence toward
  `exp(s/log 3)` at three positive values of `s`.

These checks do not establish the all-degree cumulant bound (3.3).

## Status

- `THEOREM/FORMAL IDENTITY`: the order-two confluent trace expansion is
  (1.2), and its logarithm has the cancellation (1.3).
- `EVIDENCE`: the scaled complete-triangle determinants converge rapidly to
  `exp(s/log 3)` through degree seven.
- `TARGET`: construct the all-order connected-cluster expansion and prove
  (3.3); this would turn the qualitative cusp theorem into a polynomial,
  plausibly `D^(-4)`, ECT chamber.

