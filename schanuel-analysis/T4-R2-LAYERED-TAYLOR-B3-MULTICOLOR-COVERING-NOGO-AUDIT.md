# T4-R2 layered Taylor/B3 multicolor covering audit

## Verdict

The B3 rows and the Taylor-box coordinates do come from the same Taylor
expansion.  This permits a natural layered proposal:

1. remove the six low B3 coefficients from the homogeneous Taylor bins;
2. bin only the high Taylor tail;
3. seek seven points in one high-tail cell whose low residuals are
   `0, epsilon e_1,...,epsilon e_6` up to a small tolerance.

The proposal does not follow from the present counting argument.

Removing six coordinates saves only `O(N^u)` logarithmic box entropy, while
the high Taylor tail costs `N^(3u+o(1))`.  Hence the collision-codimension
exponent remains `3u-d=36/15`.

More importantly, the desired conclusion is multicolor and inhomogeneous.
Large total occupancy, large occupancy in each color, full rank of the
combined low/high Taylor map, and arbitrarily large homogeneous collision
fibres do not force the seven colors to meet one common high-tail cell.  An
exact triangular rational model below has all these properties while the
high-tail cell sets of the seven colors are pairwise disjoint.

Thus layered binning identifies the correct missing theorem, but does not
prove it.  The missing input is a covering-radius or color-overlap estimate
for the image of the actual kernel lattice under the high Taylor map.

```text
REMOVE_SIX_LOW_TAYLOR_COORDINATES_CHANGES_MAIN_EXPONENT: FALSE
HIGH_TAIL_BOX_CODIMENSION_EXPONENT: 36_OVER_15
SAVED_LOW_COORDINATE_CODIMENSION_EXPONENT: 2_OVER_15
HOMOGENEOUS_LARGEST_FIBRE_FORCES_B3_RANK6: FALSE
SEVEN_COLOR_COMMON_HIGH_CELL_FROM_CARDINALITY: FALSE
FULL_LOW_HIGH_TAYLOR_RANK_FORCES_COLOR_OVERLAP: FALSE
EXACT_MULTICOLOR_TRIANGULAR_COUNTERMODEL: CONSTRUCTED
PRESCRIBED_RESIDUE_PROBLEM_IS_INHOMOGENEOUS_COVERING: TRUE
ACTUAL_TAYLOR_KERNEL_COVERING_RADIUS_BOUND: OPEN
LARGE_FIBRE_EXISTENTIAL_B3_TRANSVERSALITY: OPEN
FIXED_B3_SAME_OWNER: OPEN
MULTIVARIATE_ROY_HALO_PROVIDER: OPEN
SCHANUEL_PROVED: FALSE
```

## 1. Layered Taylor entropy

Let `T=N^(u+o(1))` be the Taylor cutoff in two complex variables.  The number
of retained complex Taylor coefficients is

\[
 m_T={T(T+1)\over2}=N^{2u+o(1)}.                     \tag{1.1}
\]

Each complex coefficient contributes two real interval coordinates, and its
logarithmic interval count is `N^(u+o(1))` in the active regime.  Therefore

\[
 \log M_{\rm all}=N^{3u+o(1)}.                       \tag{1.2}
\]

Deleting the six complex B3 coefficients removes only twelve real interval
coordinates, so

\[
 \log M_{\rm all}-\log M_{\rm high}=O(N^{u+o(1)}),
 \qquad
 \log M_{\rm high}=N^{3u+o(1)}.                     \tag{1.3}
\]

After division by the coefficient entropy per direction
`log(X+1)=N^(d+o(1))`, the main exceptional codimension and the saving are

\[
 C_{\rm high}=N^{3u-d+o(1)},
 \qquad
 C_{\rm saved}=N^{u-d+o(1)}.                         \tag{1.4}
\]

For the optimized tuple,

\[
 3u-d={36\over15},\qquad u-d={2\over15}.             \tag{1.5}
\]

The source entropy still wins:

\[
 2a+2b+d-3u={8\over15}>0,                            \tag{1.6}
\]

so a large high-tail fibre exists.  But its affine codimension is still of
order `N^(36/15)`, and dimension alone gives no information about its image
under the omitted six low rows.

## 2. What homogeneous binning actually gives

Write the truncated Taylor map as

\[
 \Phi=(B,H),
\]

where `B` is the six-coordinate low B3 block and `H` is the retained high
tail.  Binning only `H` yields points `x,y` with

\[
 H(x-y)\ \hbox{small}.                               \tag{2.1}
\]

It does not control `B(x-y)`.  Binning both `B` and `H` yields

\[
 B(x-y)\ \hbox{small},\qquad H(x-y)\ \hbox{small},  \tag{2.2}
\]

but does not force six such low differences to be independent.  All
differences in a large occupied cell may have the same low residual, including
zero.

To obtain a B3 transverse packet, one needs seven points `x_0,...,x_6` in one
high cell with

\[
 B(x_i-x_0)\approx\epsilon e_i,
 \qquad 1\le i\le6.                                  \tag{2.3}
\]

This is not a homogeneous collision.  It asks the high images of seven
different low-residue classes to overlap.

## 3. Exact multicolor countermodel

