# Primitive cusp components are an Ax-neutral full-spectral reservoir candidate

## Status

`THEOREM` for the component count, integral permutation descent, determinant
line, target period closure, and distinct-residue spectral expansion.
`REDUCTION` to all-order evaluation rank, bad-level Fitting control, and
nonseparable coupling to the cofactor residual.  This is the first
`Q^2`-channel theta/Eisenstein construction not excluded by the Ax degree
ledger.

## 1. Two parity sheets give `J_2(Q)` channels

After Note 478, put

\[
 (c,d)=(M,2L+M)\quad\text{on sheet one},
 \qquad
 (c,d)=(M,J+M)\quad\text{on sheet two}.                 \tag{1.1}
\]

The first sheet has `(c,d)=(odd,odd)` and the second `(odd,even)`.  Both
preserve primitivity.  For odd `Q`, the Chinese remainder theorem separates
the parity characteristic from the primitive residue vector modulo `Q`.

Let

\[
 S_Q=\{v\in(\mathbb Z/Q\mathbb Z)^2:\gcd(v,Q)=1\}.
\]

Its cardinality is

\[
 J_2(Q)=Q^2\prod_{p\mid Q}(1-p^{-2}).                   \tag{1.2}
\]

For `Q>2`, negation acts freely.  Even weight identifies `v` with `-v`, so
each parity sheet has `J_2(Q)/2` labels.  The sheets are disjoint and together
give exactly `J_2(Q)` channels.  For prime `Q`, this is `Q^2-1`; hence
`Q asymp sqrt(n)` supplies a rank-`n` reservoir.

These labels are primitive Eisenstein cusp components for level `2Q`, not the
orbit of one theta section.  The `Q`-dimensional Schrodinger bound for a
single theta orbit therefore does not apply.

## 2. Integral descent without a full-level norm

Let `Lambda_Q` be the free integral module on the primitive residue labels,
including both parity sheets and the even sign quotient by orbit sums
`e_v+e_{-v}`.  The modular group acts through permutation matrices.  Thus

\[
 \rho_Q:\Gamma(2)\longrightarrow\operatorname{GL}(\Lambda_Q)
\]

is integral and unimodular, while

\[
 \det\rho_Q:\Gamma(2)\longrightarrow\{\pm1\}           \tag{2.1}
\]

is a flat finite-order sign character.

Consequently the complete component wedge descends on the base.  For
component weights `k_j`, its determinant line is

\[
 \det(\Lambda_Q)\otimes\omega^{\sum_jk_j}.              \tag{2.2}
\]

There is no forced factor `[SL_2(Z):Gamma(Q)] asymp Q^3`: that factor appears
only if one chooses an individual level branch and takes its scalar norm.
There is also no Fourier discriminant in the primitive residue basis.

For `k_j=K+6j`,

\[
 \sum_{j=0}^{n-1}k_j=nK+3n(n-1),                       \tag{2.3}
\]

the same quadratic Hodge scale as the original moment determinant.  The flat
rank growth adds no `Q`-dependent modular weight.

## 3. Full spectral exclusion

For a fixed parity sheet and residue class `v`, let

\[
 E_{k,v}(\tau)=
 \sum_{\substack{(c,d)\in\mathbb Z^2_{\rm prim}\\
                  (c,d)\equiv v\pmod Q\\
                  \text{fixed parity}}}
 (c\tau+d)^{-k}.                                       \tag{3.1}
\]

For distinct component columns `v_j` and weights `k_i=K+6i`, expansion gives

\[
 \det(E_{k_i,v_j}(\tau))
 =\sum_{\lambda_j\equiv v_j}
 \left(\prod_jc_{\lambda_j}\alpha_{\lambda_j}^K\right)
 \det((\alpha_{\lambda_j}^6)^i).                       \tag{3.2}
\]

Different residue columns cannot choose the same primitive spectral point.
Every term has an ordinary, not confluent, Vandermonde.  Hence the absolute
checkerboard upper bound retains the complete coefficient

\[
 3+{\kappa\over2},                                     \tag{3.3}
\]

provided both towers use the same primitive component determinant line.  This
is exactly what failed for the polynomial Rankin--Cohen channels in Note 477.

## 4. The target introduces no new analytic periods

The target satisfies

\[
 \lambda(\tau_b)=-\frac12,
 \qquad
 j(\tau_b)=\frac{21952}{9}.                             \tag{4.1}
\]

It is the Legendre elliptic curve `E_b:y^2=x(x-1)(x+1/2)` over `Q`.  It is
non-CM, but CM is unnecessary.  Algebraic modular forms with full `2Q`-torsion
structure, divided by the appropriate power of one algebraic de Rham period,
have algebraic values in the torsion field.

The common period in the existing normalization is

\[
 X_b=\theta_3(\tau_b)^4.
\]

Therefore

\[
 E_{k,v}(\tau_b)/X_b^{k/2}\in\overline{\mathbb Q}.      \tag{4.2}
\]

All component columns share the period already removed in Note 403.  They add
algebraic torsion coordinates, not uncontrolled analytic periods.

## 5. Ax ledger

Pulling the permutation local system back along the universal Legendre/cofactor
map requires no choice of a full-level lift.  If the component packet replaces
the rank-`n` rectangular moment reservoir, each component keeps its original
weight.  With `n asymp D`, the ordered-word degree remains `D`; there is no
`+sqrt(D)` common-weight shift and hence no `D^(7/2)` skew.

This requires the vector-valued formulation.  Scalarizing one level branch by
a full-cover norm restores the large cover degree.  Tensor-replicating the
whole component system on every Hilbert direction would also change the Ax
capacity.  As one rank-`n` coefficient reservoir, it is degree-neutral in the
precise sense of Note 459.

## 6. The three remaining gates

### TARGET 6.1 (all-order component evaluation rank)

Prove that a Galois-stable choice of component columns and the consecutive
weight window `K,K+6,...` has a nonzero maximal Pluecker coordinate at the
target, uniformly in `n`.  Eisenstein-space dimension at one weight does not
prove this varying-weight point-evaluation determinant is nonzero.  A spectral
or total-positivity proof is needed; a level-`Q` Sturm bound would reintroduce
`Q^3` depth.

### TARGET 6.2 (bad-level integral Fitting bound)

Construct one primitive residue integral lattice over `Z` or `Z[1/(2Q)]` and
compute the Smith loss at primes dividing `2Q`, including generalized
Bernoulli constant terms.  Away from `2Q`, residue selection is degree-zero
and preserves scalar Kummer differences.  The target is total bad-level loss
`o(n^2 log n)`, so the full double-Kummer coefficient four survives.

### TARGET 6.3 (nonseparable cofactor coupling)

Place the component determinant and selected logarithmic residual on the same
saturated Fitting line.  A flat external coefficient tensor is still
product-formula neutral and cannot itself detect the assumed common zero.  The
map must use the cofactor Gauss pullback while retaining the primitive
component lattice, without reverting to complete triangular jets or a chosen
analytic logarithm sheet.

If Targets 6.1--6.3 hold, this packet supplies the missing combination:
linear reservoir width, complete checkerboard contraction, complete Kummer
volume, and no leading Ax degree penalty.

