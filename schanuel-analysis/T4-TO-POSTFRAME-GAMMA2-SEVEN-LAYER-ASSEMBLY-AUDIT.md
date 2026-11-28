# T4 grade packet to post-frame Gamma^2 seven-layer assembly audit

Date: 2026-11-27

## 1. Verdict

There is an honest typed integral map from the actual growing T4 grade
packet to a direct sum of the two finite post-frame divided-square fibres.
After saturating each emitted Pluecker line, the map preserves the primitive
constant and the declared evaluation as well.  This closes the grade-packet
assembly, but not the actual endpoint comparison required by Gate I:

```text
T4 grade packet -> direct sum Gamma^2(Mat_2(Z))
                -> direct sum saturated Pluecker lines INTEGRAL CHAIN MAP;
primitive constant and integral evaluation             CONSTRUCTED AFTER
                                                        SATURATION;
fold to one actual rank-28 T2 defect fibre             RANK AT MOST TWO;
actual growing T4-to-T2 seven-layer assembly           NOT CONSTRUCTED.
```

For the emitted integral frames, the two Pluecker contents are

```text
g_5=2450378146600784085576833106186448422904424,
g_6=70950750908794182108356589078007508328666580568516994603832. (1.1)
```

They are both prime to three and `gcd(g_5,g_6)=8`.  Consequently no number
of copies of the *unsaturated* based fibres can receive the primitive T4
constant through the relation `M_q z_0=3E_0`.  But every entry of `L_B` is
divisible by `g_B`, so

```text
L_B^sat=L_B/g_B                                      (1.2)
```

is integral and has primitive visible image.  A Bezout row on that image
then intertwines `lambda_q(E_s)=3^s` exactly.  The saturation has fixed
cokernel exponent `lcm(g_5,g_6)` for any number of direct-sum copies.

Thus the strict content no-go applies only to the currently emitted
unsaturated frame lattices.  The report constructs the minimal controlled
isogeny repair.  What remains missing is not another scalar normalization:
it is 28 independent directions in one same-object T2 defect fibre, with
the actual endpoint and metric maps.

The excluded Masullo manuscript is not used, cited or mined.

## 2. The typed direct-sum chain map

Let

```text
Z_q=Z<z_0,...,z_q>,       Y_q=Z<E_0,...,E_q>,
M_q|Z_q=3 I_(q+1).                                      (2.1)
```

Equation (2.1) is the literal actual packet identity from
`T4-ACTUAL-SIMULATED-MULTIPLICITY-PACKET-AUDIT.md`.  For each grade choose
one of the exact finite packets `B_s in {5,6}` and put

```text
F_s=Gamma^2(Mat_2(Z)),
V_s=Lambda^2(Z^10),
L_s^sat:F_s->V_s,
L_s^sat(ad)=p_(B_s)^prim,
L_s^sat(bc)=-p_(B_s)^prim.                            (2.2)
```

All other displayed divided-square generators map to zero.  Define based
integral maps

```text
S_q(z_s)=3 ad_s,             T_q(E_s)=p_(B_s)^prim.   (2.3)
```

Then, in the literal bases,

```text
(direct_sum L_s^sat) S_q = T_q M_q.                   (2.4)
```

The visible columns in the direct sum are independent because they have
disjoint summand support.  Adding the fixed rank-nine transverse selector in
each `F_s` gives a positive Gram on the whole source.  Thus neither the
growing fibre count nor positivity is the first failure.

The factor three in (2.3) is forced at the primitive source level.  Sending
`z_s` to `ad_s` would require `T_q(E_s)=p_(B_s)^prim/3`, which is not
integral.

## 3. Primitive constant obstruction

Write

```text
p_B=g_B p_B^prim,       content(p_B^prim)=1.          (3.1)
```

The visible image of `L_B` is exactly

```text
im L_B = g_B Z p_B^prim.                              (3.2)
```

Consider any direct sum containing arbitrary numbers of the emitted `B=5`
and `B=6` fibres.  If a target map sends the primitive constant to

```text
T(E_0)=(c_i p_(B_i)^prim)_i                           (3.3)
```

and an integral source map makes the constant square commute, then (3.2)
and `M_qz_0=3E_0` imply

```text
g_(B_i) divides 3c_i  for every i.                    (3.4)
```

Since both contents are prime to three, `g_(B_i)` divides `c_i`.  In
particular every `c_i` is divisible by eight.  Therefore (3.3) has content
at least eight and cannot generate a primitive constant line.  This remains
true after arbitrary integral mixing among copies: the statement is made in
the direct-sum saturated visible-line basis, so unimodular source or target
changes do not alter primitivity.

Equivalently, after saturating one fibre, the desired equation

