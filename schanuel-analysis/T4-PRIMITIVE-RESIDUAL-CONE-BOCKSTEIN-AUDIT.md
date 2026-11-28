# T4 primitive residual cone: Smith, Fitting and Bockstein audit

Date: 2026-11-28

## 0. Verdict

After the fixed conormal scalar `g_x` is removed on the same adelic
determinant line, the residual production map is

```text
P_(q,X)=Phi_q X.                                      (0.1)
```

There are three sharply different statements.

1. For the full production window `X=I`, the primitive residual torsion is
   uniformly bounded: it is zero at every odd prime and is one copy of
   `Z/2` at `p=2`.
2. For an arbitrary primitive integral `r`-plane `X`, no bound depending
   only on `q,r,p` is possible.  Already at `q=1,r=1`, primitive columns can
   have residual Smith exponent any prescribed integer `n`.
3. The actual Roy-selected/adaptive packet has not yet been emitted as a
   based integral matrix `X_N` in the T4 source.  Consequently neither the
   positive full-window theorem nor the arbitrary-plane counterexample
   decides its residual depth.

The requested contracting homotopy is also now classified.  On the torsion
support of (0.1), a homotopy

```text
d h+h d=p^d id                                      (0.2)
```

exists if and only if `d` is at least the largest residual Smith exponent.
Thus constructing (0.2) with bounded `d` is exactly equivalent to proving
the missing bounded-depth theorem; it is not an independent shortcut.

```text
FULL_WINDOW_ODD_PRIME_RESIDUAL_LENGTH:              0
FULL_WINDOW_2_PRIMARY_RESIDUAL_LENGTH:              1
FULL_WINDOW_2_PRIMARY_DEPTH:                        1
ARBITRARY_PRIMITIVE_R_PLANE_UNIFORM_DEPTH:          FALSE
EXPLICIT_Q1_R1_DEPTH_N_FAMILY:                      PROVED
EXPLICIT_Q1_ALL_MOD_P_RANKS_DEPTH_N_FAMILY:         CHECKED
CONTRACTING_HOMOTOPY_IFF_MAX_SMITH_AT_MOST_D:       PROVED
ACTUAL_ROY_SELECTED_SOURCE_MATRIX_X_N:              ABSENT
ACTUAL_ROY_SELECTED_RESIDUAL_DEPTH:                 OPEN
SCHANUEL_PROVED:                                    FALSE
```

## 1. The correct primitive residual cone

Fix a prime `p`.  Let

```text
E_X=Z_p^r,
Lambda_X=(im_Qp(P_(q,X))) intersect Z_p^(4q+8),
A_X:E_X -> Lambda_X.                                 (1.1)
```

Assume `P_(q,X)` has rational column rank `r`.  Both modules in (1.1) have
rank `r`, and the Smith form is

```text
A_X ~ diag(p^a_1,...,p^a_r),
0<=a_1<=...<=a_r.                                   (1.2)
```

This saturation is essential.  The unreduced complex
`[E_X -> Z_p^(4q+8)]` has free cokernel, so no power of `p` can make its
identity null-homotopic.  A torsion contracting homotopy is meaningful only
after replacing the target by `Lambda_X`, or after splitting off the free
cokernel by a declared based decomposition.

The complete local invariants are then

```text
length coker(A_X)       =sum_i a_i,
torsion exponent        =p^(a_r),
b_j                     =#{i:a_i>=j},
length                   =sum_(j>=1) b_j,             (1.3)
v_p(Fitt_k coker(A_X))  =sum_(i=1)^(r-k) a_i.
```

Here `0<=k<r`; `b_j` is the `j`th Bockstein-layer dimension.  Formula
(1.3) distinguishes the two quantities that were previously conflated:
bounded depth controls `a_r`, while bounded length controls `sum_i a_i`.

## 2. Contracting-homotopy classification

Write the two-term differential in Smith coordinates as `D=diag(p^a_i)`.
A degree-one homotopy is a matrix `H:Lambda_X->E_X`, and (0.2) becomes

```text
D H=p^d I,       H D=p^d I.                          (2.1)
```

Over `Q_p`, (2.1) forces

```text
H=p^d D^(-1)=diag(p^(d-a_i)).                        (2.2)
```

It is integral exactly when `d>=a_r`.  Conjugating by the two Smith bases
proves the coordinate-free statement:

**Residual homotopy theorem.**  The primitive residual cone admits
`dh+hd=p^d id` if and only if `p^d` annihilates its torsion cokernel, if and
only if the largest local Smith exponent is at most `d`.

For a non-diagonal matrix this gives the explicit candidate
`H=p^d A_X^(-1)` in rational bases.  Proving its integrality is precisely
the Smith-depth problem.  Hence prismatic, Nygaard or Bockstein language can
help only if it supplies an independent slope/transversality theorem that
bounds `a_r`.

## 3. Full production window

For the literal parameters

```text
modes=2, Euler orders=3, ordinary order=1, colours=1,
```

the all-`q` production theorem gives

```text
shape(Phi_q)=(4q+8) x (6q+6),
rank(Phi_q)=4q+6,
SNF_nonzero(Phi_q)=1^(4q+5),2.                       (3.1)
```

Taking `X=I` and saturating the rational image, (3.1) yields

```text
p odd: (a_i)=(0,...,0),       length=depth=0;
p=2:   (a_i)=(0,...,0,1),     length=depth=1.         (3.2)
```

Thus division by `g_x` really does leave a uniformly controlled primitive
cone on the **full** production window.  This fact does not descend
automatically to a selected source subspace: projection of a primitive
lattice through a map with kernel need not remain primitive.

