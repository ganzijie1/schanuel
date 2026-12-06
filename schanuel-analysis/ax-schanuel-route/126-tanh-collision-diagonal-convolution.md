# Diagonal convolution in the tanh collision minors

## 1. The natural Ferrers minor

Fix a collision class `(w,m)` and let `D` be its translated Ferrers lower
set from note 112.  Write

```text
h(s)=2tanh(sqrt(s)/2)/sqrt(s),
v_a(k)=[s^a]h(s)^k,
V_(a,b)(k,l)=v_a(k)v_b(l).                      (1.1)
```

For a column `(e,r,k,l)` put

```text
A_j(e,r)=[t^j](1+t)^|e|(1+t/2)^r.              (1.2)
```

Use the row indexed by `(a,b) in D` at relative radial/angular shift

```text
(Delta q,Delta n)=(2(a+b),2(a-b)).              (1.3)
```

## 2. Exact diagonal-convolution formula

### THEOREM 2.1 -- COLLISION-DIAGONAL-CONVOLUTION

After removing the nonzero leading column scalar, the entry of the natural
collision matrix is

```text
M_(a,b)(k,l)
 =sum_(c=0)^min(a,b)
   A_(4c)(e,r)V_(a-c,b-c)(k,l),                 (2.1)
```

where

```text
e=m-k+l,       r=w-k-l.                         (2.2)
```

### Proof

Choose spectral terms of orders `u,v` from the two `h` factors and an
amplitude term of order `j`.  Matching (1.3) gives

```text
j+2u+2v=2(a+b),
2u-2v=2(a-b).                                   (2.3)
```

Therefore

```text
j=4c,       u=a-c,       v=b-c                  (2.4)
```

for an integer `0<=c<=min(a,b)`.  Substitution proves (2.1).

Thus the amplitude can enter this Ferrers minor only in multiples of four.
This is the coefficient-level counterpart of the mod-four tanh cone
transition in notes 123--124.

## 3. The unperturbed determinant

Set all `A_(4c)` with `c>0` to zero.  Since

```text
h(s)=1-s/12+O(s^2),                              (3.1)
```

the polynomial `v_a(k)` has degree `a` and leading coefficient

```text
(-1/12)^a/a!.                                   (3.2)
```

### THEOREM 3.1 -- PURE-TANH-FERRERS-DETERMINANT

For every translated Ferrers lower set `D`, the matrix
`(V_(a,b)(k,l))` on the matching Cartesian nodes satisfies

```text
det V=(-1)^S 12^(-S),
S=sum_((a,b) in D)(a+b).                         (3.3)
```

For the complete triangle

```text
D_L={(a,b):a,b>=0,a+b<=L},                      (3.4)
```

the exponent in (3.3) is

```text
S=L(L+1)(L+2)/3.                                (3.5)
```

### Proof

Replace `v_a(k)` by its Newton interpolation form on consecutive integer
nodes.  Its `a`-th forward difference has diagonal value
`a!*(-1/12)^a/a!=(-1/12)^a`.  Tensor the two Newton changes and restrict to
the lower set as in note 112.  The determinant is the product of the
diagonal values, giving (3.3)--(3.5).

## 4. A 3-adic integrality lemma

Put

```text
H(U)=h(12U)=tanh(sqrt(3U))/sqrt(3U).             (4.1)
```

### LEMMA 4.1 -- SCALED-TANH-3-INTEGRALITY

Every coefficient of `H(U)` belongs to the 3-adic integers `Z_3`.

### Proof

For `n>=0`, the coefficient of `x^(2n)` in `tanh(x)/x` is

```text
b_n=2^(2n+2)(2^(2n+2)-1)B_(2n+2)/(2n+2)!.      (4.2)
```

The coefficient of `U^n` in (4.1) is `3^n b_n`.  Let `m=n+1`.
Von Staudt--Clausen gives

```text
v_3(B_(2m))>=-1,                                (4.3)
```

and the lifting-the-exponent formula gives

```text
v_3(2^(2m)-1)=v_3(4^m-1)=1+v_3(m).             (4.4)
```

Finally,

```text
v_3((2m)!)<=m-1+v_3(m).                         (4.5)
```

Indeed the Legendre sum is strictly less than `m`, hence at most `m-1`,
when `3` does not divide `m`; when `3` divides `m`, its crude upper bound
by the geometric series is `m`.  Combining (4.2)--(4.5) gives

```text
v_3(3^n b_n)>=0.                                (4.6)
```

This proves the lemma.

## 5. Universal nonvanishing of the full collision minor

