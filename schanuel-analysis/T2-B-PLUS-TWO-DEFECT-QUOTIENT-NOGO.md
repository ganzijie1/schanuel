# T2 `B -> B+2`: exact defect quotient and the failure of a two-dimensional transfer

## 0. Outcome

The exact `10 x 10` connection `mathcal A_B` from
`T2-B-PLUS-TWO-AUGMENTED-TRANSFER.md` does carry the actual pre-defect
four-plane for `B` to the one for `B+2`.  It does **not** induce a map between
the two-dimensional defect quotients which control the central fixed minor.

There are three precise conclusions.

1. The relevant quotient can be written explicitly as

   ```text
   q_B = C_B^(-1) M_B = [I_2 | R_B],
   M_B=K_B V_B=[C_B | D_B],
   R_B=C_B^(-1)D_B.
   ```

   Here `V_B=[I_4;X_B]` is the canonical pre-defect frame and
   `C_B=M_B[:,0:2]`.  Its determinant is exactly the target `m_B`.

2. A genuine quotient transfer would require

   ```text
   M_(B+2) J_B = S_B M_B
   ```

   for some `2 x 2` matrix `S_B`, where
   `mathcal A_B V_B=V_(B+2)J_B`.  This fails already at `B=5`: the stack of
   the two `2 x 4` matrices has rank four.  Hence there is no induced
   `2 x 2` transfer and no Möbius action on this quotient.

3. Restricting both defect maps to the fixed first-two-coordinate section
   does give

   ```text
   T_B=C_(B+2) C_B^(-1),       C_(B+2)=T_B C_B.
   ```

   But `det T_B=m_(B+2)/m_B`.  Positivity of this determinant is exactly the
   desired parity-step sign persistence, not an independent proof of it.

Thus the requested two-dimensional closure fails exactly.  The smallest
remaining inequality, after the finite sign pattern is assumed, is one
scalar cross-product inequality in section 6.  It is still an all-`B` open
target.

## 1. The canonical four-coordinate state

Let `P_B` be the actual pre-defect four-plane in the ambient ten-space and
let

```text
V_B=[I_4;X_B] : E=Q^4 -> P_B subset Q^10
```

be the canonical graph frame used by the fixed-minor computation.  Let
`K_B` be the two canonical missing-coordinate constraints at the defect.
The restriction of the compatibility map to the actual plane is

```text
kappa_B:E -> Q^2,       M_B=K_B V_B.                    (1.1)
```

The central condition is `rank M_B=2`.  The selected fixed minor uses

```text
E_0=span(e_1,e_2),
C_B=M_B[:,0:2],
m_B=det C_B.                                            (1.2)
```

Consequently `m_B != 0` says not only that `kappa_B` is onto, but that the
fixed section `E_0` maps isomorphically onto the defect output.

These statements are exact linear algebra for every legal `B`.  The current
all-parameter assertion `m_B<0` remains open.

## 2. The actual two-dimensional quotient

Assume only at the displayed parameter that `m_B != 0`.  Split

```text
M_B=[C_B | D_B],        C_B,D_B in Mat_(2 x 2)(Q).
```

Normalize the quotient coordinates by

```text
q_B=C_B^(-1)M_B=[I_2 | R_B],       R_B=C_B^(-1)D_B.    (2.1)
```

Then

```text
H_B=ker q_B=ker M_B
   = image Z_B,
Z_B=[-R_B]
    [ I_2],                                               (2.2)
```

and the relevant defect quotient is

```text
D_B^def=E/H_B  ~= Q^2.                                  (2.3)
```

This is the two-dimensional quotient that really controls the fixed minor.
The post-defect admissible source is the complementary object `H_B`; the
fixed minor measures whether the fixed section `E_0` is transverse to it.

Equation (2.1), unlike a fitted projective coordinate, is an exact formula.
It also exposes the logical dependence: using this normalization for all
`B` already requires nonvanishing of the minor being studied.  For a
non-circular induction it can be used after a base case and must then prove
that the next `C_(B+2)` remains invertible.

## 3. Insert the exact `10 x 10` connection

The augmented transfer supplies

```text
mathcal A_B P_B=P_(B+2).
```