Let the binary source variables be

\[
 \ell,h\in\{0,1\}^6,
 \qquad z\in\{0,1\}^r,
\]

where `r` can be arbitrarily large.  Define rational linear maps

\[
 B(\ell,h,z)=\epsilon\ell,
 \qquad
 H(\ell,h,z)=\eta(2\ell+h),                          \tag{3.1}
\]

with any positive rationals `epsilon,eta`, both as small as desired, and use
high-cell width smaller than `eta`.  Append `z` as unbinned fine Taylor data
if a fully injective map is wanted.

The combined map

\[
 (\ell,h,z)\longmapsto(B,H,z)                         \tag{3.2}

is an invertible triangular rational map.  Thus the low and high row blocks
are linearly independent; the failure is not caused by a rank defect of the
Taylor transform.

Consider the seven colors

\[
 \ell=0,e_1,\ldots,e_6.                              \tag{3.3}
\]

For fixed `ell`, varying `h` gives a set of `2^6` high cells.  Formula (3.1)
encodes each bit pair by

\[
 H_i/\eta=2\ell_i+h_i\in\{0,1,2,3\}.
\]

Hence `H` uniquely determines both `ell` and `h`.  The high-cell occupancy
sets of distinct colors are pairwise disjoint.  Varying `z` gives every
occupied cell multiplicity `2^r`, which can be arbitrarily large, but creates
only homogeneous differences with

\[
 B(x-y)=0.                                            \tag{3.4}
\]

The desired residuals `epsilon e_i` are all small and independent.  All high
coordinates can simultaneously be made arbitrarily small by decreasing
`eta`.  Nevertheless the full low/high map is nonsingular, every color has
many points and many occupied cells, and no high cell contains two colors,
let alone all seven.

This is a strict logical countermodel to every inference based only on total
cardinality, per-color cardinality, affine dimension, or full Taylor-map
rank.

## 4. Affine-coset formulation

Choose integral seed vectors `s_i` whose B3 matrix is nonsingular, for example
the six low polynomial columns used in the fixed-B3 audit.  Let

\[
 \Lambda_0=\ker(B|_\Lambda)
\]

when this is an integral kernel, or use the explicit triple-node ideal as an
integral sublattice killed by B3.  Seeking a small vector with prescribed
residue `B(s_i)` asks for

\[
 s_i+v_i,\qquad v_i\in\Lambda_0,
\]

such that `H(s_i+v_i)` lies in the selected small high-tail cell.  Equivalently,

\[
 -H(s_i)\ \hbox{must lie near }H(\Lambda_0).          \tag{4.1}
\]

Homogeneous pigeonhole controls short nonzero vectors of `H(\Lambda_0)`.
It does not control the covering radius of this image lattice and hence does
not solve (4.1).  Positive quotient entropy likewise proves collisions
between some quotient classes, not coverage of six specified classes.

The triangular model (3.1) is exactly this gap: the kernel adjustments `h,z`
have high images confined to one color-dependent translate, and those
translates do not overlap.

## 5. A precise sufficient multicolor hypothesis

For each desired low-residue color `i=0,...,6`, let `S_i` be the set of high
cells hit by that color.  A common cell exists if

\[
 \bigcap_{i=0}^6S_i\ne\varnothing.                   \tag{5.1}
\]

For example, if the high partition has `M_high` cells and every color misses
fewer than `M_high/7` cells, the union bound forces (5.1).  More generally one
may prove (5.1) from a cross-color energy or a covering-radius estimate.

The current Taylor-box count gives only the total number of source points per
color and the existence of internally occupied cells.  It gives no lower
bound near `6M_high/7` for `|S_i|`, no cross-color energy, and no covering
radius.  Therefore the sufficient hypothesis cannot presently be verified.

## 6. Halo and owner consequences

If a common high cell satisfying (2.3) were found, differences from `x_0`
would be small in both the low block and high tail.  The existing Taylor-tail
estimate would then preserve the uniform halo, so the layered design is
analytically compatible.

The six low residuals would also give a nonzero B3 determinant by construction.
However, prescribing merely approximate complex residuals does not supply an
integer or adelic lower owner for that determinant.  A useful covering theorem
must either prescribe residue classes with a controlled integral minor or
simultaneously prove the same-owner comparison.  Thus multicolor covering is
necessary for this route but may still not be sufficient for the terminal
arithmetic contradiction.

## 7. Remaining theorem

The next nonredundant target is an inhomogeneous statement for the actual
Taylor kernel lattice:

```text
six prescribed integral B3 residue classes
  have high-tail image translates meeting one common Taylor cell,
  with subcritical coefficient height and a controlled common owner.
```

Neither ordinary pigeonhole, quotient entropy, nor full Taylor rank proves
this.  Without such a theorem, removing the low coordinates from the bins is
only a reorganization of the existing homogeneous argument.

## Reproduction

Run

```powershell
python computations/check_t4_r2_layered_taylor_b3_multicolor_covering_nogo.py
```

The checker verifies the exact entropy exponents, the invertible triangular
low/high map, pairwise disjoint seven-color occupancy sets, arbitrary
homogeneous multiplicity, and the proved/false/open contract.
