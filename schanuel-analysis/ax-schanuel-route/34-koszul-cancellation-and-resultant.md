# Koszul Euler cancellation forces a resultant invariant

## 1. Excess homology need not give determinant valuation

The saturated Fermat complex in `33` is generically exact and has large
special homology. The ordinary determinant of cohomology records alternating
lengths, however, and these can cancel completely.

### EXAMPLE 1.1 (complete excess cancellation)

Let

```text
R=k[[t]],  f_1=f_2=t^T.
```

The two-term excess Koszul complex has

```text
H_0=R/(t^T),
H_1=R/(t^T),
H_2=0.
```

Therefore

```text
length(H_0)-length(H_1)+length(H_2)=0.
```

The same phenomenon occurs in dimension `r` by taking
`t_1^T,...,t_r^T` and duplicating one generator: both surviving homology
groups have length `T^r`.

### BARRIER KOSZUL-EULER

The existence of `m-r` excess equation directions does not by itself give a
positive vertical divisor on the ordinary determinant line of the Koszul
complex. Any proof that sums special homology dimensions without alternating
signs is invalid.

## 2. The Chow resultant does not alternate away common zeros

Let `X` be a projective `r`-fold and choose `r+1` sections of suitable ample
line bundles. Their Chow/Macaulay resultant is a multihomogeneous polynomial
in their coefficients with the defining property

```text
Resultant=0
  iff the sections have a common zero on X
```

under the standard nondegeneracy hypotheses.

For the torsion-saturated Fermat sections:

- the generic characteristic-zero fiber has no common zero by Theorem 3.1
  of `33`, so the resultant is nonzero;
- the good special fiber has many common high-order closed points, so its
  reduction vanishes and the integral resultant has positive p-adic
  valuation.

The resultant can itself be represented as the determinant of a sufficiently
twisted Cayley--Koszul complex. The twists and global cohomology prevent the
local alternating cancellation in Example 1.1; they must be included in the
degree and metric ledger.

## 3. Selecting r+1 equations

If at least `r+1` oriented multiplicative coordinates contract on the complex
neighborhood, select their Fermat--radial sections. More generally take
`r+1` algebraic linear combinations of the available `m` sections.

The selection must satisfy simultaneously:

1. no common zero on the torsion-saturated characteristic-zero open set;
2. common order-`p^s` zeros at the retained finite-field points;
3. a complex sup-norm bound inherited from contracting coordinates;
4. bounded coefficient height for the linear combinations.

For minimal defect `m-r=1`, all `m=r+1` sections are used. For larger defect,
one may seek `m-r` independent resultant blocks, but independence of their
determinant divisors has to be proved and cannot be inferred by counting.

## 4. Local order still needs a resultant formula

Vanishing modulo `p` proves only one unit of resultant valuation. To exploit
the order-`p^s` jets, one needs a local intersection/resultant lower bound
relating

```text
v_p(Resultant)
```

to the Hilbert--Samuel multiplicities of the common-zero ideals at the
closed points. This is a genuine arithmetic intersection calculation.

The scale must be derived from the local Rees algebra or an explicit
resultant deformation. Membership in `m^(p^s)` alone does not determine it:
initial-form dependencies and base loci can change the valuation, and the
ordinary Koszul determinant can even cancel completely. No power of `p^s`
is assumed here without that calculation.

## 5. TARGET FERMAT-CHOW-RESULTANT

Construct a compactified resultant for `r+1` torsion-saturated
Fermat--radial sections and prove:

1. **Generic nonzero:** Laurent saturation gives a nonzero characteristic-zero
   resultant.
2. **Local valuation:** the closed-point order-`p^s` jets give an explicit
   lower bound for its p-adic valuation via local intersection multiplicity.
3. **Global height:** multihomogeneous resultant degree, boundary twists,
   saturation by `H`, and coefficient heights are all explicit.
4. **Complex norm:** the fixed-neighborhood radial contraction yields an
   upper bound for the resultant norm with the same normalization.
5. **Strictness:** finite plus complex gains exceed the complete global
   height and capacity costs.

This is the first global scalar invariant in the route for which both
nonvanishing and genuine finite-field rank collapse are established without
a forbidden matrix comparison. Clauses 2--5 are the remaining quantitative
work.
