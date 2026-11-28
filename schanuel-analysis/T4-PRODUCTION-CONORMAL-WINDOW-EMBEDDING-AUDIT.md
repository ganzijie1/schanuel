# T4 actual production-window embedding of the conormal return

Date: 2026-11-25

## 1. Verdict

The principal non-tangent conormal cell for

```text
p=(A-Y),                 delta=partial_Y+A partial_A
```

admits a literal embedding into one genuine finite Roy production packet.
Unlike the earlier toy rectangles, this packet uses the actual
coefficient-Toeplitz labels

```text
source: (s,m,k)       multiplier degree, orbit mode, Euler/Roy jet;
target: (t,j,r)       output degree, colour, ordinary jet.             (1.1)
```

and the exact `Phi_q` entries from the relation-free T2--T4 Spencer bridge.
For the adjacent multiplier windows `q=1` and `q=2`, every common production
column, and every one of its three conormal-role columns, is literally equal
in a single global target basis.

There is also a precise negative result.  The newly added top multiplier
layer is **not** forward closed.  The actual Spencer arrow

```text
(s,m,k) -> (s-1,m,k-1),       coefficient -ks                         (1.2)
```

returns from the new layer to the old window.  Hence the toy statement
"common labels cancel" cannot by itself be substituted for production
`SL-4/SL-5`.  Taking the diagonal forward collar repairs this finite packet;
its return coefficients have height at most `(q+1)(K-1)`.  This is a local
polynomial cost, not a determinant multiplied by the number of bulk cells.

This is one actual principal production packet.  It is not an arbitrary
prime, multiaxis, multigenerator-syzygy, all-window, or Gate G/I theorem.

## 2. The actual production matrix

For ordinary derivative cutoff `R`, colour cutoff `B`, orbit mode `m`, and
Euler jet `k`, set `u=t-s`.  The matrix used here is

```text
Phi[(t,j,r),(s,m,k)]
 =2^(mj) binom(r,u) m^u (k)_(r-u) j^(k-r+u),          (2.1)
```

on `0<=u<=r` and `r-u<=k`, and zero otherwise.  Formula (2.1) is exactly the
matrix proved in `T2-T4-RELATION-FREE-SPENCER-BRIDGE.md`; it is not a toy
incidence matrix with production names attached.

The minimal checked packet is

```text
q_left=1, q_right=2,       0<=m<2, 0<=k<3,
0<=j<=1, 0<=r<=1,          0<=t<=3.                  (2.2)
```

Thus

```text
Phi_left  : Z^12 -> Z^16,
Phi_right : Z^18 -> Z^16.                            (2.3)
```

For example the column with all nontrivial labels `(s,m,k)=(1,1,2)` is

```text
(t,j,r)=(1,1,0) : 2,
(t,j,r)=(1,1,1) : 4,
(t,j,r)=(2,1,1) : 2,                                (2.4)
```

and is zero on the other thirteen target labels.  This displays multiplier
shift, mode, colour, Euler jet, and ordinary jet in one column.

Because (2.1) depends only on the global labels, not on the window in which
they are listed, the twelve columns with `s<=1` in (2.3) agree entry by entry.
The extra row range needed by `q_right` causes no problem: a column with
`s<=1` and `r<=1` is automatically zero for `t=3`.

## 3. Tensoring the genuine conormal cell

Keep the relation multiplier/jet label `(n,h)` independent from the
production label `(s,m,k)`.  This distinction is essential: `s` is a Rees
multiplier degree and is not silently identified with the exponent of `Y`.
For one fixed relation cell retain the three ambient polynomials

```text
R_(n,h)=delta^h(Y^n(A-Y)),
S_(n,h)=(A-Y)delta^h(Y^n),
C_(n,h)=sum_(a<h) binom(h,a)delta^a(Y^n)delta^(h-a)(A-Y),
R_(n,h)-S_(n,h)-C_(n,h)=0.                           (3.1)
```

The actual decorated block has columns

```text
Phi_(s,m,k) tensor (R_(n,h), -S_(n,h), -C_(n,h)).    (3.2)
```

The checker fixes `(n,h)=(2,2)`, for which all three roles are nonzero:

```text
R=AY^2+4AY+2A-6Y,
S=2A-2Y,
C=AY^2+4AY-4Y.                                      (3.3)
```

In the common four-monomial basis of `Z[Y,A]`, (3.2) gives matrices

```text
M_left  : Z^36 -> Z^64,
M_right : Z^54 -> Z^64.                              (3.4)
```

The checker verifies the cone identity for every cell and literal equality
of all 36 common role-labelled columns.  For (2.4),

```text
||Phi_(1,1,2)||_1=8,
||C_(2,2)||_1=9,
||Phi_(1,1,2) tensor C_(2,2)||_1=8*9=72.             (3.5)
```

More generally the checker verifies column by column the exact product
identity

```text
||Phi_(s,m,k) tensor C_(n,h)||_1
 =||Phi_(s,m,k)||_1 ||C_(n,h)||_1.                   (3.6)
```

Thus the conormal return adds its local polynomial coefficient height to
the already charged production-column height; it does not multiply that
height by the number of cells.

## 4. Forward closure and the returned face

Let `E_0` be only the six new production cells with `s=2`.  It is not a
subcomplex.  For each of the two modes, (1.2) contains

```text
(2,m,1) -> (1,m,0) with coefficient -2,
(2,m,2) -> (1,m,1) with coefficient -4.              (4.1)
```

Consequently the exact returned-face matrix from the new layer to the old
window has shape `12 x 6` and its four nonzero entries are

```text
-2, -4, -2, -4.                                     (4.2)
```

This explicitly falsifies forward closure of the naive new-layer endpoint.
Iterating (1.2) gives the smallest forward-closed collar.  In (2.2) it has
12 of the 18 cells: per mode it contains

```text
(2,m,0),(2,m,1),(2,m,2),
(1,m,0),(1,m,1),(0,m,0).                             (4.3)
```

Six common cells survive outside that collar.  Their production and
conormal columns remain literally identical and may be cancelled as based
common bulk.  For general adjacent cutoffs `q,q+1` with `0<=k<K`, every
first returned coefficient satisfies

```text
|ks| <= (q+1)(K-1).                                  (4.4)
```

The full diagonal collar has depth at most `K-1`; its coefficients and
support are exactly those already covered by the labelled-contraction
polynomial stencil.  Equation (4.4) verifies returned-face height for this
production embedding.  It does not verify the unspecified arbitrary-prime
resolution lift beyond the principal conormal factor.

## 5. Gate consequence

This audit advances the Gate G/I interface in three precise ways:

1. `SL-4` literal identity is now checked on one actual mode--colour
   production packet, including the principal conormal role labels.
2. The naive endpoint consisting only of the changed window layer is
   disproved; production `SL-5` must use its forward Spencer collar.
3. The first returned matrix and its height are explicit, so this part of
   the augmented extension block has no hidden Hilbert-rank determinant.

The remaining obstruction is no longer visible in this principal finite
packet.  It is the compatibility of the same construction with arbitrary
relation-prime Schreyer syzygies, all four faces, the actual evaluation
augmentation and cyclic consumer, and the T2 metric on one common full
parameter object.  Gate G and Gate I therefore remain open.

## 6. Exact checker

Run

```text
python computations/t4_production_conormal_window_embedding.py
```

The output records both
`common_bulk_literal_identity=True` and
`new_layer_forward_closed=False`, so a passing run cannot silently turn the
production result back into the earlier toy-window claim.
