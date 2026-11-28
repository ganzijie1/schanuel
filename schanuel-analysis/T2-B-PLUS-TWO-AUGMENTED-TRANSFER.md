# T2 fixed minor: an exact nonlocal `B -> B+2` connection

## Scope

This note attacks the actual central fixed-minor chain.  It does not infer an
all-`B` theorem from a longer scan.  There are three logically separate
outputs:

1. an all-parameter rational description of the top cap;
2. an exact fixed-dimensional, nonlocal `B -> B+2` transfer through every
   regular layer;
3. a bounded sign discovery and an exact counterexample to the simplest
   positive-Grassmannian induction.

The construction uses the already established Q-initial tight template and
the exact selected-mode blocks `A(c,m)`.

## 1. The top cap is one rational four-plane

Let `T_B` be the `34 x 38` top-cap matrix, with row colors `0,1` and modes
`2B-2,2B-1,2B,2B+1`.  Its Boolean tight pattern is fixed; only the four mode
values move.  Every entry is a polynomial in `B` of degree at most three.

Delete the first four columns.  The resulting `34 x 34` determinant is

```text
-B^3 (B-1)^2 (2B-1)^2 (4B^2-3B+1) Q(B) / 11664,

Q(B) = 1536B^7 - 3456B^6 + 2112B^5 + 528B^4
       - 856B^3 + 72B^2 + 118B - 25.
```

This identity is certified by the degree bound `34*3=102` and exact agreement
at 103 points.  After `B=x+4`, every coefficient of `Q(B)` is positive.  The
other factors are visibly positive for `B>=4`.  Hence the determinant never
vanishes in the target range.

Consequently the top kernel has the unique graph frame

```text
N_B = [ I_4 ] ,       T_B N_B = 0,
      [ W_B ]
```

where `W_B=-(T_B[:,4:])^{-1}T_B[:,:4]` is rational in `B`.  The actual state
at the first shared mode is the first ten rows

```text
U_B = [ I_4 ; G_B ] in Gr(4,10).
```

This is an all-parameter theorem, not interpolation evidence.  Interpolation
was useful for discovering compact entries of `G_B`, but is unnecessary for
the certificate.

## 2. Regular transfer and the nonlocal connection

Write `R(c,e)` for the exact regular transfer from incoming mode `e` to mode
`e-2`:

```text
R(c,e) = first 10 rows of
         -[A(c,e-2) A(c,e-1)]^{-1} A(c,e).
```

The local pair determinant proves the inverse exists.  The upper transfer is
also invertible.  Its determinant is independent of `c` and equals

```text
 e^3 (2e-1)^2 (e^2-e+1) (2e^2-2e+1)
     (3e^2-3e+2) (6e^2-6e+1)
 ---------------------------------------------------,
 (e-2)^3 (2e-3)^2 (e^2-3e+3) (2e^2-6e+5)
     (3e^2-9e+8) (6e^2-18e+13)
```

which is nonzero on the regular chain.

First connect the two top planes by the canonical shear

```text
H_B = [ I_4       0 ] ,       H_B U_B = U_{B+2}.
      [ G_{B+2}-G_B I_6 ]
```

At common color `c`, the incoming modes in the two chains differ by four.
Starting with `X_1=H_B`, propagate the ambient connection by

```text
e_c = 2(B-c+1),
X_c = R(c,e_c+4) X_{c-1} R(c,e_c)^{-1}.
```

This is the zero-curvature square

```text
X_c R(c,e_c) = R(c,e_c+4) X_{c-1}.
```

Let `d=floor((B+1)/2)` be the defect color of the `B` chain.  The `B+2`
chain has one additional regular layer at color `d`.  Therefore

```text
mathcal A_B = R(d, 2((B+2)-d+1)) X_{d-1}
```

satisfies, identically,

```text
mathcal A_B P_B = P_{B+2},
```

where `P_B` and `P_{B+2}` are the respective four-frames immediately before
their defects.  The proof is induction on the displayed commuting square;
it is valid for every `B>=4` for which the separated-cap chain is defined.

This is a genuine finite-dimensional nonlocal transfer.  Its closed ambient
state is a `10 x 10` connection (99 projective coordinates) plus the scalar
lattice parameters.  It is not claimed minimal.  A plane-only closure would
need no information about the complementary six directions, whereas the
conjugation step explicitly uses that information; the previous failed Ore
and single-step tests are consistent with this obstruction, but do not prove
a lower bound of 99.

## 3. Cone attempt: what works and what fails

For `B=5,...,12`, exact arithmetic finds that every entry of `mathcal A_B` is
nonzero and its sign matrix factors as a row sign times a column sign.  The
right signs are

```text
(+,+,+,+,+,+,+,+,+,-),
```

and the left signs alternate with the defect-color parity.  Thus a signed
coordinate orthant is a plausible auxiliary cone.  This is currently a
bounded discovery only; no all-parameter sign proof is asserted.

More importantly, entrywise positivity does not lift to the four-plane cone.
At `B=5`, consider fourth minors with

```text
I=(0,1,2,3),   J=(0,1,2,4).
```

The sign rectangle

```text
(sign Delta_I,I, sign Delta_J,I, sign Delta_I,J, sign Delta_J,J)
= (+,+,-,+)
```

violates the outer-product identity required for a row/column reorientation
of the fourth compound matrix.  Hence `wedge^4 mathcal A_B` does not preserve
the naive reoriented positive Grassmann cone.

The useful conclusion is narrower and concrete: `mathcal A_B` supplies the
missing exact parity augmentation, but a successful interval induction must
pass through the special two-dimensional defect quotient (or retain a
smaller collection of defect-adapted Pluecker ratios).  Total positivity of
the full four-plane transfer is now ruled out as the direct route.

## 4. Reproduction

Run:

```powershell
python computations/check_t2_b_plus_two_augmented_transfer.py
```

The checker labels the top-chart and zero-curvature statements as
all-parameter algebraic theorems, labels the sign pattern as bounded, and
prints the fourth-compound obstruction separately.

## Status

The requested nonlocal `B -> B+2` transfer now exists exactly.  It does not
yet prove the fixed-minor sign for all `B`: the remaining bottleneck is an
invariant cone after the odd/even defect reduction, not closure of the
regular bulk chain.
