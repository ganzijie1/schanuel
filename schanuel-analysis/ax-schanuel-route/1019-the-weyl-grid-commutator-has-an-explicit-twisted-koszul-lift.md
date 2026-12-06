# The Weyl--grid commutator has an explicit twisted Koszul lift

Status: theorem for the finite two-term Ferrers edge presentation tensored
with the two-variable frequency-grid Koszul complex, in both reflected charts.  The
twisted differential below is literal over the Weyl algebra and satisfies
`D^2=0`; no inverse of `P` is used.  This removes the commutator obstruction
of Note 1018.  It does not by itself prove that the chart-to-pullback map is
a quasi-isomorphism.  Together with the functorial strong-retract lift in
`1019-the-amplitude-koszul-lift-is-functorial-through-the-strong-retract.md`,
it does give a genuine three-factor differential.

## 1. Operator convention

Work in the two-variable Weyl algebra

```text
W_2=Q<z_u,D_u,z_v,D_v>/([D_i,z_i]=1; cross pairs commute).       (1.1)
```

Here `(z_v,D_v)` denotes the lower-chart operator copy and `(z_u,D_u)` its
reflected upper-chart copy.  They are bookkeeping copies on the direct sum
of chart presentations, not a claim that the unsplit Hermite row space has
two independent native Weyl coordinates.  The irrelevant grid variable is
central on each chart; constructing the actual chart-to-spectral comparison
remains the separate qualification in Section 6.

Every displayed coefficient acts on the **left** of an actual Hermite row.
The product `AB` means first apply `B`, then `A`.  The Ferrers edge map is a
map of underlying rational operator spaces; it is not being declared
`W_2`-linear.  Thus the two orders in a mixed square are literally

```text
P_i delta_F       and       delta_F P_i.                         (1.2)
```

This fixes the left/right ambiguity in the obstruction of Note 1018.

Let

```text
P_u=P(D_u),       P_v=P(D_v).                                   (1.3)
```

For a lower-chart edge `(c,H)`, retain the notation of Note 1014:

```text
r_N=r(c+1,H),  r_L=r(c,H),  r_D=r(c,H-1),
R=max(r_N,r_L,r_D+1),       a=R-r_D >=1.                         (1.4)
```

The only coefficient that fails to commute with the relevant grid
operator is the down coefficient.  Before its minus sign it is

```text
B_v=z_v P_v^a+R P_v' P_v^(a-1).                                (1.5)
```

The upper chart has the reflected coefficient `B_u`, obtained by
`u<->v`.

## 2. Exact division of the commutator

Put

```text
C_i=P_i' P_i^(a-1).                                             (2.1)
```

The Weyl identity `P_i z_i=z_iP_i+P_i'` gives

```text
[P_i,B_i]=P_i B_i-B_i P_i=P_i'P_i^a=C_iP_i=P_iC_i.              (2.2)
```

Although the notation resembles division by `P_i`, (2.1) is an ordinary
polynomial operator because `a>=1`.  Define the grid-positive lift

```text
tilde B_i=B_i-C_i
             =z_iP_i^a+(R-1)P_i'P_i^(a-1).                     (2.3)
```

Then the obstruction becomes the exact intertwining identity

```text
P_i tilde B_i=B_iP_i.                                           (2.4)
```

For the actual down coefficient `-B_i`, its lifted value is
`-tilde B_i=-B_i+C_i`.  Every north and left coefficient is a polynomial in
`P_i`, so it already intertwines.  Hence if `delta_i^(1)` denotes the edge
map in which the single down coefficient `-B_i` is replaced by
`-tilde B_i`, then

```text
P_i delta_i^(1)=delta_i P_i.                                   (2.5)
```

This is the promised mixed homotopy in closed form: it merely changes `R`
to `R-1` on a grid-positive copy of the edge.

## 3. Why this is the Koszul null-homotopy

On the one-variable Koszul complex `K(P_i)`, exterior multiplication by
`gamma_i` is a homotopy for multiplication by `P_i`:

```text
d_G epsilon_(gamma_i)+epsilon_(gamma_i)d_G=P_i.                 (3.1)
```

If `h_i` is defined by

```text
[P_i,delta_i]=P_i h_i,                                         (3.2)
```

then `h_i` has the sole down entry `-C_i`.  Inserting `-h_i` on the copy
containing `gamma_i` gives

```text
delta_i-h_i=delta_i^(1).                                       (3.3)
```

Equations (3.1)--(3.3) are the elementary twisting-cochain cancellation:
the commutator factors through the Koszul boundary, and the mixed correction
uses its polynomial quotient.  No localization and no formal `P_i^(-1)`
occur.

## 4. The two-variable reflected differential

Let `C^F_1 -> C^F_0` be the direct sum of the lower and upper Ferrers edge
maps.  Let

