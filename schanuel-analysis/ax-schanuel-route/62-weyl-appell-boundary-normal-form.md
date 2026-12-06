# Weyl--Appell normal form of the boundary chains

## 1. Square-free delta operators

Let `K` have characteristic zero, let

```text
P(X)=product_(v=0)^(B-1)(X-lambda_v)
```

with distinct roots, and put `D=partial_z`, `Q=P(D)`.  On the generalized
frequency space

```text
V_R=direct_sum_v exp(lambda_v z) K[z]_(<R),        (1.1)
```

the operator `P'(D)` is invertible.  Indeed, on the `lambda_v` block it is

```text
P'(lambda_v)+nilpotent,                            (1.2)
```

and `P'(lambda_v)` is nonzero.

### THEOREM 1.1 -- SQUARE-FREE JORDAN NORMAL FORM

On `V_R`,

```text
ker Q^h
 = direct_sum_v exp(lambda_v z) K[z]_(<min(h,R)), (1.3)
dim ker Q^h=B min(h,R).                            (1.4)
```

Moreover, every root block has a canonical basic sequence
`b_(v,m)(z)`, `m>=0`, satisfying

```text
b_(v,0)=1,
deg b_(v,m)=m,
Q(exp(lambda_v z)b_(v,m))
 =m exp(lambda_v z)b_(v,m-1).                     (1.5)
```

### Proof

Write `N=D-lambda_v` on the `v` block.  Then

```text
Q=N Q_v(N),
Q_v(0)=P'(lambda_v) !=0.                           (1.6)
```

The factor `Q_v(N)` is invertible and commutes with `N`, so
`ker Q^h=ker N^h`, proving (1.3)--(1.4).

For (1.5), let `beta_v(t)` be the unique inverse power series at zero of

```text
t -> P(lambda_v+t).
```

Define

```text
sum_(m>=0) b_(v,m)(z)t^m/m! = exp(z beta_v(t)).    (1.7)
```

Applying `P(lambda_v+D)` to (1.7) multiplies its right side by `t`, which
is exactly (1.5).  Since
`beta_v'(0)=1/P'(lambda_v)`, the leading coefficient of `b_(v,m)` is
`P'(lambda_v)^(-m)`.

## 2. The canonical Weyl pair

On the direct limit `V_infinity`, put

```text
C=P'(D),             X=z C^(-1).                  (2.1)
```

Constant-coefficient operator calculus gives

```text
[Q,z]=C,             [Q,X]=1.                     (2.2)
```

Thus `Q` and `X` are an ordinary Weyl lowering--raising pair on every root
block.  Starting from `exp(lambda_v z)`, the vectors

```text
X^m exp(lambda_v z)
```

are precisely the basic sequence (1.5).  The dependence on all individual
frequencies has been moved into a triangular change of basis.

### COROLLARY 2.1 -- FREQUENCY-INDEPENDENT CHAINS

After the Appell change of basis, the boundary annihilator consists of `B`
copies of the ordinary derivative complex.  Consequently all rank and
exactness questions that only use `Q`, `X`, and polynomial degree are
independent of the particular distinct roots `lambda_v`.

This is a characteristic-zero statement.  It does not assert that the
change of basis has bounded arithmetic height.

## 3. Reflection compatibility

For the arithmetic progression in the logarithmic-product problem, put

```text
lambda_v=av,       c=a(B-1),
(Rf)(z)=exp(cz)f(-z).                              (3.1)
```

Then `R` exchanges the blocks `v` and `B-1-v`, and

```text
D R=R(c-D),
Q R=(-1)^B R Q.                                   (3.2)
```

### THEOREM 3.1 -- REFLECTED APPELL DUALITY

The canonical basic polynomials obey

```text
b_(B-1-v,m)(-z)=(-1)^(Bm)b_(v,m)(z).              (3.3)
```

Hence the Appell normalization respects the lower/upper angular reflection
up to the forced parity sign.

### Proof

The root symmetry gives

```text
P(c-X)=(-1)^B P(X).                                (3.4)
```

If `beta_v` is as in (1.7), uniqueness of the inverse series implies

```text
beta_(B-1-v)(t)=-beta_v((-1)^B t).                 (3.5)
```

Substitute (3.5) in the two exponential generating functions and compare
coefficients.

## 4. The coupling identity is a commutator identity

Theorem 3.3 of note 56 gives

```text
Q^h T_h=0.                                         (4.1)
```

Since `Q` and `P'(D)` commute, (2.2) gives

```text
[Q^h,z]=h P'(D)Q^(h-1).                            (4.2)
```

### THEOREM 4.1 -- WEYL FORM OF MULTI-LAYER COUPLING

For every `h>=3`, Theorem 3.1 of note 57 is exactly equivalent to

```text
Q^h(T_(h+1)+zT_h)=0.                               (4.3)
```

### Proof

Using (4.1)--(4.2),

```text
Q^h(T_(h+1)+zT_h)
 =Q^hT_(h+1)+hP'(D)Q^(h-1)T_h+zQ^hT_h.
```

The last term vanishes, and the first two terms are precisely the coupling
identity of note 57.

Thus the previously discovered `P'` term is not an additional exceptional
syzygy.  It is the Pincherle derivative forced by multiplication by `z`.

## 5. Every negative tail has a first-order recurrence

The lowest-weight tail of boundary degree `b` is

```text
G_b(s,z)=s^b(1+sz)^(-b)A(z),       A in E_B.       (5.1)
```

It satisfies

```text
((1+sz)s partial_s-b)G_b=0.                        (5.2)
```

If `G_b=sum_(h>=b)s^h g_(b,h)`, coefficient comparison yields

```text
(h+1-b)g_(b,h+1)+h z g_(b,h)=0.                   (5.3)
```

For `b=1`, (5.3) is exactly the correction
`T_(h+1)+zT_h` in (4.3).  Formula (5.3) supplies the universal leading
correction for every later tail; lower boundary degrees are the only terms
that still have to be removed.

### REDUCTION 5.1 -- UMBRAL TAIL LIFT

To prove `ODD-TAIL-LIFT`, it is enough to perform upper-triangular
elimination in boundary degree using (5.3), with all polynomial factors
written in the Weyl basis generated by `X`.  The frequency roots can no
longer create extra homology, because Theorem 1.1 splits them into identical
Jordan chains.

The unresolved part is purely the parity and truncation of the rectangle
`0<=i,j<=L`.

## 6. Arithmetic boundary of the normalization

For `lambda_v=av`,

```text
P'(av)=a^(B-1)(-1)^(B-1-v)v!(B-1-v)!.             (6.1)
```

The Appell basis therefore introduces factorial denominators if used
literally.  It is suitable for proving exactness over characteristic zero,
but it must not replace the original integral Stirling basis in the height
argument.  After exactness is proved, all final relations must be pulled
back and their factorial content cancelled before applying Siegel's lemma.

## 7. Consequence

The boundary problem has now split into two independent structures:

```text
square-free frequencies -> universal Weyl--Appell Jordan chains,
rectangle geometry      -> parity and terminal truncation.
```

The next step is to identify the second structure with the even/odd
Veronese modules of the quadratic cone.  That identification should turn
the observed two-periodic `4,2` profile into a matrix-factorization theorem
rather than an induction on computed relations.