## 4. Exact arbitrary-plane obstruction

At `q=1`, use source order

```text
(0,0,0),(0,0,1),(0,0,2),(0,1,0),(0,1,1),(0,1,2),
(1,0,0),(1,0,1),(1,0,2),(1,1,0),(1,1,1),(1,1,2).
```

The vector

```text
k=(-1,2,1,1,-2,0,0,0,0,0,-1,1)                    (4.1)
```

is a primitive integral element of `ker Phi_1`.  Let `e_0` be the first
coordinate vector.  The column `Phi_1 e_0` is primitive, since it contains
an entry equal to one.  For every prime `p` and every `n>=1`, put

```text
x_(p,n)=k+p^n e_0.                                   (4.2)
```

The last coordinate of (4.2) is one, so `X=[x_(p,n)]` is a primitive
rank-one source plane.  Nevertheless

```text
Phi_1 x_(p,n)=p^n Phi_1 e_0.                         (4.3)
```

Therefore its primitive residual Smith list is exactly `[p^n]`, its
Fitting valuation and length are `n`, every layer `b_1,...,b_n` has
dimension one, and the least contracting exponent is `d=n`.

This is not caused by the removed conormal scalar.  It is high-order
`p`-adic tangency of the selected plane to `ker Phi_1`.

The same construction extends locally to every

```text
1<=r<=rank_Fp(Phi_q).                                (4.4)
```

Choose `y_1,...,y_r` whose production images are independent modulo `p`, a
primitive kernel vector `k` complementary to `y_2,...,y_r`, and use

```text
k+p^n y_1, y_2,...,y_r.                              (4.5)
```

The source plane is primitive, while the residual exponent list is
`(0,...,0,n)`.  The checker realizes (4.5) explicitly at `q=1` for every
rank up to `rank_Fp(Phi_1)`, for `p=2,3,5`.  The rank bounds are respectively
`9,10,10`.

## 5. Source/kernel projection is the real invariant

Over `Z_p`, choose Smith bases for `Phi_q`.  Up to its single intrinsic
2-primary factor, the map is projection from the source onto

```text
source_Qp / ker(Phi_q).                              (5.1)
```

At every odd prime all nonzero Smith factors of `Phi_q` are units.
Consequently the residual exponents of `Phi_q X` are exactly the Smith
exponents of the projection

```text
X(Z_p^r) -> source_Zp/(ker Phi_q)_Zp.                (5.2)
```

At `p=2`, the unique intrinsic exponent one must additionally be retained;
it can change at most one elementary direction by one, but it does not
bound the contact exponents of (5.2).

This identifies the missing theorem without derived terminology:

```text
RoyKernelTransversality:
  the actual Roy-selected lattice X_N has projection (5.2)
  with max Smith exponent o(the available height margin),
  and preferably bounded total Bockstein length,
  uniformly for every prime charged in the determinant ledger.     (5.3)
```

Primitivity of `X_N` in the ambient source is insufficient, as (4.2)
proves.  A full-rank reduction `Phi_q X_N mod p` is sufficient at that prime
and forces all residual exponents to vanish, but such simultaneous modular
transversality has not been proved for Roy's short lattice.

## 6. Full window, coordinate/adaptive packets and actual Roy selection

The logical boundary is:

| packet | proved residual statement |
|---|---|
| full `X=I` | odd depth `0`, dyadic depth `1` |
| coordinate columns with `rank(Phi_q X mod p)=r` | local depth and length `0` |
| arbitrary primitive `r`-plane | depth unbounded, even at fixed `q=1,r=1` |
| row-adaptive minor of `Phi_q X` | bounded only if that same row minor is a `p`-unit; analytic nonvanishing alone does not imply this |
| actual Roy-selected short plane | not computable from the current corpus; `X_N` is not emitted |

The absence in the last row is a type issue, not a request for a larger
finite scan.  The current selected-Roy/T4 bridge audit records that the
coefficient-functorial tensor `T_N`, its contraction `M_N(p_N)`, and the
pre-exterior source map `alpha_N` are missing.  Until one of these supplies
the literal columns of `X_N`, there is no actual matrix on which a Smith or
Bockstein calculation can be performed.

Adaptive row selection also cannot repair (4.3): every row of
`Phi_1 x_(p,n)` is divisible by `p^n`.  It can avoid extra row-index loss
when a unit minor exists, but it cannot remove source/kernel contact already
present in the whole image.

## 7. Consequence for the active proof route

The fixed scalar `g_x^r` may still be cancelled adelically by the
`SameObjectArakelovSaturationIdentity`.  What remains is not automatically
bounded, but it has been reduced to the single geometric quantity (5.2).

The next useful construction is therefore not a formal homotopy ansatz.
It is a Roy-short-space compiler carrying one of the following certificates:

1. a `p`-unit projected minor for every charged prime;
2. a uniform bound on the Smith exponents of (5.2), with its determinant
   cost included at infinity;
3. a filtered paired initial minor whose leading source pivots are visibly
   transverse both to the T4 boundary map and to `ker Phi_q`.

Only after such a certificate is present does (2.2) turn it mechanically
into the desired contracting homotopy.

## 8. Reproduction

Run:

```powershell
python computations/check_t4_primitive_residual_cone_bockstein.py
```

The checker uses only small exact matrices.  It verifies (3.1) on bounded
windows, the explicit kernel vector (4.1), the depth-`n` family (4.2), the
rank-`r` extensions at `p=2,3,5`, the Fitting/Bockstein identities, and the
minimal contracting exponent in Smith coordinates.
