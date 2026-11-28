# T2 actual post-frame divided-square and transverse-Gram audit

Date: 2026-11-27

## 1. Verdict

The T2 corpus does not contain canonical linear maps from the full raw
coefficient lattice to two vector-state generators.  The actual central
object is a two-plane, and choosing two generators is a chart choice.  Thus
the raw-source maps previously denoted `A_q,B_q` do not exist on the claimed
object.

There is nevertheless an honest finite-packet construction.  For each of the
exact actual packets `B=5` and `B=6` (the odd and even-recovered branches),
choose the two columns of the corpus' actual post-defect frame, clear their
denominators separately, and write the resulting integral frame as

```text
N_B=[n_0 n_1] in Mat_(10 x 2)(Z).                    (1.1)
```

On the based frame-change lattice

```text
F=Mat_2(Z)=Z<a,b,c,d>,       C=[a b; c d],           (1.2)
```

the two actual vector-state maps are

```text
A_B(C)=a n_0+c n_1,
B_B(C)=b n_0+d n_1.                                  (1.3)
```

They are integral and linear.  Their wedge is

```text
A_B(C) wedge B_B(C)=(ad-bc)(n_0 wedge n_1).          (1.4)
```

Consequently the universal divided-square map is an integral linear map

```text
L_B:Gamma^2 F -> Lambda^2 Z^10                       (1.5)
```

whose image is exactly the actual post-defect Pluecker line.  Its kernel has
rank nine and admits a fixed unimodular integral splitting, independent of
`B`.  Adding the identity Gram on this kernel gives a positive-definite
transverse Gram.  This closes the requested construction on the two real
finite packets without treating the quadratic pair-to-wedge map as linear.

It does not produce a linear map from the full raw coefficient source or
from the T4 source.  Nor does it prove the construction exists on the actual
orbit for every `B`: that requires the still-open all-parameter central
nonvanishing `D_B tau_B != 0`.

## 2. Exact divided-square matrix

Order the based generators of `Gamma^2 F` as

```text
gamma_2(a),gamma_2(b),gamma_2(c),gamma_2(d),
ab,ac,ad,bc,bd,cd.                                   (2.1)
```

Put `p_B=n_0 wedge n_1` in the lexicographic 45-coordinate basis of
`Lambda^2 Z^10`.  Direct substitution in the universal formula gives

```text
L_B=[0,0,0,0,0,0,p_B,-p_B,0,0].                     (2.2)
```

For

```text
gamma_2(C)=(a^2,b^2,c^2,d^2,ab,ac,ad,bc,bd,cd)^T,
```

equations (1.4) and (2.2) give the exact identity

```text
L_B gamma_2(C)=A_B(C) wedge B_B(C).                  (2.3)
```

There is no division by two and no localization.  The content of `p_B` may
be nontrivial because (1.1) clears the two rational frame columns separately.
This content records the chosen integral sublattice of the rational
two-plane; it neither changes the rational Pluecker line nor the kernel of
`L_B`.

For both `B=5` and `B=6`, every one of the seven fixed layer projections of
`p_B` is nonzero.  In fact all 45 coordinates are nonzero in these two
packets.  This is an exact finite-packet assertion, not an all-parameter
incidence theorem.

## 3. Integral kernel and positive transverse complement

Let `z=ad`, the seventh generator in (2.1).  A fixed basis of `ker L_B` is
given by the eight standard generators other than `ad,bc`, together with

```text
k_*=ad+bc.                                            (3.1)
```

The ten columns

```text
Q=[z | k_1 ... k_9]                                  (3.2)
```

form a unimodular matrix and satisfy

```text
L_B Q=[p_B | 0].                                     (3.3)
```

Define the integral transverse observation

```text
C_perp=[0 | I_9] Q^(-1):Gamma^2 F -> Z^9.            (3.4)
```

Then

```text
C_perp Q=[0 | I_9],
ker L_B intersect ker C_perp=0.                      (3.5)
```

With the standard positive Gram on `Lambda^2 R^10`, put

```text
G_B=L_B^T L_B+C_perp^T C_perp.                       (3.6)
```

In the unimodular basis `Q`,

```text
Q^T G_B Q=diag(||p_B||^2,I_9),
det G_B=||p_B||^2>0.                                 (3.7)
```

Thus (3.6) is an explicit integral positive-definite Gram, and the transverse
part costs no denominator and no parameter-dependent change of basis.  The
visible coefficient height is exactly the height already present in the
chosen actual post-frame.

## 4. Exact object boundary

The construction above parameterizes changes of basis of one actual
two-plane.  It has three strict limitations.

First, `F=Mat_2(Z)` is not the raw coefficient source.  The map from a moving
raw solution to its two-plane is Grassmann-valued; choosing a frame is not a
linear operation on that source.

Second, `im L_B` has rank one.  It is the specified actual Pluecker line, not
the complete rank-28 central defect image `Lambda^2 W_B`, and it is not a
45-dimensional seven-layer fibre surjection.

Third, the rank-nine complement in (3.4) is internal to `Gamma^2 Mat_2(Z)`.
It does not restore the transverse directions discarded when the raw source
was replaced by its actual post-defect line.  Hence it cannot serve as the
missing full raw/T4 positive complement in Gate I.

The all-parameter structural statement is therefore conditional and exact:

> Whenever the actual top determinant line survives the central defect and
> an integral based frame of the resulting two-plane is supplied, formulas
> (1.3)--(3.7) give an integral denominator-free divided-square source and a
> positive transverse Gram.  The only parameter-dependent input is that
> actual frame.

The current corpus proves the ambient defect rank and supplies finite exact
actual packets, but it does not prove survival of the specified actual line
for every `B`.  Therefore the finite construction cannot be promoted to an
all-parameter T2/T4 endpoint.

## 5. Status

```text
actual B=5 odd post-frame A_B,B_B                    CONSTRUCTED;
actual B=6 even-recovered post-frame A_B,B_B         CONSTRUCTED;
integral Gamma^2 -> seven-layer Lambda^2 map          PROVED;
rank-nine primitive kernel splitting                  PROVED;
positive integral transverse Gram                     PROVED;
nonzero projection to all seven layers at B=5,6      PROVED_FINITE;
canonical A_q,B_q on the full raw coefficient source DOES_NOT_EXIST;
all-B actual-orbit central survival                    OPEN;
full raw/T4 transverse complement                      OPEN;
Gate I / Schanuel                                      OPEN;
Masullo 940-page material                    EXCLUDED_FALSE_PROOF.
```

Run

```powershell
python computations/check_t2_actual_postframe_gamma2_transverse_gram.py
```

for the exact corpus-frame, divided-square, kernel, seven-layer and Gram
checks.
