# Tanh polynomialization of the Hahn spectrum

## 1. A finite polynomial spectral basis

Let

```text
Phi_k(x)=sum_(a=-L)^L p_k(a)e^(ax),       N=2L,
w=tanh(x/2).                                     (1.1)
```

### THEOREM 1.1 -- TANH-HAHN-POLYNOMIALIZATION

Up to a positive scalar depending only on `N,k`,

```text
sech(x/2)^N Phi_k(x)=w^k P_(N,k)(w^2),          (1.2)
```

where

```text
P_(N,k)(v)=sum_(r=0)^floor((N-k)/2) h_(r,k)v^r,
h_(0,k)=1,
h_(r,k)=(N-k)_(2r)/
 [4^r r! (k+3/2)_r] >0.                         (1.3)
```

Here `(N-k)_(2r)` is the falling factorial.  In particular
`w^k P_(N,k)(w^2)` has degrees `k,k+2,...` no larger than `N`, and its
coefficient of `w^k` is one.

### Proof

In the Euler integral of note 116 put `a=x/2` and factor

```text
cosh(a)+u sinh(a)=cosh(a)(1+u w),
sinh(a)/a=cosh(a) w/a.                          (1.4)
```

The total power of `cosh(a)` is `k+(N-k)=N`.  After multiplying by the
leading `x^k` factor in `Phi_k`, the remaining factor is a positive scalar
times

```text
w^k E[(1+u w)^(N-k)],                           (1.5)
```

where `u` has density proportional to `(1-u^2)^k` on `[-1,1]`.  Odd
moments vanish and

```text
E[u^(2r)]=(1/2)_r/(k+3/2)_r.                    (1.6)
```

Expanding (1.5) and using
`(2r)!=4^r r!(1/2)_r` gives (1.2)--(1.3).

## 2. Exact triangular source change

Order the degrees separately in each parity class.  Equation (1.3) shows
that

```text
{w^k P_(N,k)(w^2): 0<=k<=N}
```

is related to the monomial basis `{w^k:0<=k<=N}` by a parity-block upper
unitriangular matrix.  Hence it is an exact basis of the degree-`N`
polynomials and may be replaced by the monomials through an invertible
source change.

Apply this independently to the two centered frequency coordinates

```text
x_1=tz,       x_2=t/z,
w_1=tanh(x_1/2),       w_2=tanh(x_2/2).          (2.1)
```

For every fixed amplitude label `(e,r)`, the tensor Hahn source basis is
therefore equivalent to

```text
w_1^k w_2^l,       0<=k,l<=N.                   (2.2)
```

The common output factor removed in this operation is

```text
G_N(t,z)=cosh(tz/2)^N cosh(t/(2z))^N,            (2.3)
```

an even unit with constant term one.

## 3. Why the selected terminal rows survive the gauge

Multiplication by `G_N` is lower unitriangular in radial order: a row of
order `q` changes by itself plus rows of orders strictly below `q`.  It can
shift angular weight, so the literal terminal row set is not a coordinate
lower set; `tools/check-terminal-coordinate-ideal.py` finds failures already
for `L=1`.

Nevertheless notes 84--94 prove that, at every order before the terminal
crossing, all lower rows on the image are spanned by the selected central
interval rows.  Induct on radial order.  At order `q`, multiplication by
`G_N` changes every selected row only by a combination of the already
spanned lower-order image.  Thus it preserves the new quotient at order
`q` and acts there as the identity.  The same argument at the terminal
order shows that the quota-comb determinant is nonzero before the gauge if
and only if it is nonzero after the gauge.

### REDUCTION 3.1 -- TANH-TERMINAL-NORMAL-FORM

Finite-source saturation is equivalent to nonvanishing of the selected
terminal coefficient matrix of

```text
z^e t^r(1+t)^|e|(2+t)^r
 tanh(tz/2)^k tanh(t/(2z))^l,                   (3.1)
```

for all admissible `(e,r,k,l)`.  All transformations used above are common
filtered output gauges or invertible source changes.

This reduction removes the Hahn even-jet total-positivity conjecture from
the critical path.  The latter remains an interesting true-looking spectral
statement, but it is stronger than what finite-source saturation needs.

## 4. Exact finite-degree certificates

The modular matrix constructor in `tools/analyze-newton-staircase.py` uses
the differential equation

```text
d/dx tanh(x/2)=(1-tanh(x/2)^2)/2               (4.1)
```

to generate every coefficient of (3.1) exactly.  The resulting ranks modulo
`1000003` are

```text
L=1:   36/36,
L=2:  225/225,
L=3:  784/784,
L=4: 2025/2025.                                 (4.2)
```

The first three are also full modulo `1000033`.  Since a full modular rank
implies a nonzero rational maximal minor, (4.2) gives exact finite-degree
certificates, not floating-point evidence.

## 5. New remaining target

### TARGET TANH-AMPLITUDE-TERMINAL-REGULARITY

Prove for every `L` that the matrix (3.1) on the central rows plus terminal
quota comb is nonsingular.

Unlike the Hahn jet formulation, all spectral columns are now powers of
two fixed odd formal coordinates.  The remaining difficulty is entirely in
their coupling to the finite amplitude rectangle.  The next useful
comparison is the formal coordinate change `(tz,t/z)->(w_1,w_2)`, followed
by a filtered analysis of the two amplitude generators

```text
z(1+t),       (1+t)/z.                           (5.1)
```

This is the spectral version of the rectangular Birkhoff interface in note
101, now with the special Hahn part completely triangularized.

