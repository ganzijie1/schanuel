# T2 all-B seven-layer incidence: Pluecker reduction

Date: 2026-11-26

## 1. Verdict

The all-`B` seven-layer projection problem reduces to four `2x2` Pluecker
coordinates of one two-dimensional annihilator.  No `45x210` defect matrix
is needed.

Let

```text
W_B=T_B(ker K_B) subset Q^10,       dim W_B=8,
H_B=W_B^perp,                       dim H_B=2,          (1.1)
```

where the dimensions follow from
`T2-DEFECT-ALL-B-RANK28-ATTACHMENT.md`.  For any based `2x10` matrix whose
row space is `H_B`, put

```text
p_ij(B)=det H_B[:,(i,j)].                              (1.2)
```

The fixed small provider

```text
Psi_B=p_01(B) p_23(B) p_24(B) p_47(B) != 0            (1.3)
```

implies that the seven projection ranks are exactly

```text
(4,9,9,13,5,4,1).                                    (1.4)
```

The subsequent characteristic-zero theorem
`T2-DEFECT-SEVEN-LAYER-PSI-THEOREM.md` proves (1.3) for both parities and
every `j>=3` by an explicit two-row reverse solve, factorization and shifted
coefficient positivity.  Exact checks for `5<=B<=20` were discovery evidence
only and are not used in that proof.

## 2. Representation reduction

For a two-plane `H subset V^*`, restriction of two-forms to `ker H` has
kernel

```text
H wedge V^* subset wedge^2 V^*.                       (2.1)
```

The all-`B` defect image is `wedge^2 W_B`.  Hence the projection to a layer
`S subset wedge^2 V` has full row rank exactly when

```text
S^* intersect (H_B wedge V^*)=0.                      (2.2)
```

This replaces the original `45x210` map by a two-plane in ten coordinates.
It is invariant under changing the basis of `H_B`.

Assume first `p_01!=0` and row-reduce

```text
H=[I_2 | X],             W=ker H=[-X;I_8].            (2.3)
```

Forming only `wedge^2 W`, choose fixed column minors for the seven layer row
sets.  Their determinants are

```text
layer 0:  1,
layer 1:  (p_23/p_01)^4,
layer 2:  p_23/p_01,
layer 3:  (p_23/p_01)^2,
layer 4:  (p_24 p_47)/(p_01^2),
layer 5:  1,
layer 6:  1.                                           (2.4)
```

Their sizes are respectively `4,9,9,13,5,4,1`.  Thus (1.3) proves (1.4).
The factors in (2.4) are based minors, not claimed to be necessary: if one
vanishes, a different chart may still work.  They are sufficient and reduce
the desired all-parameter statement to one fixed provider.

Changing the row basis of `H_B` multiplies every `p_ij` by the same nonzero
determinant, so the nonvanishing of `Psi_B` is intrinsic.  If a future proof
uses a different annihilator chart, the 45 possible pairs give a fixed
finite chart cover.

## 3. Small formulas for the annihilator

The annihilator itself can be computed without exterior powers.

For odd `B`, the completed target map is invertible, so before the already
certified invertible coordinate changes one may take

```text
H_B = K_B T_B^(-1).                                   (3.1)
```

For even `B`, write the definitional factorization

```text
T_B=R_B P_8 U_B,       K_B=P_2 U_B,
R_B=V_B[:,0:8],        V_B in GL_10.                  (3.2)
```

Then the row space annihilating `R_B` is

```text
H_B = P_2 V_B^(-1),                                   (3.3)
```

again followed by the invertible target frame change.  Equations
(3.1)-(3.3) show that each `p_ij` is a `2x2` minor of rows obtained from one
completed regular inverse.  The selected-mode determinant theorem makes it
a fixed-degree rational function of `j` with polynomial numerator and
denominator height.

Thus a proof of (1.3) may use four bordered minors, a common factorization,
or a finite Ore recurrence.  It does not need to construct `wedge^2W_B`.

## 4. Exact status

Closed:

```text
rank D_B=28 for every B>=5;
representation identity ker(restriction)=H_B wedge V^*;
fixed seven-layer minors (2.4);
reduction to four 2x2 Pluecker coordinates;
polynomial height conditional on their nonvanishing.                  (4.1)
```

Subsequently closed by `T2-DEFECT-SEVEN-LAYER-PSI-THEOREM.md`:

```text
odd and even all-j proof that Psi_B!=0;
therefore all-B seven-layer projection incidence.                     (4.2)
```

Still open:

```text
changing-mode lattice transport and cap-to-bottom energy;
the actual T4 endpoint map and CommonRoy Gate I.                       (4.3)
```

## 5. Checker

Run

```text
python computations/t2_defect_seven_layer_plucker_reduction.py
```

The checker constructs `H=[I_2|X]`, the `45x28` exterior graph only, and the
seven fixed minors.  It verifies the factorization (2.4) symbolically in
under one second on the reference machine.  It does not evaluate any `B`
and cannot be mistaken for an all-parameter nonvanishing proof.