```text
L_B x = 3 p_B^prim                                    (3.5)
```

has an integral solution exactly if `g_B|3`; (1.1) proves that it does not.
This proves the no-go for the unsaturated maps.  It also identifies and
constructs the repair: replace `L_B` by the integral map `L_B^sat=L_B/g_B`.
The inclusion of its old image into its new image has cyclic cokernel
exponent `g_B`.  On a direct sum, the exponent is the least common multiple,
not the product; hence arbitrary repetition of the `B=5,6` packets has the
fixed exponent

```text
d_sat=lcm(g_5,g_6).                                  (3.6)
```

This is an explicit candidate controlled-isogeny charge.  It has not yet
been identified with the existing all-window `D_fin` owner.

## 4. Evaluation obstruction

The actual T4 evaluation is

```text
lambda_q(E_s)=3^s.                                    (4.1)
```

For every integral functional `ell_s in V_s^*`, equation (3.1) gives for
the unsaturated frame

```text
ell_s(p_(B_s)) in g_(B_s) Z.                          (4.2)
```

Thus the unsaturated frame cannot satisfy an integral direct-sum evaluation

```text
ell T_q(E_s)=lambda_q(E_s)=3^s                        (4.3)
```

because it would require `g_(B_s)|3^s`, impossible for either emitted
packet.  For the saturated map, however, primitivity gives a Bezout row

```text
epsilon_B(p_B^prim)=1.                               (4.4)
```

On the grade-`s` summand take `ell_s=3^s epsilon_(B_s)`.  Then

```text
ell T_q(E_s)=3^s=lambda_q(E_s)                       (4.5)
```

integrally.  Its logarithmic height grows by `O(s)` plus the fixed Bezout
height.  Hence constant and evaluation compatibility are genuinely closed
on this finite repeated-line packet.  Raw-to-actual spectral comparability
still cannot finish the endpoint: it needs the same-object rank-28 and
weighted endpoint maps described next.

## 5. Why production translation does not supply rank 28

The actual central T2 defect is not a line.  With

```text
W_B subset Q^10,       dim W_B=8,
```

its image is `Lambda^2 W_B`, of rank 28, and its seven layer projection
ranks are

```text
(4,9,9,13,5,4,1).                                     (5.1)
```

Each post-frame divided-square fibre instead sees one line `Q p_B`.
Keeping the direct sum separates these lines and can create abstract rank,
but it is then not the single T2 defect object in (5.1).  Folding copies
back by the existing coordinate identity gives only the span of `p_5,p_6`,
which has rank two.  Repeating production grades changes the T4 labels
`s,t` and multiplies evaluation by three; it does not rotate either T2
Pluecker line.  Hence the existing production translation cannot raise
this rank from two to 28.

Arbitrary new maps rotating the line copies into 28 directions are not
ruled out by dimension.  They would have to be supplied as actual based
maps

```text
J_s:Z p_(B_s)^prim -> Lambda^2 W_B                   (5.2)
```

whose sum is saturated of rank 28, respects all seven fixed layer
projections, intertwines the constant and evaluation rows, and has
subcritical weighted condition number.  No such maps follow from frame
change in `Mat_2`, because that frame change keeps the underlying two-plane
fixed.  This is the next missing provider after saturation.

## 6. Interaction with the spectral transfer theorem

The raw-to-actual theorem transfers terminal norm and reciprocal
transversality once maps `T_N,U_N` already satisfy the based endpoint,
constant and evaluation identities.  Saturation closes those identities on
the selected grade lines.  It does not provide a target map from their
abstract direct sum to the single actual rank-28 defect, nor a map on the
remaining T4 source and relation cells.  Therefore spectral transfer still
cannot be invoked to turn (2.4) into the desired full actual assembly.

The exact status is:

```text
unsaturated emitted-frame primitive/evaluation map     STRICT NO-GO;
saturated growing direct-sum Gamma^2 chain map         CONSTRUCTED;
primitive constant after saturation                    CONSTRUCTED;
integral declared evaluation after saturation          CONSTRUCTED;
positive saturated direct-sum transverse Gram          CONSTRUCTED;
fixed controlled-isogeny exponent d_sat                COMPUTED;
single-fibre rank-28 seven-layer assembly               NOT OBTAINED;
28-direction same-object rotation/return provider       OPEN;
Gate I / Schanuel                                       OPEN;
Masullo 940-page material                     EXCLUDED_FALSE_PROOF.
```

Run

```powershell
python computations/check_t4_to_postframe_gamma2_seven_layer_assembly.py
```

for the exact frame contents, typed chain square, primitive/evaluation
divisibility obstruction, direct-sum positive Gram, and rank-two fold.