### THEOREM 5.1 -- ALL-L-TANH-COLLISION-NONVANISHING

For every `L`, every collision label `(w,m)`, and its translated clipped
Ferrers lower set `D`, the full matrix `M` in Theorem 2.1 is nonsingular.
More precisely,

```text
det(diag((-12)^(a+b)) M) = 1 mod 3.             (5.1)
```

### Proof

Lemma 4.1 implies

```text
(-12)^a v_a(k) in Z_3                          (5.2)
```

for every integer `a,k>=0`.  The amplitude coefficient `A_(4c)(e,r)` has
denominator a power of two, so it also belongs to `Z_3`.

Multiply row `(a,b)` in (2.1) by `(-12)^(a+b)`.  The term indexed by `c`
becomes

```text
12^(2c) A_(4c)(e,r)
 [(-12)^(a-c)v_(a-c)(k)]
 [(-12)^(b-c)v_(b-c)(l)].                       (5.3)
```

It is 3-adically integral, and for `c>=1` it is divisible by `3^(2c)`.
Therefore the scaled full matrix is congruent modulo `3` to the scaled
pure matrix `V`.  Theorem 3.1 says the latter has determinant exactly one
after the same row scaling.  This proves (5.1), hence nonvanishing over
`Q`.

This closes `POSITIVE-DIAGONAL-STEP-LGV` without needing to orient every
path family: the pure Newton family is the unique lowest 3-adic part, and
all amplitude paths lie at strictly higher 3-adic valuation.

## 6. Sign coherence of every entry

Put

```text
g(s)=h(-s)=2tan(sqrt(s)/2)/sqrt(s).              (6.1)
```

Every coefficient of `g` is positive.  Hence

```text
sign v_a(k)=(-1)^a       for k>0,                (6.2)
```

with the expected boundary zeros when `k=0`.  Also every coefficient
`A_j(e,r)` is nonnegative.  Since (2.1) lowers both indices by the same
`c`, all its nonzero summands have the common sign

```text
(-1)^(a+b).                                     (6.3)
```

After one fixed row orientation, the entire collision matrix is entrywise
nonnegative.  Entrywise positivity alone does not prove its determinant is
positive, but (2.1) supplies a positive diagonal-step network from which an
LGV proof can be sought.

## 7. Transfer-operator form

Let `V` denote the pure matrix and let `J` lower a row index by

```text
J:(a,b)->(a-1,b-1).                              (7.1)
```

Conjugating pointwise multiplication on the node set through `V`, denote
it by `T_f`.  Formula (2.1) becomes

```text
M V^(-1)=sum_(c>=0) J^c T_(A_(4c)).             (7.2)
```

Only `c<=floor(L/4)` occurs because the amplitude degree is at most `L`.
This is a finite banded transfer operator on a triangular grid, rather than
an unstructured determinant.

For `4<=L<8`, it has the form `I+J T_(A_4)`.  On the complete triangle the
rank of the correction is exactly

```text
L=4: 5,       L=5: 7,       L=6: 14,            (7.3)
```

and reflection `(a,b)<->(b,a)` splits its characteristic determinant into
two factors.  These are exact rational calculations, not a proposed rank
formula.

## 8. Exhaustive exact verification

The checker `tools/analyze-tanh-collision-minors.py` constructs (2.1) over
`Q`.  For every collision class it gives:

```text
L       1    2    3    4    5    6
classes 24   81  172  297  456  649
zeros    0    0    0    0    0    0.            (8.1)
```

The maximum sizes are respectively `3,6,10,15,21,28`.  At `L=4`, adding a
parameter `rho^j` to `A_j` factors the complete-triangle determinant as

```text
-(22680 rho^8-594 rho^4+5)
 (222286680 rho^12-14301846 rho^8
  +208665 rho^4-875)/D,                         (8.2)
```

for a positive integer `D`.  The exclusive dependence on `rho^4` and the
two reflection factors agree with (2.1), (7.2).

For every computed collision, the checker also multiplies the determinant
by the row factor in (5.1), reduces the resulting 3-adic unit modulo `3`,
and obtains `1`, independently verifying the theorem's congruence.

### REDUCTION COLLISION-MINORS-TO-TERMINAL-ALLOCATION

Theorem 5.1 closes every local leading-label collision block.  The
remaining unpointed task is no longer an analytic or sign-cancellation
problem: prove that the central rows plus terminal quota comb allocate to
these natural Ferrers row sets by a block-unitriangular transformation.
This is the global terminal-allocation statement implicit in notes 99,
102, and 112.
