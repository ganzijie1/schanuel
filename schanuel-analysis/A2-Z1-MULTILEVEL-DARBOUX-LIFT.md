# A=2, z=1: multilevel lift for the second Darboux factor

Date: 2026-11-26

## 0. Outcome

The residual target in
`A2-Z1-SECOND-DARBOUX-VALUATION-FILTRATION.md` cannot be closed by
proving that its displayed `Phi_d` is invertible in every order.  That
statement is false.  For the legitimate balanced primitive divisor

```text
d=8,  p=17,  ord_p(2)=8,
```

the first even pivot `A_8` is invertible, but

```text
rank(Phi_8 mod 17)=7.                                  (0.1)
```

The next kernel-to-cokernel scalar is `11 mod 17`, so this is not a
counterexample to `det E_16!=0`.  It is an exact certificate that a third
valuation layer is sometimes indispensable.

Odd order has an analogous forced loss.  After pivoting on the unique
size-three polar block for `n=2d+1`, the associated-graded constant Schur
layer on the remaining `2(d-1)` coordinates has two identical block
columns in every order, so its rank is at most `d-1`, never full rank.
Finite checks give equality in the inspected orders.  Its next effective
matrix is usually invertible in those checks, but it again degenerates at
`d=3` and `d=12`; one further lift closes both finite cases.

These results replace two overly strong one-level targets by a correct
multilevel Schur algorithm.  They do not prove termination in all orders.

## 1. Exact low-memory local algebra

Let `p` be a primitive divisor of `2^d-1`, put

```text
e=v_p(2^d-1),  s=p^e,
```

and use the Toeplitz-coordinate matrices `D,H` of the previous report.
The scaled matrices

```text
D0=sD,  H0=sH                                             (1.1)
```

are integral over `Z_p`, and `D0 mod p` is invertible because its residue
blocks are `d P_2` or `d P_3`.  The exact identity

```text
s E_n = [J, H0+D0 H0 D0^(-1)]                            (1.2)
```

therefore computes every required layer inside `Z/p^k Z`.  No rational
inverse of the growing matrix is formed.  To obtain `r` effective layers,
one computes (1.2) modulo `p^(e+r)` and repeatedly applies the following
operation:

```text
M = [[P,Q],[R,S]],  P invertible mod p,
M/P := S-R P^(-1) Q,                                    (1.3)
```

then divides the Schur complement by its proved common power of `p`.
All inversions in (1.3) are of unit matrices over the finite local ring.
Thus the algorithm is exact and uses `O(n^2)` storage.

## 2. Even order: the proposed theorem is false

For `n=2d`, the previous report identifies the constant layer as

```text
M0 = [[A_d,A_d],[B_d,B_d]].                              (2.1)
```

When `A_d` is a unit, exact Schur elimination of its upper-left block
shows that the first effective matrix is equivalent, up to invertible
left and right factors, to the earlier `Phi_d`.  Applying (1.2)--(1.3) at
`(d,p)=(8,17)` gives

```text
det(A_8)=3 mod 17,
rank(Phi_8)=7,
dim ker(Phi_8)=dim coker(Phi_8)=1.                      (2.2)
```

For compatible nonzero right and left null vectors `r,l`, the next
effective scalar is

```text
17^(-1) l^t Phi_8^(lift) r = 11 mod 17.                 (2.3)
```

Consequently `E_16` is nonzero.  In the normalization of (1.2), its even
Schur determinant has valuation `d+1=9`, one more than the generic
two-level value.

There is an earlier exception as well:

```text
d=2, p=3:  A_2 is singular.                             (2.4)
```

Thus neither `A_d invertible for every d` nor `Phi_d invertible for every
balanced primitive divisor` is a valid induction statement.  For the
special generator `2 mod p`, bounded exact scans found `A_d` invertible in
the tested orders `3<=d<=40` except (2.4), and found the second layer full
rank except (2.2).  Those scans are only finite evidence.

An additional caution is structural: if `2 mod p` is replaced by an
arbitrary primitive `d`-th root `q`, even `A_d` can be singular (examples
occur already for `(d,p,q)=(4,13,5)` and `(5,61,9)`).  Hence a proof cannot
silently strengthen the problem to an arbitrary-root Fourier theorem.

## 3. Odd order: two forced half-rank layers

Take `n=2d+1` and order the unique size-three residue class first.  Pivot
on its invertible polar block `F_3`, then divide the residual Schur
complement by `p^e`.  The previous report proves that cross terms through
the size-three block enter one layer later.  Hence its associated-graded
constant layer is obtained by restricting the size-two cross-block formula
(3.3) of that report to the nonzero residue classes.  In the natural order

```text
1,...,d-1, d+1,...,2d-1,
```

it has the all-order shape

```text
[[A_d^o,A_d^o],[B_d^o,B_d^o]].                         (3.1)
```

Thus its rank is at most `d-1` in every order.  Finite checks show that
`A_d^o` is a unit in the orders below, hence the rank there is exactly
`d-1`.  A second Schur pivot and one division by `p` produce a square
effective matrix `U_d` of size `d-1`.

The finite exact ranks are

```text
d              3  4  5  8  12
rank(U_d)       0  3  4  7  10.                         (3.2)
```

Thus `U_d` is a unit at `d=4,5,8`, while two exceptional lifts are:

```text
d=3, p=7:
  U_3=0 mod 7,
  7^(-1)U_3 = [[5,3],[3,3]] mod 7,
  determinant = 6 mod 7;                               (3.3)

d=12, p=13:
  rank(U_12)=10,
  next kernel-to-cokernel scalar = 6 mod 13.            (3.4)
```

Therefore the local certificates prove `E_7!=0` and `E_25!=0`, but more
importantly show that no fixed two-layer odd-order statement is correct.

## 4. What an all-order proof must now establish

The exact remaining theorem is a termination statement for the filtered
Schur process, not invertibility of one preselected layer:

```text
For each balanced primitive divisor, repeated unit-pivot Schur reduction
of s E_n eventually has an invertible effective map.                    (4.1)
```

Three possible all-order certificates remain viable:

1. identify the effective maps as boundary maps of a filtered Fourier or
   confluent complex and prove exactness of its associated graded complex;
2. find a conserved resultant whose first nonzero `p`-adic coefficient is
   one of the successive kernel-to-cokernel determinants;
3. bypass the filtration by proving the original `3n` exponential-
   Vandermonde interpolation matrix is poised over the reals.

Ordinary circulant diagonalization is not presently justified: `Phi_d`
is neither circulant nor Toeplitz in the natural basis, and arbitrary-root
counterexamples rule out the strongest naive Fourier formulation.

## 5. Status

```text
exact local-ring algorithm (1.1)--(1.3)          PROVED;
all-d invertibility of Phi_d                     REFUTED;
even (d,p)=(8,17) third-layer certificate        PROVED;
odd repeated-column shape and rank <= d-1        PROVED;
odd equality rank=d-1 / first pivot               FINITE EVIDENCE;
odd d=3 and d=12 deeper certificates             PROVED FINITE CASES;
all-order termination of the filtration          OPEN;
det E_n != 0 for every n>=3                      OPEN;
PBH controllability/observability                 NOT CLAIMED;
Schanuel                                          NOT CLAIMED.
```

Run

```powershell
python computations/check_a2_z1_multilevel_darboux_lift.py
```

for exact local-ring verification of (2.2)--(2.4), (3.1)--(3.4), and a
bounded regression scan.  The checker explicitly labels the scan as
finite evidence and does not convert it into an all-order theorem.
