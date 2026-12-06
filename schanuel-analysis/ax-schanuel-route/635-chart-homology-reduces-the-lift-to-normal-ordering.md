# Chart homology reduces the lift to a normal-ordering problem

## 1. Exact local quotient

On the lower cone chart, the odd Veronese differential is

```text
delta=z J(s),
J(s)=[[-s,-1],[s^2,s]],
ker J=im J=K[s](1,-s)^T.
```

For the finite frequency packet

```text
E=direct_sum_v exp(lambda_v z) K[z],
```

multiplication by `z` is injective. Therefore the exact local homology is

```text
H(delta)=K[s](1,-s)^T tensor (E/zE).              (1.1)
```

This is an actual quotient, not merely an associated-graded estimate.

## 2. Criterion for a frequency operator to descend

Let `C` be a frequency operator on `E`. It induces an operator on the quotient
`E/zE` exactly when

```text
C(zE) subseteq zE.                                (2.1)
```

If (2.1) fails, write the defect as

```text
[C,z]f = C(zf)-zC(f).
```

The class of `[C,z]f` modulo `zE` is the obstruction to strict descent. A
corrected representative must replace `C` by a normal-ordered operator `C^#`
whose commutator defect is explicitly cancelled by lower Appell-degree terms.

For a polynomial differential operator `Q=P(D_z)`, the exact identity is

```text
Q^h z = z Q^h + h P'(D_z) Q^(h-1),                (2.2)
```

so the correction is finite on every Jordan layer. This is the mechanism behind
the chart calculation in Notes 72--73.

## 3. Interpretation of the rank-three obstruction

The rank-three defects in Note 634 are therefore not arbitrary errors. They are
the finite-source images of the class of a Casimir commutator in the quotient
`E/zE`. The correct test is not whether `A0 Lambda_* ker(A0)=0`, but whether its
class vanishes after adjoining the normal-ordering correction and passing to the
Koszul/Veronese boundary quotient.

Concretely, for each Casimir `C_*` one must construct a finite operator

```text
C_*^# = C_* + lower Appell-degree terms
```

such that

```text
C_*^#(zE) subseteq zE,
```

and whose induced action on the constant frequency section `E/zE` has eigenvalues
`lambda_k` or `mu_l` on the Hahn degree labels. The lower terms are the desired
chain-homotopy correction; they cannot be chosen from the raw matrix inverse.

## 4. Precise finite target

For a frequency packet of Jordan height `h`, define `Q_h` as the quotient map
`V_h -> V_h/zV_(h-1)`. The lift target is:

```text
Q_h C_*^# = R_* Q_h,
```

with `R_*` preserving the radial filtration and acting diagonally by the Casimir
nodes on the associated Hahn basis. Formula (2.2) supplies the induction step in
`h` once the corresponding bispectral expression for `C_*` is known.

## 5. Status

`PROVED`: the boundary quotient and its normal-ordering mechanism are explicit.

`OPEN`: identify the Hahn Casimir as a finite bispectral operator on `E`, compute
its commutator with multiplication by `z`, and show the resulting correction has
the associated-graded Casimir action required by Note 630.
