# Actual residual-kernel shell pivots after source transport

Status: exact computation over `F_1000003`.  This note extracts relation
vectors, boundary supports, and source pivot labels from the actual chart
boundary matrices; it does not infer a shell merely from rank differences.
It gives a finite wall-injection certificate through `s=4`.  The complete
Ferrers coordinate formula is verified through distance three.  A uniform
old-row support inequality, and the page-five relation extraction, remain
open.

## 1. Raw level kernels are the wrong objects

Let `A_m` be the final boundary matrix retaining Stirling levels through
`m`.  Its rank differences have the desired sizes, but its raw left kernels
are not nested.  For example, at `s=2`,

\[
 \operatorname {rank}A_0=159,qquad
 \operatorname {rank}A_1=162,                  \tag{1}
\]

whereas applying `A_1` to `ker(A_0^T)` gives four directions, not three.
Thus an arbitrary complement of raw kernels does not represent
`K_2/K_1`.  This is the concrete kernel-rotation obstruction hidden by a
rank-only ledger.

## 2. Canonical source transport

For `B=s^2+3s+1`, define the unit lower-triangular matrix

\[
 (Q_m)_{u+h,u}=b_h(u),\qquad0\le u<B,quad0\le h\le m,quad u+h<B.
                                                               \tag{2}
\]

Right multiplication by

\[
 Q_m^{-1}\otimes I_{\rm chart}                 \tag{3}
\]

changes the truncated source basis

\[
 t^u\sum_{h\le m}b_h(u)t^h
\]

back to the common interior basis `1,t,...,t^(B-1)`.  After (3), the lower
rectangle `P` is identical at every level.  All level dependence is in the
old/current wall block `C_m`.

The actual residual kernel is therefore

\[
 K_m=\{\lambda:\lambda C_m\in\operatorname {row}P\}.             \tag{4}
\]

This is computed as the projection to the boundary coordinates of
`ker([P;C_m]^T)`.  Exact elimination verifies

\[
 K_{m+1}\subset K_m.                              \tag{5}
\]

Consequently `K_m/K_(m+1)` is now an honest quotient, not a comparison of
unrelated nullspace bases.

## 3. Boundary pivot labels

Put

\[
 Q=B+s,qquad n=s-m.                              \tag{6}
\]

For distances `n<=3`, projection of the shell to the following coordinates
is an isomorphism:

\[
 \tau_{n,j}=(Q-j,n+2-j),\qquad0\le j<n,          \tag{7}
\]

\[
 \eta_{n,j}=(Q-(n-1)-j,2+j),qquad
 0\le j<\left\lceil{n\over2}\right\rceil.       \tag{8}
\]

Here a pair means `(q,d)`; `q=Q` is current and `q<Q` is an old boundary
layer.  There are

\[
 n+\lceil n/2\rceil=\lceil3n/2\rceil             \tag{9}
\]

distinct labels.  Normalizing on these coordinates gives an identity
minor.  Thus (7) is the triangular shell and (8) is the half-slope shell on
the audited pages.

Explicitly:

| distance | boundary coordinate chart |
|---:|:---|
| 1 | `(Q,3)`, `(Q,2)` |
| 2 | `(Q,4)`, `(Q-1,3)`, `(Q-1,2)` |
| 3 | `(Q,5)`, `(Q-1,4)`, `(Q-2,3)`, `(Q-2,2)`, `(Q-3,3)` |

The low-page exception `s=1,m=0` retains only `(Q,2)` and has shell rank
one, as in Note 1076.

At distance four, ordinary row-first RREF gives

\[
 (Q-4,3),(Q-3,2),(Q-2,4),(Q-2,5),(Q-1,5),(Q,6). \tag{10}
\]

These are six distinct wall coordinates and certify the correct shell
dimension, but the RREF has exchanged one expected triangular coordinate.
Therefore (7)--(8) is not claimed as an all-distance theorem from this
calculation alone.

## 4. Source pivots and cross-`v` uniqueness

For a boundary relation `lambda`, solve

\[
 \mu P=-\lambda C_m                               \tag{11}
\]

and evaluate its lifted relation `(mu,lambda)` on level `m+1`.  RREF of
these images gives source labels `(u,a,r,v)`.  In every audited shell the
labels are pairwise distinct.  For `s>=2`, the stable lists through distance
four are

| `n` | source pivot labels `(u,a,r,v)` |
|---:|:---|
| 1 | `(1,2,0,0)`, `(1,1,0,0)` |
| 2 | `(1,2,0,0)`, `(1,1,0,0)`, `(1,1,0,1)` |
| 3 | `(1,3,0,0)`, `(1,2,0,0)`, `(1,1,0,0)`, `(1,1,0,1)`, `(1,0,0,1)` |
| 4 | `(1,3,0,0)`, `(1,2,0,0)`, `(1,1,0,0)`, `(1,1,0,1)`, `(1,0,0,1)`, `(1,1,0,2)` |

Thus no two displayed outer-shell directions acquire the same cross-`v`
leading label.  Notice that these are RREF pivots after the source transport
(3); their small `u` value is a normalized coordinate and should not be
misread as the physical location of the finite wall.

## 5. Finite consequence for `WI`

The calculation performs the old-lower quotient before choosing shell
coordinates.  Full rank of the shell coordinate projection therefore says
that no combination of old lower rows cancels the selected wall classes on
the audited page.  In this precise finite sense it verifies `WI(s,n)` for
the extracted shells.

It does not prove the all-page sentence

\[
 \text{old-row reductions never enter the selected wall pivots}. \tag{12}
\]

For that, one still needs a support inequality showing that every old-row
leading term lies strictly before the chosen `tau/eta` coordinate in the
wall term order.  The page-five case is especially important: a naive
continuation of (8) can reach `q<B`, so the formula must be derived from the
`Q,P,rho` wall order rather than extrapolated from four pages.

## 6. Verification

Run

```text
python tools/check-residual-kernel-shell-labels.py 1 2 3
```

Page four is exact but substantially slower:

```text
python tools/check-residual-kernel-shell-labels.py 4
```

The checker constructs the actual matrices, applies (3), computes (4),
verifies nesting (5), extracts quotient bases, tests the Ferrers coordinate
minor, lifts every relation by (11), and reports both boundary and source
pivot labels.
