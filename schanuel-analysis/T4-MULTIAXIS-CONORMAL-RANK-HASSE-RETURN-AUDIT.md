# T4 multiaxis conormal-rank and Hasse return

Date: 2026-11-27

## 1. Verdict

Let

```text
S=Q[Y_1,...,Y_ell,A_1^+-1,...,A_ell^+-1],
p=ker(ev_(y,exp y)),       d=dim(S/p)<ell,
delta_j=partial_(Y_j)+A_j partial_(A_j).
```

At the generic smooth point of `V(p)`, the `ell` Roy axis vectors are
linearly independent in the `2ell`-dimensional ambient tangent space.  Their
map to the normal space has rank at least

```text
r >= ell-d.                                           (1.1)
```

Equivalently, the combined conormal Jacobian

```text
K:p/p^2 -> (S/p)^ell,
[f] |-> (delta_1 f,...,delta_ell f) mod p             (1.2)
```

has generic rank at least `ell-d`.  After one fixed generic-LCI
localization, choose an invertible `r` by `r` minor.  The degree-`h`
symmetric conormal block then has a returned quotient of rank

```text
binom(h+r-1,r-1) >= binom(h+ell-d-1,ell-d-1).         (1.3)
```

The return is represented by commuting multivariate divided iterates of the
Roy axes.  Thus a Schanuel defect of size `ell-d` supplies at least that many
independent first-order transverse directions and all of their symmetric
Hasse monomials.  This strengthens the one-principal-line result.

It is a generic rational/localized statement.  It does not prove that the
chosen Jacobian minor is an integral unit on the production lattice, that
the localization powers descend with subcritical height, or that the same
returned quotient contains the required Roy-small labelled columns and
boundary minor.

```text
ROY_AXIS_NORMAL_RANK_LOWER_BOUND:                    ELL_MINUS_D
INDEPENDENT_TRANSVERSE_AXES:                         AT_LEAST_ELL_MINUS_D
SYMMETRIC_HASSE_RETURNED_RANK:                       BINOMIAL_H_PLUS_R_MINUS_1
MULTIAXIS_GENERIC_LCI_RETURN:                        PROVED
INTEGRAL_JACOBIAN_MINOR_OWNER:                       OPEN
SAME_OWNER_ROY_SMALL_MULTIAXIS_RETURN:               OPEN
SCHANUEL_PROVED:                                     FALSE
```

## 2. Tangent-space proof

Pass to the fraction field `F=Frac(S/p)` and the generic smooth point.  Let
`V` be the ambient tangent space, `T` the tangent space of `V(p)`, and `W`
the span of the axis fields.  Then

```text
dim_F V=2ell,       dim_F T=d,       dim_F W=ell.     (2.1)
```

The `Y_j` component of `delta_j` is the `j`-th coordinate vector, so the
axis fields are independent and `dim W=ell`.  The normal projection
`W -> V/T` has kernel `W intersect T`; hence

```text
rank(W -> V/T)
 =ell-dim(W intersect T)
 >=ell-d.                                             (2.2)
```

Dualizing identifies this rank with the rank of (1.2).  Notice that this is
stronger than differential simplicity, which only proves nonzero rank.  It
uses the actual dimension defect `d<ell`.

## 3. Multivariate Hasse return

The axis derivations commute.  For a multi-index `alpha`, write

```text
delta^[alpha]=product_j delta_j^(alpha_j)/alpha_j!.
```

On the associated graded of `p`, the total-order-`h` packet is the symmetric
power of (1.2).  More explicitly, for `f_1,...,f_h in p`, the polarization
of the multivariate Leibniz rule says that the surviving terms modulo `p`
are exactly those assigning one derivation to each factor.  This is the
degree-`h` symmetric tensor of the vectors `K([f_i])`.

At the generic-LCI localization,

```text
gr_p(S) isomorphic to Sym_(S/p)(p/p^2).               (3.1)
```

Localize once more at a nonzero `r` by `r` Jacobian minor of `K`.  Row and
column basis changes put that minor in identity form.  The conormal
monomials

```text
f_1^beta_1 ... f_r^beta_r,       |beta|=h,            (3.2)
```

then map triangularly with unit diagonal to the returned multivariate Hasse
coordinates.  Their number is (1.3), proving the claimed quotient rank.

This construction returns a quotient, not the entire conormal grade.  The
kernel includes all symmetric tensors involving conormal directions killed
by `K`.

## 4. Integral and analytic boundary

On the localized complete-intersection graded algebra, the symmetric-power
description is intrinsic and avoids treating `h!` as a new denominator:
the factorials in ordinary iterated derivatives are exactly the
polarization multiplicities.  However, the basis changes and the inverse of
the selected Jacobian minor introduce powers of a fixed localization
element as `h` grows.  Their descent to the original integer lattice is not
automatic.

The next required theorem is `IntegralMultiaxisConormalOwnerBridge`:

1. realize the returned symmetric quotient in the actual finite Roy/Hasse
   window and its saturated integer lattice;
2. charge the Jacobian-minor and localization powers once with exponent
   below the analytic budget;
3. retain enough of the same Roy-small columns in this quotient;
4. preserve the finite-good labelled exterior section used at infinity.

Until these four properties hold on one object, (1.3) is a rank provider,
not a Schanuel determinant.

## 5. Reproduction

Run:

```powershell
python computations/check_t4_multiaxis_conormal_rank_hasse_return.py
```

The checker verifies the sharp Grassmann dimension inequality, the symmetric
rank formula, commuting multivariate Hasse coefficients in exact symbolic
examples, and the report contract.
