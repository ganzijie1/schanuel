# T2 fixed-Schubert projected dynamics no-go

Date: 2026-11-26

## 1. Verdict

The terminal reduction

```text
det(F Z_B) != 0
```

is exact, but the four entries of `FZ` do not form a closed dynamical state.
In particular, the natural candidate region `det(FZ)>0` is not invariant
under the actual regular graph/Riccati transfer on the full graph chart.

This is proved by one exact rational family at a legal regular step, not by
finite sampling.  It eliminates a projected two-by-two sign-cone proof.  It
**does not refute the distinguished actual orbit** produced by the top cap,
central defect, and recovery.  Consequently the all-parameter fixed-Schubert
theorem remains OPEN.

## 2. Exact one-step family

Use the invariant quotient section `R_e`, the fixed kernel basis `K`, and the
fixed terminal form `F` from the existing graph reduction.  At the legal
regular step

```text
(colour,incoming mode)=(2,8),       (2,8) -> (3,6),
```

let `T` be the exact mode transfer followed by the true colour dilation.
Choose a rational right inverse `Z_0` of `F` and a nonzero matrix `E` whose
first column lies in `ker F` and whose second column is zero.  Then

```text
Z(x)=Z_0+xE,                 F Z(x)=I_2               (2.1)
```

identically in `x`.  Thus every member of the family has the same current
fixed-Schubert projection and has `det(FZ(x))=1>0`.

Transport `R_8+KZ(x)` by `T`, renormalize its quotient projection to the
identity, subtract `R_6`, and call the resulting graph `Z'(x)`.  Exact
rational simplification gives

```text
det H(x)
 = -(63650068948503442242267232 x
     -115333942028466982256963863)
    /74317863236840351631360,                           (2.2)

det(F Z'(x))
 = -192(98129745481789707840 x
        +834824986581272814273169)
   /(63650068948503442242267232 x
      -115333942028466982256963863).                    (2.3)
```

Here `H(x)` is precisely the next quotient-coordinate matrix.  Therefore:

```text
x=0:   det H != 0,  det(FZ') > 0;
x=10:  det H != 0,  det(FZ') < 0.                       (2.4)
```

More strongly, at

```text
x_*=-834824986581272814273169/98129745481789707840,     (2.5)
```

the next chart is still defined but `det(FZ'(x_*))=0`.  Hence the actual
regular Riccati map can carry a graph with `FZ=I_2` exactly onto the terminal
Schubert divisor.

This is not an accidental one-dimensional effect.  The fibre of the map
`Z -> FZ` has dimension twelve.  Linearizing the normalized Riccati step at
`Z_0` along these twelve invisible directions gives a map

```text
ker(F) tensor Q^2  ->  Mat_(2x2)(Q)
```

of rank exactly four.  Thus the hidden fibre directions control all four
entries of the next projected matrix to first order.  Any closed state must
retain additional graph coordinates; adding only the current determinant or
the four current entries cannot repair the recurrence.

## 3. Consequences for the proposed proof routes

Equation (2.1) together with (2.3) proves that **FZ is not a closed state
variable**.  No recurrence of the form

```text
FZ_next = Phi(j,e,FZ)
```

can represent the true regular graph dynamics.  It also proves that the
single inequality `det(FZ)>0`, even augmented by nonsingularity of the graph
chart, is not a universally invariant sign region.

This explains why the fixed 15-dimensional terminal quotient does not by
itself close the problem.  The terminal functional factors through
`wedge^2(ker Q/W)`, but colour transport leaks into it from the rest of the
45-dimensional exterior state.  The existing seven-layer calculation shows
that the minimal fixed-sector closure is the complete 45-dimensional space.
The present theorem makes the same obstruction visible directly in the
nonlinear graph chart.

The result does not prove that the special top-cap orbit ever uses the
perturbation direction `E`.  It therefore neither proves nor disproves
`det(FZ_B)!=0` for every legal `B`.  A valid proof still has to retain enough
of the hidden graph/exterior coordinates to distinguish the special orbit.
The viable targets are now narrower:

1. a defect-aware invariant cone in the full graph or seven-layer exterior
   state, whose projection implies `det(FZ_B)!=0`;
2. an odd/even asymptotic theorem for the actual 45-coordinate orbit with a
   nonzero first terminal amplitude and an effective remainder;
3. a recurrence for a genuinely closed moving bundle, including colour
   leakage and the central defect/recovery maps.

The projected `2x2` sign cone and a standalone 15-coordinate terminal
recurrence are insufficient.

## 4. Checker

Run

```text
python computations/t2_fixed_schubert_projected_dynamics_nogo.py
```

The checker reconstructs the exact mode and colour matrices, verifies
(2.1)--(2.5), proves the `4x12` fibre derivative has rank four, and checks
that the quotient chart is nonsingular at both sign examples and at the
exact divisor point.  No finite sample is extrapolated, and no claim about
the distinguished boundary orbit is made.
