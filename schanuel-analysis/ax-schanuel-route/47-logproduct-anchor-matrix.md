# The log-product relative-anchor matrix

## 1. The defect-one test variety

Assume, for contradiction, that

```text
a=log(2)log(3)
```

is algebraic. Since `log(2)` and `log(3)` are linearly independent over
`Q`, the point

```text
p=(log(2),log(3),2,3)
```

lies on the one-dimensional variety

```text
W_a: y_1=2, y_2=3, x_1 x_2=a
```

inside `G_a^2 x G_m^2`. Thus `m=2`, `r=1`, and `W_a` is an exact
defect-one model, not a numerical analogy.

Under dilation by `k`, its image is

```text
[k]W_a: y_1=2^k, y_2=3^k, x_1 x_2=k^2 a.
```

The rational anchor is

```text
o=(0,0,1,1),
```

which belongs to none of these algebraic curves.

## 2. Exact matrix entries

Use the box basis

```text
M_(i,j,u,v)=x_1^i x_2^j y_1^u y_2^v,
0<=i,j<=L,  -L<=u,v<=L.
```

The source dimension is

```text
(L+1)^2(2L+1)^2.
```

Parametrize `W_a` by

```text
x_1=s, x_2=a/s, y_1=2, y_2=3.
```

For `alpha=(alpha_1,alpha_2)`, expand

```text
(partial_x+u)^alpha x^i
 = sum_(0<=q<=min(alpha,i))
   binom(alpha,q) u^(alpha-q) (i)_q x^(i-q).
```

It follows that the coefficient of `s^n` in

```text
phi_k(D_1^alpha_1 D_2^alpha_2 M_(i,j,u,v)) mod I(W_a)
```

is the sum over `q_1,q_2` satisfying

```text
n=i-q_1-j+q_2
```

of

```text
binom(alpha_1,q_1) u^(alpha_1-q_1) (i)_(q_1)
binom(alpha_2,q_2) v^(alpha_2-q_2) (j)_(q_2)
k^(i+j-q_1-q_2) a^(j-q_2) 2^(ku) 3^(kv).
```

These are algebraic matrix entries. The anchor row is especially simple:

```text
ev_o(M_(i,j,u,v)) = 1 if i=j=0, and 0 otherwise.
```

There are exactly

```text
N(2L+1) binom(T+1,2)
```

formal restriction rows before dependencies.

## 3. Exact finite-field evidence

The scripts

```text
tools/check-logproduct-anchor-rank.py
tools/check-logproduct-anchor-dense.py
```

construct this matrix without floating-point arithmetic and reduce it modulo
large primes. If adjoining the anchor row increases rank modulo a prime, it
also increases rank over `Q`.

The following boundary-near cases were verified modulo `1000003` at the specialization `a=1`:

```text
(L,N,T)   columns   formal rows   rank J   kernel   rank gain from anchor
(2,2,6)       225           210      202       23             1
(3,2,10)      784           770      722       62             1
(3,3,8)       784           756      744       40             1
(4,2,10)     2025           990      982     1043             1
```

All tested cases with nonzero kernel, including every tested case with
`T>L`, had anchor rank gain exactly one. At `(L,N,T)=(2,2,6)`, the same
ranks `rank J=202` and `rank(J+anchor)=203` were obtained for the five
nonzero specializations `a=1,2,5,-1,123457` modulo `1000003`. The
smaller regression suite repeats selected `a=1` cases modulo both `1000003`
and `1000033`.

This is evidence for a precise algebraic lemma, not a proof for unbounded
parameters.

## 4. The exact missing determinant lemma

### TARGET LOGPRODUCT-ANCHOR

For algebraic `a!=0`, let `J^a_(L,N,T)` be the matrix above. Prove that

```text
rank(J^a_(L,N,T)) < dim A_L
```

implies

```text
ev_o notin rowspan(J^a_(L,N,T)).
```

Equivalently, whenever the relative jet kernel is nonzero, it contains a
polynomial `P` with `P(o)!=0`.

The statement is a multigraded confluent Vandermonde assertion. A dual
relation would have the form

```text
lambda_0 ev_o
 + sum_(k,alpha,n) lambda_(k,alpha,n)
     coeff_(s^n) ev_([k]W_a) D^alpha =0
```

on the entire box `A_L`. The target says that no such relation can have
`lambda_0!=0` unless the restriction rows already span the whole dual
space.

The explicit entry formula shows two possible proof orders:

1. eliminate the extreme Laurent coefficients `n=i-j` inductively in the
   additive degrees `i,j`;
2. after this elimination, use confluent independence of the distinct
   torus frequencies `(1,1),(2^k,3^k)` in the exponent variables `u,v`.

Any proof must retain the box truncation; an infinite exponential-sequence
argument alone does not give the required finite-degree threshold.

## 5. Why current interpolation theorems do not automatically prove it

Vanishing of a bounded-degree restriction on `[k]W_a` can be detected by a
finite algebraic sampling set. This removes the coefficient-field problem
from note 44. However, the resulting sample points are an arbitrary finite
subset of a curve, not a box in a finitely generated subgroup.

Fischler's interpolation theorem prescribes directional jets on a subgroup
box `Gamma(S)` under algebraic-subgroup inequalities. Its proof introduces
functionals supported on arbitrary finite sets, but the general estimate for
such a set is only the weak bound

```text
(T_1+...+T_d) #Sigma > D
```

for a nonzero annihilating functional. It does not yield the product-scale
bound needed here. A dense subgroup box cannot be chosen inside a general
`W_a`; doing so would invoke precisely the forbidden special-coset case.

Thus `LOGPRODUCT-ANCHOR` is not a quoted consequence of existing group
interpolation. It is a new structured relative interpolation problem.

## 6. Consequence if the determinant lemma holds

For this special `W_a`, the target restriction has dimension `2L+1`
independently of `k`, so the dimension bound is sharper than the general
one:

```text
codim ker J^a_(L,N,T)
 <= N(2L+1) binom(T+1,2).
```

Hence one may take, with a fixed small constant,

```text
T asymp L^(3/2)/sqrt(N).
```

Choosing `L=N^3` gives

```text
T/L asymp N -> infinity.
```

Together with `LOGPRODUCT-ANCHOR`, the height estimate of note 45 and the
two-radius estimate of note 42 would give the desired contradiction and
prove that `log(2)log(3)` is irrational. This makes the determinant lemma a
strictly smaller first target than general Schanuel while preserving the
same proof architecture.
