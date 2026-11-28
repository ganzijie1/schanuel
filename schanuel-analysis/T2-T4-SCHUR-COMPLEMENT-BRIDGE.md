# T2--T4 Schur-complement bridge for the rank-one certificate

Date: 2026-11-25

## 1. Exact adjacent identity

Let

```text
A=[B;c] in Z^(r x n),
rank_Q(A)=r,          rank_Q(B)=r-1,
e=(0,...,0,1)^T in R^r.
```

Write `Delta_r(A)` and `Delta_(r-1)(B)` for the gcds of the maximal minors.
Let `L_A=Row_Q(A) intersect Z^n` and `L_B=Row_Q(B) intersect Z^n`.  Put

```text
d=dist(c,Row_R(B)).
```

The Gram Schur complement gives

```text
det(A A^T)=det(B B^T)d^2.                            (1)
```

The unique minimum-norm solution of `Ax=e` is

```text
x_min=A^T(A A^T)^(-1)e,
||x_min||_2^2=e^T(A A^T)^(-1)e=d^(-2).              (2)
```

Since

```text
covol(L_A)=sqrt(det(A A^T))/Delta_r(A),
covol(L_B)=sqrt(det(B B^T))/Delta_(r-1)(B),
```

(1)--(2) imply the exact identity

```text
covol(L_B)/covol(L_A)
 = [Delta_r(A)/Delta_(r-1)(B)] ||x_min||_2
 = [Delta_r(A)/Delta_(r-1)(B)]
   sqrt(e^T(A A^T)^(-1)e).                           (3)
```

Equivalently,

```text
||pl_prim(B)||_2/||pl_prim(A)||_2
 = finite-content-ratio * sqrt(T2 leverage).          (4)
```

This is an equality, not a Hadamard estimate.  It contains no factor
proportional to `r`, the boundary rank, or the Hilbert function.

## 2. Consequence for the present ledgers

Suppose the adjacent endpoint presentation satisfies

```text
Delta_r(A)/Delta_(r-1)(B) <= D_fin                  (5)
```

and T2 proves

```text
log(e^T(A A^T)^(-1)e) <= H_arch.                    (6)
```

Then (3) gives directly

```text
log covol(Q_certificate)
 <= log D_fin + H_arch/2.                            (7)
```

For the current construction, the intended substitutions are

```text
D_fin
 = A! (B!)^2 * g_a * b! * D_fixed * D_p^L_p,

H_arch
 = O(A log(A+2)+A log(B+2)+B^2 log(B+2)+L^2).
```

Both sides are subcritical in the Roy window already recorded in
`RH-TENSOR-SCHANUEL-INTEGRATION-2026-11-25.md`.  Thus no additional
archimedean determinant theorem is needed *after* the endpoint matrix has
been identified with the T2 system in the same metric.

## 3. The actual remaining theorem is an isometric endpoint identification

The common-bulk Čech--Koszul--Rees cancellation produces a based boundary
complex, while T2 is stated for the structured map `Phi_q` in its balanced
falling-factorial metric.  Formula (3) closes T4 only if one proves a
commutative identification

```text
T4 endpoint quotient  --based chain equivalence-->  [B;c]
                                              |
                                              v
                                  T2 target row in Phi_q
```

with all of the following properties:

1. the certificate row `c` maps to the same coordinate vector `e` used by
   the T2 minimum-norm problem;
2. the common bulk cancellation is unimodular at every finite place;
3. at infinity, the induced source and target basis changes are isometries,
   or their condition numbers have a separately proved subcritical bound;
4. the four faces, constant row, relation cells and Euler cells are exactly
   the endpoint rows retained in `Phi_q`, with no hidden duplicate copy;
5. adding the remaining Roy columns uses certificate-quotient monotonicity
   and therefore cannot worsen (7).

An arbitrary unimodular matrix is not harmless at infinity.  Its determinant
is one, but its operator norm may be large.  Hence the integral common-
quotient theorem alone does not prove item 3.  Conversely, once items 1--5
are established, a separate determinant of all boundary rows would double
count the metric cost already present in `H_arch`.

`T2-T4-ENDPOINT-IDENTIFICATION.md` expands these five acceptance conditions
into the required `Theta_X,Theta_Y` chain square and eight cell-, lattice-,
quotient-, relation- and metric-level obligations.  In particular, the
known power/falling, Spencer and mixed/Euler transformations are integral
but not Euclidean isometries; the falling evaluation and ordinary/divided
jet comparisons also carry nontrivial factorial Smith factors.  Matching
those factors does not by itself construct the chain identification.

## 4. Proof of the linear-algebra identity

Let `P_B` be the orthogonal projection onto `Row_R(B)`.  Decompose

```text
c=P_B c+c_perp,       ||c_perp||=d.
```

Applying determinant-preserving row elimination to the Gram matrix gives
(1).  Any solution of `Ax=e` satisfies `Bx=0` and `<c,x>=1`, hence

```text
1=<c_perp,x> <= d ||x||.
```

Equality is attained by `x=c_perp/d^2`, proving (2).  Dividing the raw row
covolumes by their saturation indices gives (3), and the primitive Plücker
formula gives (4).

## 5. Status

The Schur-complement/primitive-Plücker identity (3)--(4) is closed elementary
linear algebra and exactly matches the already separate finite and metric
ledgers.  The endpoint isometric identification in Section 3 is open.  It is
specified minimally, with its remaining concrete maps, in
`T2-T4-ENDPOINT-IDENTIFICATION.md`.  It is the smallest T2--T4 interface
theorem needed before inserting the bound into Roy's product-formula
contradiction.