Because both endpoint frames are canonical, there is a unique invertible
`4 x 4` coordinate change

```text
mathcal A_B V_B=V_(B+2) J_B,                           (3.1)
J_B=(mathcal A_B V_B)[0:4,:].                          (3.2)
```

Put

```text
N_B=K_(B+2) mathcal A_B V_B
   =M_(B+2)J_B.                                        (3.3)
```

For `mathcal A_B` to descend to a map

```text
E/ker M_B -> E/ker M_(B+2)
```

with the coordinate action `J_B`, it is necessary and sufficient that

```text
J_B(ker M_B) subset ker M_(B+2),                       (3.4)
```

or equivalently

```text
ker M_B subset ker N_B.                                (3.5)
```

Both kernels have dimension two whenever the two maps have rank two, so
(3.5) would be equality.  The following are equivalent:

```text
there exists S_B in Mat_(2 x 2)(Q) with N_B=S_B M_B;
rowspace(N_B) subset rowspace(M_B);
rank([M_B;N_B])=2.                                     (3.6)
```

This criterion is an all-parameter identity.  It is not a finite inference.

## 4. Exact counterexample at `B=5`

Exact rational evaluation at `B=5` gives

```text
rank M_5=2,
rank N_5=2,
rank([M_5;N_5])=4.                                    (4.1)
```

For a compact independently checkable certificate, reduce the exact
rational determinant modulo the prime `p=1000003`.  No denominator vanishes,
and

```text
det([M_5;N_5]) mod 1000003 = 846170 != 0.              (4.2)
```

Reduction modulo a good prime cannot turn a zero rational determinant into
a nonzero residue, so (4.2) is an exact nonvanishing certificate over `Q`.

There is a still sharper form.  Let `Z_5` be the canonical kernel frame in
(2.2).  Then

```text
det(N_5 Z_5) mod 1000003 = 78393 != 0.                 (4.3)
```

Thus the old admissible plane `ker M_5` maps isomorphically onto the entire
next defect output instead of being killed by it.  The two kernels in the
common four-coordinate source are complementary.

The one exact counterexample proves that the proposed all-`B` induced
quotient transfer does not exist for this `mathcal A_B`.  It is stronger
than a failure to discover a convenient formula.

For orientation only, exact checks at every `B=5,...,12` also give stack
rank four.  This wider range is **FINITE SCAN ONLY** and is not used to
upgrade (4.1) into any additional all-parameter statement.

## 5. Why there is no Möbius repair on the quotient

A Möbius action on a projective quotient coordinate presupposes a
well-defined linear map on the quotient.  Choose `x` in `ker M_5` with
`N_5 x != 0`, which exists by (4.3).  Then `x` and `0` define the same class
in the old quotient, but their proposed images define different classes in
the next quotient.  Therefore the image is not a function of the old
quotient class.

No choice of basis in either two-dimensional quotient repairs this: kernel
preservation is basis independent.  In particular, a rational interval or
cone in one projective coordinate cannot be invariant under a map which is
not defined.

The smallest state that separates the two consecutive defect outputs on the
counterexample is four-dimensional:

```text
x |-> (M_5 x,N_5 x),
```

whose matrix is invertible by (4.1).  This does not prove that four is the
minimal dimension of every possible augmented recurrence.  It proves that
the particular two-dimensional quotient discards exactly the information
needed to determine the next one.

## 6. The fixed-section `2 x 2` matrix and its circular determinant

There is one legitimate but weaker `2 x 2` matrix.  As long as `C_B` is
invertible, define

```text
T_B=C_(B+2) C_B^(-1).                                  (6.1)
```

Then, tautologically,

```text
C_(B+2)=T_B C_B,
det T_B=m_(B+2)/m_B.                                   (6.2)
```

This compares the two raw defect-output bases obtained from the fixed
section `E_0`.  It is not induced by `mathcal A_B` on `D_B^def`, because
`mathcal A_B` neither preserves the defect kernels nor the fixed sections.

Write

```text
T_B=[alpha_B beta_B]
    [gamma_B delta_B].                                 (6.3)
```

On projective slopes it has the formal Möbius action

