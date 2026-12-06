# The cusp chamber alone does not provide the required two-radius gain

## Status

- **THEOREM (from the Ferrers expansion):** a degree-(D) reciprocal Ferrers
  packet has a sign-regular chamber of width at least (D^{-8}).
- **BARRIER:** taking a fixed outer radius crosses the reciprocal exponential
  gauge and costs more than (D\log D); taking both radii inside the cusp
  chamber gives only a bounded ratio.
- **TARGET:** remove the common reciprocal exponential gauge or use a
  multicenter/Farey complex whose outer norm is controlled independently.

## 1. The chamber estimate

For a Ferrers lower set of total size (D), Note 748 gives an ECT interval

  (0<r<\epsilon_D,qquad \epsilon_D\gg D^{-8}.)

All Hermite determinants in the grouped order are nonzero there. This is a
local sign result, not yet a two-radius norm estimate.

## 2. Fixed outer radius audit

The reciprocal functions are

  (f_{i,j}(r)=\exp(a i r+b j/r).)

On a domain reaching a fixed (r=R>0), the raw packet has logarithmic norm
of order (O(D^2/R)) after summing the (j/r) weights. If the inner radius
is (D^{-8}), this estimate becomes at least (O(D^{10})) before any
determinant cancellation. It is much larger than the desired (D\log D)
Schwarz gain.

## 3. Both radii inside the cusp

If the outer radius is chosen as (c\epsilon_D) and the inner radius as
(c'\epsilon_D), then (R_{\rm out}/R_{\rm in}=c/c') is independent of
(D). With (N_D\asymp D) conditions, the Schwarz term is only (O(D)),
not (O(D\log D)).

Therefore the ECT chamber by itself cannot supply Note 907's required
polynomial radius ratio.

## 4. Two viable repairs

### Common exponential gauge

Factor the common term

  (exp(b j_0/r))

from every row block and prove that the residual family has outer norm
polynomial in (D) on a fixed annulus. The gauge must be integral/unimodular
on the arithmetic side, otherwise its exponential height simply reappears in
the Fitting selector.

### Farey/multicenter complex

Use the rational-time nodes and adjacent Farey resultants of Note 763. A
block-tridiagonal determinant may keep the local cusp chambers while its
outer norm is controlled on the union of neighboring annuli. The integral
complex must retain both Kummer channels separately; ordinary double-ideal
CRT loses the needed resultant factor.

## 5. Exact next calculation

Construct a two-block cusp determinant after the unimodular Newton transform
of Note 749, factor out the common (W(X)^{j_0}) gauge, and compute its
outer/inner norm ratio. The target is a bound of the form

  `log norm_out - log norm_in <= O(D)`,

while the rational-node interpolation factor contributes

  `D log D + O(D)`.

Only such a calculation can turn the formal two-radius route into an actual
Ax--Schanuel exceptional-intersection estimate.

