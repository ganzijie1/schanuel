# Operator-scaling capacity audit

## 1. Formal relevance

The curve Macaulay family is a bilinear convolution--Krylov tensor. Its
adjacent determinant-line anomaly can be viewed as a relative capacity or a
one-weight quiver capacity. This makes geometric invariant theory and
operator scaling natural candidates for `(DLA)`.

## 2. Quantitative theorem available

Garg--Gurvits--Oliveira--Wigderson prove that a rank-nondecreasing completely
positive operator obtained by normalizing integer `n by n` Kraus matrices
with entries bounded by `M` has

```text
capacity >= exp(-4 n log(M m n)).
```

This is Theorem 2.20 of *Operator scaling: theory and applications* (2016).
The proof uses a nonzero integral determinantal invariant and bounds the
normalizing determinant by `(M^2 m n)^n`.

## 3. Budget failure here

For the curve packet, the relevant target dimension has at least scale
`n=Theta_G(A)`, while

```text
log M = h_entry = N^(1.225+o(1)).
```

The generic capacity theorem therefore costs

```text
n log M = N^(t0+kappa+o(1)) = N^(2.425+o(1)),
```

far above `u=1.3`. Specified-marginal and quiver variants do not remove this
factor automatically: it is the degree/weight of the integral invariant.
The global-syzygy degree barrier at `A=3` is the same phenomenon in the
commutative model.

## 4. Valid residual use

Operator scaling remains useful as a language and numerical diagnostic for
balanced metrics, but its general integer capacity lower bound cannot prove
`(DLA)`. A successful use would need a special factorization of the
orbit-Krylov invariant that replaces `n log M` by

```text
log M + O(A log A+B^2 log B+L^2).
```

That special factorization is precisely the missing arithmetic Popov/Hasse
boundary theorem; it is not supplied by generic invariant theory.
