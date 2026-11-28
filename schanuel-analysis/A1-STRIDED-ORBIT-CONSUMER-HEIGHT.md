# A=1: strided orbit closes the determinant and archimedean certificate ratio

## 0. Theorem and scope

Let `n=B+1`.  Choose an even integer `L_B=O(log(B+2))` such that

```text
r_B=2^(L_B/2) >= C_0 n^4,
q_B=2^L_B=r_B^2,                                      (0.1)
```

where `C_0` is a sufficiently large absolute constant.  Replace the base
orbit nodes `m=0,...,B` and the extra node `B+1` by

```text
m=0,L_B,2L_B,...,B L_B,(B+1)L_B.                      (0.2)
```

Then the `A=1` controllability determinant for the resulting geometric
ratio `q_B` satisfies

```text
-log|Delta_B(q_B)|=O(B^2 log(B+2)).                    (0.3)
```

The explicit Ackermann right inverse still has

```text
degree_U <=B+1.                                         (0.4)
```

The previously conflated consequence

```text
log absolute_Weil_height=O(B^2 log(B+2))
```

does **not** follow from (0.3).  Equation (0.3) controls an archimedean
inverse norm, while absolute Weil height also sees all common denominators.
But Common--Roy smallness consumes the rational archimedean coefficient
norm divided by the produced constant, not that absolute Weil height.
Clearing a common denominator multiplies both by the same integer.  The
finite Smith/content divisor of the integral endpoint is a separate object;
Section 4 records the corrected separation.

At the Common--Roy scale `B=N^(3/5+o(1))`, the largest node in (0.2) is
`N^(3/5+o(1))`, still below the available `N^(33/50+o(1))` node cutoff.
This proves raw-node compatibility, and the archimedean estimate below proves
that this A=1 right-inverse combination preserves Roy smallness.  It does not
prove the separate finite Smith/content bound on the actual integral
endpoint.

Thus the striding argument closes the scalar determinant estimate and the
A=1 complex certificate ratio.  It does not prove the `A=2` or
growing-additive-degree selector, the integral endpoint Smith bound, CRC-1,
or Schanuel's conjecture.

## 1. Tridiagonal approximation

Put `t=log q_B` and use the symmetric normalization

```text
K=t S D(q_B) S^(-1),       S=diag(r_B^i)_(i=0,...,B).
```

Its `k`-th positive Toeplitz coefficient is

```text
c_k=t k/(r_B^k-r_B^(-k)).                              (1.1)
```

Let `H_n` be the path adjacency matrix and write

```text
K=c_1 H_n+R_n.                                         (1.2)
```

For `r_B>=2`, the row-sum bound gives

```text
||R_n||_2
 <=2 sum_(k>=2)c_k
 <=22t/r_B^2,
c_1>=t/r_B.                                            (1.3)
```

The path eigenpairs are

```text
mu_j=2c_1 cos(j pi/(n+1)),
s_j(i)=sqrt(2/(n+1)) sin((i+1)j pi/(n+1)).             (1.4)
```

For `n>=2`, their minimum adjacent gap is at least

```text
12c_1/(n+1)^2.                                         (1.5)
```

Indeed, with `x=pi/(n+1)`, the smallest adjacent difference is
`4c_1 sin(x/2)sin(3x/2)`; applying `sin y>=2y/pi` gives (1.5), including
the endpoint cases.  Put `epsilon=||R_n||_2`.  Equations (1.3)--(1.5) give

```text
epsilon/gap_path <= (11/6)(n+1)^2/r_B.                 (1.5a)
```

Choose `C_0` so that this is at most `1/4` for every `n>=2`.  Weyl's
inequality then leaves at least half the path gap.  The one-dimensional
Davis--Kahan estimate (with eigenvector signs chosen consistently) gives
`||u_j-s_j||_2<=C(n+1)^2/r_B`.  Therefore, after increasing the same
absolute `C_0` once,

```text
min_(i!=j)|lambda_i(K)-lambda_j(K)|
 >=c t/(r_B n^2),                                      (1.6)

min_j |u_j(n-1)|>=c n^(-3/2),                          (1.7)
```

for normalized eigenvectors `u_j` of `K`.  The unperturbed endpoint in
(1.4) has magnitude at least `2 sqrt(2)(n+1)^(-3/2)`, while the displayed
perturbation is `O(n^2/r_B)=O(n^(-2))`.  (The theorem is used for `B>=1`,
so `n>=2`; the one-dimensional case would be immediate separately.)

## 2. The geometric boundary projection

The symmetrized input is

```text
v=(1,r_B,...,r_B^(n-1))^T.
```

For every normalized eigenvector, the reverse triangle inequality,
`||u_j[0:n-1]||_2<=1`, and (1.7) give

