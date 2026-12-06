# The canonical observed edge is not a Jacobi-invariant band

## 1. The only canonical one-sided candidate

Use the rectangular source of notes 150--152,

```text
A_L=span{U^i V^j exp(cX+dY):0<=i,j<=L, 0<=c,d<=2L},
K_Q=ker A_<Q.
```

Choose the square side `i=L` and let

```text
rho_L:K_Q -> E_sq
```

be coordinate restriction, where `E_sq` has basis

```text
e_(r,c,d)=U^L V^r exp(cX+dY),       0<=r<=L.                (1.1)
```

The corresponding coordinate edge of the triangular amplitude model has
basis

```text
g_(r,c,d)=U^(L-r)(UV-1)^r exp(cX+dY).                       (1.2)
```

Indeed (1.2) is note 150, formula (1.4), for `e=L-r`.  Expanding it gives

```text
g_(r,c,d)
 =sum_(s=0)^r (-1)^(r-s) binom(r,s)
   U^(L-r+s)V^s exp(cX+dY).                                 (1.3)
```

Its unique term on the square side `i=L` is `e_(r,c,d)`, with coefficient
one.  Consequently top-side projection

```text
theta:E_triangle -> E_sq,       theta(g_(r,c,d))=e_(r,c,d) (1.4)
```

is an integral isomorphism.  It preserves the endpoint `r=0`.  Thus the
canonical candidate for the missing map in notes 169 and 221 is

```text
Phi_can=theta^(-1) rho_L:K_Q -> E_triangle.                  (1.5)
```

It is injective whenever missing-edge saturation holds.

## 2. Transport of the edge Jacobi operator

After radial substitution, (1.2) has amplitude polynomial

```text
B_r(t)=(1+t)^(L-r)(2+t)^r
```

up to the common monomial factors recorded in note 146.  Note 147 proves

```text
J_L B_r=r B_r.                                               (2.1)
```

Therefore the transport of `J_L` through (1.4) is the completely explicit
integral operator

```text
D e_(r,c,d)=r e_(r,c,d).                                    (2.2)
```

For (1.5) to identify the observed terminal kernel with any Jacobi primary
band, the necessary condition is

```text
D rho_L(K_Q) subset rho_L(K_Q).                              (2.3)
```

## 3. Exact failure on the actual terminal matrices

The checker

```text
tools/check-actual-edge-jacobi-invariance.py
```

builds the actual selected-row matrices used in notes 166 and 169 over
`Q`, computes their exact rational nullspaces, restricts them to `i=L`,
and compares

```text
rank rho_L(K_Q)
```

with

```text
rank(rho_L(K_Q)+D rho_L(K_Q)).                               (3.1)
```

It obtains

```text
L   Q_L   dim K_Q   rank rho   rank(rho+D rho)   leakage
1    5       9          9             11             2
2   14      17         17             34            17
3   27      23         23             46            23.     (3.2)
```

In particular (2.3) fails in every tested degree and fails maximally for
`L=2,3`.  These are exact rational ranks, so this is an algebraic
obstruction rather than a numerical-conditioning or bad-reduction
phenomenon.  A separate modular computation gives maximal leakage also for
`L=4`; it is evidence but is not needed for Theorem 3.1.  The reflected
square side `i=0` gives the same ranks.

### THEOREM 3.1 -- NO RAW ONE-SIDED JACOBI INTERTWINER

The canonical integral map (1.5) is not a `J_L` intertwiner and its image
is not a Jacobi primary band, already for `L=1,2,3`.

### Proof

Equations (1.3)--(2.2) identify the transported edge operator with `D`.
The strict rank increases in (3.2) say exactly that `D rho_L(K_Q)` is not
contained in `rho_L(K_Q)`.  Hence the image of (1.5) is not invariant and
cannot be a primary band. QED.

This strengthens the general warning in note 166: leakage persists even
after the single-edge injection and after using the exact amplitude-edge
projection associated with notes 146--150.

## 4. What a corrected map must contain

Single-edge observability is therefore insufficient.  A corrected
intertwiner cannot be a restriction map followed only by the triangular
amplitude and Bernstein gauges.  It must retain boundary-chain states and
an explicit homotopy correction.

Let `C_actual` be the actual filtered rectangle/Koszul coefficient complex,
`d` its differential, and `D_tilde` the lift of the edge operator before
passing to homology.  The missing computable identity is a global integral
matrix `H_L` satisfying

```text
[d,D_tilde]=d H_L+H_L d                                    (4.1)
```

with the following extra properties:

1. `H_L` respects the selected radial cutoff and terminal quota;
2. on the two coordinate conormal quotients its leading matrix is the
   normal map of note 225, with the actual gauges rather than only its
   associated graded;
3. after quotienting boundaries, the induced edge image is invariant and
   is one consecutive `J_L` primary interval;
4. the first surviving anchor row maps to the `r=0` endpoint moment row;
5. all basis changes are integral after the explicitly listed saturation.

Notes 167--168 compute the local commutator and its unit covariance.
Notes 224--225 prove local fibre invertibility and boundary exactness.  No
note constructs the global `H_L` in (4.1), and the leakage table proves
that it cannot be omitted.

## 5. Consequence for note 221

The interval-support statement in note 221 concerns the model companion
complex after character-projected homology.  The actual object used by the
one-sided reduction is `rho_L(K_Q)`.  Passing between them requires exactly
the homotopy (4.1).  Local interval support, local Koszul signs, and
single-edge injectivity do not supply it.

Thus a viable candidate `Phi_L` has the schematic form

```text
actual terminal homology
  --choose H_L-corrected cycles--> C_actual
  --boundary comparison--> E_triangle
  --Jacobi flag identification--> Jacobi Gram lattice,       (5.1)
```

not the raw map (1.5).  Until (4.1) is produced and checked, the
consecutive-band and anchor-endpoint claims in note 221 remain open.
