# A=1 determinant at q=1: multilevel theta valuation

## 1. Statement

Let `Delta_B(q)` be the controllability determinant from
`A1-TOEPLITZ-CONTROLLABILITY-DETERMINANT.md`.  Then

```text
ord_(q=1) Delta_B(q)=B(B^2-1)/3.                (1)
```

This proves the `Phi_1` valuation predicted by the product formula for every
`B`.  It does not prove the valuations at the other roots of unity.

## 2. Symmetric local normalization

Write `q=exp(t)`, `n=B+1`, `S=diag(exp(ti/2))`, and

```text
K(t)=t S D(exp(t)) S^(-1),
v(t)=S b.
```

Then

```text
K_ii(t)=0,
K_ij(t)=g(t(i-j)),  i != j,
g(x)=x/(2 sinh(x/2)).                            (2)
```

The function `g` is even and every coefficient of `x^(2r)` is nonzero.
Moreover

```text
det[v,Kv,...,K^Bv]
 = det(S) t^(B(B+1)/2) Delta_B(exp(t)).          (3)
```

Since `det(S)` is a unit at `t=0`, it remains to prove that the determinant
on the left of (3) has order

```text
sum_(m=1)^B m^2.                                 (4)
```

## 3. Discrete orthogonal flag

On the nodes `0,1,...,B`, let `p_m` be the monic polynomial of degree `m`
orthogonal to all lower-degree polynomials for the counting inner product.
Write the corresponding normalized coordinate vectors as `e_m`.

At `t=0`,

```text
K(0)=bb^T-I.
```

Thus `e_0` has eigenvalue `B`, while
`E=span(e_1,...,e_B)` is the `-1` eigenspace.

Moment orthogonality gives two exact filtration facts.

1. Since `v_i(t)=exp(ti/2)`,

```text
<e_m,v(t)> = gamma_m t^m+O(t^(m+1)),    gamma_m !=0.              (5)
```

2. In the orthogonal basis, for `a,b>=1`,

```text
<e_a,(K(t)+I)e_b> = O(t^(a+b)),                 (6)
```

with the exponent rounded up to the next even integer when `a+b` is odd.
For `a=b=m`, the coefficient of `t^(2m)` is nonzero.  Indeed, in
`(i-j)^(2m)` all terms vanish by moment orthogonality except the middle term,
and its contribution is

```text
(-1)^m binom(2m,m)
 (sum_i p_m(i)i^m)^2 times [x^(2m)]g(x),         (7)
```

which is nonzero.

## 4. Filtered cyclicity lemma

We use the following elementary DVR lemma.

**Lemma.**  Let `A(t)` be a symmetric analytic matrix.  Suppose that in an
orthogonal flag basis `e_0,...,e_B`:

```text
A(0)e_0=lambda_0 e_0,
A(0)e_m=lambda_* e_m  (m>=1),  lambda_0 != lambda_*,
ord <e_a,(A-lambda_*I)e_b> >= a+b,
ord <e_m,(A-lambda_*I)e_m> = 2m,
ord <e_m,w(t)> = m,
```

and the leading moment minors associated with these displayed coefficients
are nonzero.  Then

```text
ord det[w,Aw,...,A^B w]
 = sum_(m=1)^B m
   +2 sum_(m=1)^(B-1) m(B-m).                   (8)
```

**Proof.**  Successively eliminate the flag lines `e_1,e_2,...`.  At level
`m`, the Schur pivot of `A-lambda_*I` has order `2m`; the leading coefficient
is the corresponding moment minor and is nonzero.  Hence the `m`-th spectral
branch separates from all later branches at order `2m`.  The confluent
Vandermonde factor in the Krylov determinant therefore contributes
`2m` for each of the `B-m` later branches.  Orthogonal elimination of `w`
contributes its flag order `m`.  Multiplying the pivots gives (8).  This is
also a direct Gaussian elimination over the DVR: no analytic choice of
individual eigenvectors is required.  QED.

For (2), the leading moment minors in the lemma are confluent Vandermonde
minors on the distinct nodes `0,...,B`.  Equivalently, after passing to the
monic orthogonal basis they are products of the positive squared norms of
`p_0,...,p_m`, the nonzero coefficients in (7), and powers of `2m` factorials.
They are therefore nonzero.  Equations (5)--(7) verify every hypothesis.

## 5. Valuation

The right side of (8) is

```text
B(B+1)/2+B(B^2-1)/3
 = B(B+1)(2B+1)/6
 = sum_(m=1)^B m^2.                             (9)
```

Combining (3), (8), and (9) gives (1).

## 6. General root-of-unity leading block

For a primitive `d`-th root `zeta`, put `q=zeta exp(t)`.  If `d|(i-j)` and
`i!=j`, then

```text
D_ij=1/t-(i-j)/2+((i-j)^2/12)t+O(t^3);          (10)
```

all other entries are analytic.  Hence the pole coefficient is block
diagonal by residues modulo `d`, with a block `J_m-I_m` for every residue
class of size `m`.  If `B+1=ad+s`, there are `s` blocks of size `a+1` and
`d-s` blocks of size `a`.

The input lies in the block-constant subspace, while all block-zero-sum
directions initially have eigenvalue `-1`.  This is the precise multiblock
analogue of Section 3.  Proving the remaining `Phi_d` valuation requires a
filtered cyclicity lemma with several constant-block eigenvalues and their
coupling through the analytic off-residue entries.  That multiblock lemma is
not claimed here.

Status:

```text
Phi_1 valuation (1), all B:              THEOREM;
primitive d leading residue blocks:      THEOREM;
Phi_d valuation for d>=2, all B:         OPEN;
full product formula:                    OPEN.
```
