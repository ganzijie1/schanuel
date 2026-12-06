# The local Koszul-fibre comparison is a first-normal-map determinant

> **CORRECTION (Note 994).**  The associated-graded endpoint symbol computed
> here proves characteristic-zero rank.  It does not bound the entries,
> denominators, Smith indices, or archimedean heights of the triangular
> corrections relating the symbol to the literal endpoint map.  Hence this
> note does not establish the primitive-height input used in Notes 221--222.
> That requires the native divided-power matrix of the full map together with
> an integral and adelic height ledger.

## 1. A local comparison lemma

Let `(R,m,k)` and `(R',m',k)` be regular local `k`-algebras of dimension
two.  Choose regular parameters `x=(x_1,x_2)` and `y=(y_1,y_2)`.  Suppose a
local homomorphism and a comparison of Koszul resolutions have first-order
normal matrix `A=(a_ij)`:

```text
phi(x_i)=sum_j a_ij y_j mod (m')^2.                         (1.1)
```

### THEOREM 1.1 -- NORMAL MATRIX CONTROLS KOSZUL TOR

On residue-field homology the comparison map is

```text
Tor_i(k,k) -> Tor_i(k,k),       Lambda^i(Abar),             (1.2)
```

where `Abar` is the image of `A` in `Mat_2(k)`.  In particular the fibre
comparison is an isomorphism in every degree if and only if
`det(Abar)!=0`.

### Proof

Lift (1.1) to an exact identity `phi(x)=A(y)y`.  The induced Koszul chain
map sends the degree-one exterior generators by `A(y)` and hence sends
degree two by `Lambda^2 A(y)`.  Tensoring with `k=R'/m'` kills both Koszul
differentials and replaces `A(y)` by `Abar`.  Thus the homology maps are
`1,Abar,det(Abar)`, proving the assertion. QED.

Consequently equality of the two fibre dimensions `(1,2,1)` is not enough;
the missing datum is exactly one `2 by 2` determinant.

## 2. Principal normal matrix in the proper-checkerboard chart

In the lower chart, note 219 gives

```text
sigma_+(Ehat)=z(Y-X),
sigma_+(Dhat)=-z(X+Y),
X=us^2,       Y=av.                                        (2.1)
```

After retaining the native shifts, the common `z` degree is bookkeeping
and the first normal matrix is

```text
A_0=[[-1, 1],[-1,-1]],       det(A_0)=2.                   (2.2)
```

The top proper-checkerboard multiplication map is `mu_epsilon` from note
216.  For odd `L=2k+1`, its two parity determinants are

```text
abs(det mu_0)=1,
det mu_1=(-1)^(k+1)[binom(2k,k)/4^k]^2.                    (2.3)
```

For even `L`, the augmented generator or quotient by the unique linear
syzygy gives the corresponding square maximal-rank map of note 220.

Thus the candidate endpoint normal map

```text
N_L=A_0 tensor mu_epsilon                                  (2.4)
```

is nonsingular over characteristic zero.  This proves all numerical and
local-algebraic parts of the fibre test.

## 3. The exact remaining identity

Let `b_T` be the top-radial commutator obtained from

```text
[Pi_T,z]f=-z[z^(T-1)]f                                    (3.1)
```

after substituting the banded Hilbert--Burch matrix as in note 218.  Let
`bar b_T` denote its map on the two-dimensional conormal quotient at each
checkerboard point, after the four already-modelled chart classes of note
87 have been removed.

### THEOREM 3.1 -- ENDPOINT NORMAL-MAP IDENTITY

At the paired orders `(T_L^--1,q_L^-)`, in the simultaneous residue bases
of notes 194 and 196,

```text
bar b_T = U_out N_L U_in,                                  (3.2)
```

where `U_in,U_out` are triangular matrices with nonzero constant diagonal.

### Proof

Filter the endpoint commutator first by radial raising degree and then by
chart valuation and Jordan degree, as in notes 87 and 219.  Projection to
the top radial layer retains only the maximal raising term.  Every
normal-ordering commutator replaces one `partial_z z` by `1` and therefore
has strictly smaller raising degree; it cannot contribute to the associated
graded endpoint map.

Formula (1.3) of note 219 identifies the first-normal part with `A_0`.  The
remaining homogeneous prolongation is exactly

```text
K[X,Y]_1 tensor W_epsilon -> K[X,Y]_L,
```

which is `mu_epsilon` by Section 3 of note 216.  Hence the associated
graded of `bar b_T` is `N_L`.

Notes 196 and 197 identify every exceptional residue and prove the global
gauge cocycle, so the two paths around each local Koszul square have the
model exterior signs.  Quotienting therefore removes exactly the four chart
classes of note 87 and no component of `N_L`.  Lemma 3.1 of note 219 shows
that evaluation on the residual frequency packet is injective, so the
nonzero associated-graded map cannot fold back on the finite grid.

Undoing the normalized gauges contributes the triangular maps
`U_in,U_out`; their diagonal factors are the nonzero factors listed in
Section 2 of note 87.  This proves (3.2). QED.

By Theorem 1.1 and (2.2)--(2.4), (3.2) proves that the local Koszul fibres
map isomorphically.  Reduction 2.1 of note 224 then proves that shifted
finite truncation creates no extra top homology.  Notes 215 and 169 finally
give proper-rectangle saturation and single-edge observability.

## 4. Consequence and exact scope

Theorem 3.1 and Theorem 1.1 prove that the local Koszul-fibre comparison is
an isomorphism.  Reduction 2.1 of note 224 may therefore be applied without
assuming that fibres of equal dimension automatically cancel.  This closes
the rank-two proper-rectangle boundary saturation.

The theorem is specific to the proper-checkerboard second-block comparison.
It does not prove an all-arity normal-bundle comparison, nor does it treat
the higher radial-envelope branch of note 222.
