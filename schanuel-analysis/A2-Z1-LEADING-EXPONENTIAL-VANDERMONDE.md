# A=2, z=1: the leading exponential-Vandermonde determinant

Date: 2026-11-26

## 0. Outcome

Let `n=B+1`, and order the degree-trimmed leading rows by additive order
`a=0,1,2` and the columns by jet order `k=0,1,2`.  The leading matrix is

```text
(L_n)_((j,a),(m,k)) = 2^(jm) m^a j^k/a!,
0<=j,m<n,  0<=a,k<=2.                                 (0.1)
```

This note gives an exact all-`n` reduction of its determinant from size
`3n` to two size-`n` commutator determinants.  It also identifies the exact
polynomial and interpolation meanings of (0.1).  The first size-`n` factor
is now proved nonzero in every order; the second remains open.

The reduction is useful because invertibility of `L_n` is the only
unproved hypothesis in the constant PBH realization of
`A2-Z1-TRIMMED-BOUNDARY-PBH.md`.

## 1. Interpolation form

Put

```text
V_(j,m)=2^(jm),       J=diag(0,...,n-1),
T=V J V^(-1).
```

Ignoring the nonzero row normalization `1/a!`, the `(a,k)` block of `L_n`
is

```text
J^k V J^a.                                               (1.1)
```

Right multiplication of each of the three column blocks by `V^(-1)`
therefore changes `L_n` into

```text
[ I     J       J^2      ]
[ T     JT      J^2 T    ] .                            (1.2)
[ T^2   JT^2    J^2 T^2  ]
```

This identity is valid for every `n`; it is not inferred from finite data.

There is also a direct Hermite interpretation.  For

```text
H(x,y)=A(x)+y B(x)+y^2 C(x),       deg A,B,C<n,
```

the equation `L_n x=0` says that, for every `j=0,...,n-1`, the polynomial

```text
A(x)+j B(x)+j^2 C(x)
```

has a zero of order at least three at `x=2^j`.  Euler derivatives may be
used in place of ordinary derivatives because the nodes are nonzero and
the change between the first three derivative rows is triangular.

## 2. Exact block reduction

In (1.2), make the block-column operations

```text
col(1) <- col(1)-col(0) J,
col(2) <- col(2)-col(0) J^2.
```

Pivoting on the upper-left identity leaves

```text
S_n = [ [J,T]     [J^2,T]   ] .                         (2.1)
      [ [J,T^2]   [J^2,T^2] ]
```

Write

```text
C=[J,T],       D=[J,T^2]=CT+TC.
```

Then

```text
[J^2,T]=JC+CJ,       [J^2,T^2]=JD+DJ.                  (2.2)
```

If `C` is invertible, the Schur complement of the upper-left block in
(2.1) is

```text
(JD+DJ)-D C^(-1)(JC+CJ)
 = (J D-D C^(-1) J C)
 = [J,D C^(-1)] C.                                     (2.3)
```

Since

```text
D C^(-1)=C T C^(-1)+T,
```

define the Darboux commutator

```text
E_n=[J,T+C T C^(-1)].                                   (2.4)
```

Restoring the three Vandermonde factors and the divided second row gives
the exact factorization

```text
det L_n = 2^(-n) det(V)^3 det(C)^2 det(E_n),            (2.5)
```

whenever `C` is invertible.  Consequently the leading coefficient is
nonzero exactly when the two size-`n` factors `C` and `E_n` are nonzero.

## 3. Structure of the first factor

Let

```text
Pi(X)=product_(r=0)^(n-1)(X-2^r),
z_j=2^j Pi'(2^j),       Z=diag(z_0,...,z_(n-1)).
```

Lagrange differentiation gives

```text
(Z^(-1) C Z)_(i,j)=(i-j)/(2^(i-j)-1),   i!=j,
(Z^(-1) C Z)_(i,i)=0.                                  (3.1)
```

Thus the first factor is a scalar Toeplitz determinant.  It is related to,
but not settled by, the `A=1` cyclicity theorem: cyclicity of the Toeplitz
pair does not by itself exclude the eigenvalue zero.

There is a partial 2-adic certificate.  For even `n`, the unique
minimum-valuation determinant permutation in (3.1) is the product of the
adjacent transpositions

```text
(0 1)(2 3)...(n-2 n-1).
```

Hence `det C!=0` for every even `n`.  For odd `n`, several permutations
have the same minimum valuation and their leading terms can cancel, so this
particular 2-adic argument does not settle them.  They are now settled by
the balanced primitive-divisor theorem in
`A2-Z1-PRIMITIVE-DIVISOR-DESCENT.md`, which proves `det C!=0` for every
`n>=2`.

Here is the proof of the even-order assertion.  For `i!=j`, the entry in
(3.1) has 2-adic valuation

```text
v_2(D_ij)=v_2(i-j)                    if i>j,
v_2(D_ij)=(j-i)+v_2(j-i)              if i<j.           (3.2)
```

Consider one cycle of length `ell` in a determinant permutation.  The sum
of its upward jumps equals the sum of its downward jumps, and is at least
the range of the `ell` distinct indices in the cycle, hence at least
`ell-1`.  Formula (3.2) shows that the valuation contributed by the cycle
is at least this upward-jump sum.  Summing over cycles gives

```text
valuation >= n-(number of cycles) >= n/2.              (3.3)
```

Equality in (3.3) forces every cycle to have length two and range one; it
is therefore an adjacent transposition.  The path on `0,...,n-1` has a
unique perfect matching when `n` is even, namely the matching displayed
above.  Its determinant term has valuation `n/2` and odd leading unit,
while every other term has larger valuation.  Cancellation is impossible.

## 4. Exact exceptional order

At `n=2`, `C` is invertible but

```text
E_2=0.
```

Therefore `rank L_2=4<6`.  This is the genuine degree-deflation exception
already seen in the trimmed PBH construction, not a failure of the block
reduction.  At `n=1`, (0.1) has rank one.

For `n>=3`, exact checks support invertibility of `E_n`, but bounded checks
are not used as a theorem.  Invertibility of `C` is an all-order theorem.

## 5. Remaining theorem

The original `3n` determinant problem is reduced to the following precise
statement.

### LeadingDarbouxNondegeneracy

For every `n>=3`, with `V,J,T,C,E_n` as above, the remaining theorem is

```text
det E_n != 0.                                             (5.1)
```

The even-`n` part of the first assertion has the 2-adic certificate in
Section 3, and the balanced primitive-divisor theorem proves the first
assertion for every `n>=2`.  All orders of `det E_n!=0` remain open.
Proving that second assertion would remove the conditional hypothesis from
the PBH realization, after which controllability and observability remain
as separate all-`n` tasks.

Run

```powershell
python computations/check_a2_z1_leading_exponential_vandermonde.py
```

for exact verification of (0.1)--(2.5), the Toeplitz conjugation, and the
`n=2` exception.  The checker deliberately uses only small regression sizes
and does not present them as evidence of an all-`n` theorem.