```text
K_G=K(P_u,P_v),
d_G gamma_u=P_u,       d_G gamma_v=P_v,
d_G(gamma_u gamma_v)=-P_v gamma_u+P_u gamma_v.                  (4.1)
```

For a subset `S` of `{u,v}`, define the Ferrers edge map on the grid basis
`gamma_S` by

```text
lower: delta_S^-=delta^-       if v notin S,
       delta_S^-=delta_v^(1)   if v in S;

upper: delta_S^+=delta^+       if u notin S,
       delta_S^+=delta_u^(1)   if u in S.                       (4.2)
```

Thus the irrelevant grid direction remains central, while the relevant
direction uses (2.3).  On a homogeneous element of Ferrers degree `p`, put

```text
D(x tensor gamma_S)
 =delta_S(x) tensor gamma_S+(-1)^p x tensor d_G(gamma_S).        (4.3)
```

The degree table is

```text
total degree 3: C^F_1 tensor <gamma_u gamma_v>
total degree 2: C^F_0 tensor <gamma_u gamma_v>
                direct_sum C^F_1 tensor <gamma_u,gamma_v>
total degree 1: C^F_0 tensor <gamma_u,gamma_v>
                direct_sum C^F_1
total degree 0: C^F_0.                                         (4.4)
```

For example, on a lower edge `E^-`,

```text
D(E^- gamma_v)=delta_v^(1)(E^-) gamma_v-P_vE^-,
D(E^- gamma_u)=delta^-(E^-) gamma_u-P_uE^-,                    (4.5)

D(E^- gamma_u gamma_v)
 =delta_v^(1)(E^-) gamma_u gamma_v
  +P_vE^- gamma_u-P_uE^- gamma_v.                              (4.6)
```

The upper formulas exchange `u` and `v`.

### Theorem 4.1 -- TWISTED FERRERS--GRID TOTALIZATION

The operator (4.3) satisfies `D^2=0` on every degree in (4.4).

### Proof

Pure Ferrers squares vanish because the Ferrers presentation has only
degrees one and zero.  Pure grid squares vanish by (4.1).  For a lower
chart, the mixed identities are

```text
P_v delta_v^(1)=delta^- P_v,
P_u delta_v^(1)=delta_v^(1)P_u,
P_u delta^-=delta^-P_u.                                       (4.7)
```

The first is (2.5), and the other two hold because the lower Weyl
coefficients use only `(z_v,D_v)`.  Applying `D` twice to (4.6), the
`gamma_u` and `gamma_v` coefficients are respectively

```text
-P_v delta_v^(1)+delta^-P_v,
 P_u delta_v^(1)-delta_v^(1)P_u,                               (4.8)
```

and the scalar coefficient is `-P_uP_v+P_vP_u`.  All three vanish by
(4.7).  Equation (4.5) is the same calculation with one term omitted.
The upper chart is identical after reflection.  This exhausts (4.4).

## 5. Reflection sign

Let `tau` exchange

```text
(z_u,D_u,P_u,gamma_u,lower)
        <-> (z_v,D_v,P_v,gamma_v,upper).                         (5.1)
```

Exterior orientation forces

```text
tau(gamma_u gamma_v)=-gamma_u gamma_v.                          (5.2)
```

Equation (2.3) is invariant under (5.1), and (4.1) is equivariant only with
the sign (5.2).  Consequently

```text
tau D=D tau.                                                    (5.3)
```

Thus the correction is not two unrelated chart choices: it is one
reflection-equivariant mixed differential.

## 6. What is and is not closed

The obstruction in Note 1018, equation (3.2), is now closed at the chain
level.  The amplitude rectangle is handled by the integral strong
deformation retract of Note 998.  The functorial formula `L(f)=i_A f p_A`
of the amplitude-lift note is closed and composition preserving, so it
tensors with (4.3) to give an **actual** three-factor differential whose
square is zero.  No multiplicative lift of the individual amplitude
coordinates is needed.

What remains is the reflected overlap generator in the pullback `Q_T` and
the filtered quasi-isomorphism (equivalently, the required triangular
surjectivity) from the actual chart presentation.  These are comparison and
generation questions, not failures of either the mixed differential or the
amplitude lift.  In particular, Theorem 4.1 must not be read as proving the
whole three-factor Hermite comparison.

## 7. Exact verification

Run

```text
python tools/check-weyl-grid-twisted-totalization.py
```

The checker uses exact normal forms

```text
z_u^i z_v^j f(D_u,D_v)                                         (7.1)
```

and the literal relations `[D_i,z_i]=1`; it never commutativizes the Weyl
algebra.  For all actual Ferrers exponents in

```text
2<=L<=5,  0<=c<L-1,  1<=H<=3L,                                (7.2)
```

it verifies (2.2), (2.4), `D^2=0` on all Ferrers/grid exterior states in
both charts, and `tau D=D tau` including the sign (5.2).  This is 120
actual edges and 4320 exact state checks.