```text
F_B(z)=(gamma_B+delta_B z)/(alpha_B+beta_B z),          (6.4)
F_B(v)-F_B(u)
 =det(T_B)(v-u)/((alpha_B+beta_B v)(alpha_B+beta_B u)). (6.5)
```

Equations (6.1)-(6.5) are exact identities.  They do not prove a sign.

On the finite exact range `5<=B<=12`, one finds

```text
sign T_B=[- +]
         [- +],
det T_B>0.                                             (6.6)
```

This is **FINITE SCAN ONLY**.  Moreover the entry signs in (6.6) do not force
the determinant sign: matrices with that sign pattern can have either
orientation.

Put

```text
x_B=-alpha_B,  y_B=beta_B,
z_B=-gamma_B,  w_B=delta_B.                            (6.7)
```

Under the positivity suggested by (6.6), the exact remaining inequality is

```text
y_B z_B > x_B w_B,                                    (6.8)
```

or equivalently

```text
y_B/x_B > w_B/z_B.                                    (6.9)
```

But by (6.2), (6.8) is exactly `m_(B+2)/m_B>0`.  With the base values
`m_5<0` and `m_6<0`, proving it on both parity branches would prove the
target.  Conversely, it cannot be cited as progress unless its two sides
are controlled independently of the already known target minors.

## 7. Cone and interval audit

The ordinary signed orthant

```text
x_B,y_B,z_B,w_B>0
```

is insufficient.  For example, both

```text
[-1 1]       [-2 1]
[-2 1]  and  [-1 1]
```

have the sign pattern (6.6), while their determinants have opposite signs.
The refined cone

```text
C={x,y,z,w>0 : yz>xw}
```

would suffice, but membership in `C` is precisely (6.8), the desired sign
ratio.  No closed recurrence for `(x,y,z,w)` independent of `C_(B+2)` has
been derived.  Calling `C` invariant would therefore merely restate the
problem.

The finite ratios `y_B/x_B` and `w_B/z_B` are very close, especially on the
even branch.  This makes a coarse interval based only on the entry signs
structurally inadequate: the proof needs a strict comparison of two nearby
projective quantities, with an effective gap.  Finite decimal separation is
not an all-`B` bound.

## 8. Exact boundary between theorem and scan

### All-parameter linear algebra

* the quotient formulas (2.1)-(2.3), whenever `m_B != 0`;
* the coordinate identity (3.1)-(3.3);
* the descent criterion (3.4)-(3.6);
* the fixed-section identities (6.1)-(6.5);
* equivalence of sign persistence and (6.8).

### Exact global obstruction

* the single rational counterexample `B=5` in (4.1)-(4.3) proves that the
  proposed quotient transfer does not exist for all `B`.

### Finite discovery only

* stack rank four for `5<=B<=12`;
* the sign pattern (6.6) and positivity of `det T_B` on that range;
* the observed separation in (6.9).

### Still open

* `m_B<0` for every integer `B>=5`;
* all-`B` entry signs in (6.6);
* the strict cross-product inequality (6.8);
* any non-circular augmented recurrence of dimension at least four carrying
  enough information from one defect to the next.

## 9. Next viable target

The exact `10 x 10` connection remains useful, but it must be paired with a
state that remembers how the next constraint rows sit relative to the old
kernel.  The immediate low-dimensional target is not a two-dimensional
quotient.  It is an augmented four-coordinate chart containing both

```text
M_B x  and  M_(B+2)J_B x.
```

One useful proof would factor or bound the four scalar entries of the
fixed-section `T_B` without computing them from the already formed target
minor, and prove

```text
beta_B(-gamma_B) > (-alpha_B)delta_B
```

by a genuine parity recurrence or effective asymptotic estimate.  Until
such an independent formula exists, the exact minimal remaining statement
is (6.8), and the all-`B` fixed-minor sign remains open.

## 10. Reproduction

Run

```powershell
python computations/check_t2_b_plus_two_defect_quotient_nogo.py
```

The checker verifies the exact `B=5` counterexample, the good-prime residues,
the failure of quotient descent, the fixed-section determinant identity, and
the bounded sign discovery.  Its output explicitly keeps the all-`B` target
open.