```text
|u_j^T v|
 >=r_B^(n-1)|u_j(n-1)|
   -(sum_(i=0)^(n-2)r_B^(2i))^(1/2)
 >=r_B^(n-1)(c n^(-3/2)-1/sqrt(r_B^2-1))
 >=c' r_B^(n-1)n^(-3/2).                              (2.1)
```

Thus every boundary projection is not merely nonzero; for the chosen stride
it is larger than one after another harmless enlargement of `C_0`.

## 3. Determinant lower bound

The exact spectral factorization is

```text
|det[v,Kv,...,K^(n-1)v]|
 =product_j|u_j^T v| product_(i<j)|lambda_i-lambda_j|. (3.1)
```

Also, with `N_B=B(B+1)/2`,

```text
|Delta_B(q_B)|
 =t^(-N_B) r_B^(-N_B)
  |det[v,Kv,...,K^Bv]|.                                (3.2)
```

Discarding the factors in (2.1) after lowering them to one and using (1.6)
for all `N_B` eigenvalue differences yields

```text
|Delta_B(q_B)|
 >=t^(-N_B)r_B^(-N_B)
   (c t/(r_B n^2))^N_B.                               (3.3)
```

Because `log r_B=O(log n)` and `log t=O(log log n)`, (3.3) proves (0.3).
No cyclotomic product formula is used.

## 4. Certificate norm and the separate finite-place step

The algebraic Ackermann construction is valid for every integer `q>1`.
For `q=q_B`,

```text
|D_ij|<=2B,
log q_B=O(log(B+2)).                                   (4.1)
```

Hence the rational archimedean coefficient norm stays within
`O(B^2 log B)` once (0.3) is inserted.  This is exactly the norm used to
combine complex Roy-small columns.  A common denominator for the entries of
`D(q_B)` is

```text
M_B(q_B)=product_(k=1)^B(q_B^k-1),
log M_B(q_B)=O(B^2 log q_B).                            (4.2)
```

Powers through `D^B` can therefore carry powers through `M_B^B` before
cancellation, so the absolute Weil height of the complete Ackermann tuple is
not bounded by the archimedean argument.

Exact finite calculations reinforce the need for a proof: if all reduced
right-inverse coefficients are regarded as one rational projective tuple,
then at `q=2^32` their bit heights for `B=1,...,7` are

```text
96, 320, 855, 1712, 3231, 5044, 7978.
```

These data are diagnostics, not an asymptotic lower bound.  They also do not
measure the intrinsic finite divisor.  For example `[1 0]` has Smith exponent
one but right inverses `[1,1/M]^T` of arbitrarily large projective height,
while `[M]` has rational inverse norm `1/M` and Smith exponent `M`.
Therefore the complete Ackermann tuple cannot serve as `FINITE-OWNER`.
The required finite lemma is instead the primitive adjacent Smith/content
bound on the single integral endpoint matrix.  See
`A1-STRIDED-ACKERMANN-FINITE-PLACE-SEPARATION.md`.

## 5. Common--Roy compatibility

With the current exponents,

```text
B=N^(3/5+o(1)),
L_B=O(log N),
(B+1)L_B=N^(3/5+o(1))<N^(33/50),                       (5.1)
```

so every strided node belongs to the already predeclared node rectangle.
Restricting a simultaneous small-value vector to this deterministic subset
preserves all of its upper bounds.  Moreover the A=1 selector reduction is
literally unchanged after replacing `q=2` by `q_B=2^L_B`, because
`2^(j L_B m)=q_B^(jm)`.  Thus raw smallness and the A=1 selector algebra are
compatible with thinning.

To pass from those selected small columns to the produced certificate, one
pays the rational coefficient `l1` norm of the right inverse.  Equations
(0.3), (4.1), and the one-condition-number Ackermann word contraction prove
the loss

```text
B^2 log B=N^(6/5+o(1)),
27/20-6/5=3/20.                                        (5.2)
```

Clearing a denominator `d` changes `c` and the produced constant `1` to
`dc` and `d`, so `||dc||_1/d=||c||_1` exactly.  Consequently (5.2) is an
unconditional A=1 complex-smallness comparison.  It concerns only the A=1
slice and does not supply the growing-additive-degree selector or the
finite Smith/content theorem used by the full Common--Roy object.

Status:

```text
strided A=1 determinant height (0.3):       THEOREM;
strided A=1 right-inverse degree (0.4):      THEOREM;
strided A=1 rational archimedean norm O(B^2 log B): THEOREM;
complete Ackermann absolute Weil height:        OPEN / NOT CONSUMED;
raw predeclared-node compatibility:         THEOREM;
Common--Roy A=1 complex smallness after right inverse: THEOREM;
actual endpoint finite Smith/content owner: OPEN;
unstrided q=2 determinant height:            OPEN;
A=2 all-B left primeness and height:         OPEN;
growing-A selector:                          OPEN;
CRC-1 / Gate I / Schanuel:                   OPEN.
```
