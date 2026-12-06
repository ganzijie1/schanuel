# The middle Newton slope, not the top or total, is the quadratic adelic surplus

Status: THEOREM for the exact Newton slope polygon and its asymptotic
maximum; CORRECTION to using raw row divisibility as a subspace-theorem
gain; TARGET for the corresponding exterior Katz--Padé comparison.

Put

    e_i=i+v_7(i!),       0<=i<r,
    E_r=sum_(i<r)e_i.                                    (1.1)

Multiplying the `i`-th local linear form by `7^e_i` changes both its values
and the local determinant normalization in the Absolute Parametric
Subspace Theorem. Therefore the raw sum `E_r` in Note 974 is not by itself
a twisted-height gain. The invariant data are the deviations of partial
slope sums from the mean.

## 1. Tail-slope surplus

For `1<=k<=r`, define

    S_(r,k)=sum_(i=r-k)^(r-1)e_i - (k/r)E_r.             (1.2)

This is unchanged if a common constant is added to every slope. It is the
degree of the top `k`-dimensional Newton tail relative to the average
degree, equivalently the height of the Harder--Narasimhan polygon above its
endpoint chord.

Three regimes are now separated correctly:

    S_(r,1)=O(r),
    S_(r,r)=0,
    max_k S_(r,k)=Theta(r^2).                            (1.3)

Thus the highest Fitting quotient alone is only linear, while the total
determinant is degree-neutral. The quadratic invariant lives at a middle
exterior power.

## 2. Exact leading constant

Legendre's formula gives, uniformly in `i`,

    e_i=(7/6)i+O(log r).                                 (2.1)

For `k=lambda r+O(1)`, summation yields

    S_(r,k)=(7/12)lambda(1-lambda)r^2+O(r log r).         (2.2)

The maximum occurs at `lambda=1/2`, and therefore

    max_k S_(r,k)=(7/48)r^2+O(r log r).                  (2.3)

This `7/48` is the intrinsic normalized Katz surplus. It should not be
confused with the same-looking constants after converting between quotient
rank `r` and total Padé rank `N=2r`.

## 3. Correct exterior target

Let `k=floor(r/2)`. Notes 957 and 975 put the finite quotient map `K_r` and
the complex remainder map `P_r` on one rank-`r` space. The next comparison
must retain

    wedge^k K_r  and  wedge^k P_r                       (3.1)

on the top Newton tail. Its finite normalized degree is (2.3). To keep its
complex realization nonzero on every required tail/Schubert position, one
needs the relevant `k` by `k` minors of `P_r` to be nonzero with controlled
sign and height.

This is precisely where the Ferrers-shape Hermite determinant problem
re-enters. The full determinant proved in Note 958 gives only `k=r`; it does
not imply the middle minors in (3.1). The required strengthening is:

> For every Ferrers/Schubert shape arising from the top Newton `k`-tail,
> the corresponding rational-curve Hermite minor of `P_r` is nonzero, with
> its sign after the prescribed column ordering and with a uniform height
> bound.

Once this is proved, the normalized middle exterior supplies a genuinely
quadratic place-dependent flag weight for the parametric subspace theorem;
neither scalar principalization nor vertical-to-horizontal conversion is
used.

The checker `tools/check_middle_newton_slope_surplus.py` verifies the exact
polygon, the maximizing range, and the `7/48` asymptotic.
