# Explicit Appell coefficient matrix after the exponential gauge

## 1. Closed entry formula

Use the rectangular columns of note 151,

```text
K_(i,j,k,ell)(t,z)
 =z^(i-j)(1+t)^(i+j) exp(k t z+ell t/z).        (1.1)
```

Let `M[(q,n),(i,j,k,ell)]` denote the coefficient of `t^q z^n`.
For `0<=h<=i+j`, put

```text
a_h=(q-h+n-i+j)/2,
b_h=(q-h-n+i-j)/2.                             (1.2)
```

### THEOREM 1.1 -- APPELL-ENTRY-FORMULA

One has

```text
M[(q,n),(i,j,k,ell)]
 =sum_h binom(i+j,h) k^a_h ell^b_h/(a_h!b_h!), (1.3)
```

where the sum retains exactly the `h` for which `a_h,b_h` are
nonnegative integers.

### Proof

Expand the three factors in (1.1):

```text
(1+t)^(i+j)=sum_h binom(i+j,h)t^h,
exp(ktz)=sum_a k^a t^a z^a/a!,
exp(ell t/z)=sum_b ell^b t^b z^(-b)/b!.
```

Matching radial and angular exponents gives

```text
h+a+b=q,       i-j+a-b=n,
```

whose unique solution is (1.2).

Thus every row is an explicitly known polynomial on the spectral square
`{0,...,2L}^2`; the only convolution is the finite amplitude binomial in
`h`.

## 2. Integer divided-power normalization

Multiplying the row `(q,n)` by `q!` clears every factorial in (1.3), since
`a_h+b_h=q-h<=q`.  More economically, use divided-power output coordinates

```text
x^[a] y^[b]=x^a y^b/(a!b!).                    (2.1)
```

Then the spectral evaluation is the tensor matrix

```text
(k^a ell^b)_(a,b;k,ell).                       (2.2)
```

On the consecutive integer nodes, changing powers to falling factorials
triangularizes (2.2):

```text
k^a=sum_(c<=a) S(a,c) k_(c),
k_(c)=c! binom(k,c).                            (2.3)
```

Every square spectral block is therefore an ordinary tensor Vandermonde
isomorphism.  No analytic positivity or special-function identity remains
in this part of the matrix.

## 3. Finite differences and collision fibres

Applying forward differences to the spectral columns replaces
`exp(ktz)` by powers of `exp(tz)-1`, and similarly in the second variable:

```text
Delta_k^c Delta_ell^d exp(ktz+ell t/z)|_(0,0)
 =(exp(tz)-1)^c(exp(t/z)-1)^d.                 (3.1)
```

Its leading term is

```text
t^(c+d)z^(c-d).                                (3.2)
```

Consequently the leading labels after the amplitude factor are

```text
q_0=c+d,       n_0=i-j+c-d.                    (3.3)
```

Repeated labels in (3.3) are precisely the collision fibres.  Formula
(1.3) shows that higher radial rows act on them by a binomial convolution
in `i+j` followed by ordinary falling-factorial interpolation in `(c,d)`.
This is the exponential-gauge form of the Ferrers blocks in notes 112 and
126.

## 4. Refined comparison target

The terminal row set is not a rectangular set of `(a,b,h)`: at the last
radial order it uses an even/odd angular comb.  The remaining statement can
now be formulated without formal power series.

### TARGET APPELL-BIRKHOFF-STANDARD-MONOMIALS

Order triples `(h,a,b)` first by `h+a+b` and then by `a-b`.  After the
falling-factorial source change (3.1), prove that the selected central rows
and terminal comb form the standard-monomial dual of

```text
0<=i,j<=L,       0<=c,d<=2L,                   (4.1)
```

modulo the rectangle Koszul relations and the ramification relation
`t^2=XY`.

Equivalently, prove that elimination of (1.3) has no pivot outside the
selected row set.  The first Cartier page computed in note 142, the A3
factorization of notes 143--145, and the edge spectra of notes 146--148
are the interior, ramification, and boundary pieces of this standard-
monomial assertion.

Unlike the former `TANH-AMPLITUDE-TERMINAL-REGULARITY` target, every entry
in this formulation is an elementary binomial, factorial, and integer
power.

## 5. Exact finite-degree certificates

The direct constructor

```text
tools/analyze-appell-terminal-rank.py
```

uses (1.3), the exact selected row set, and no truncated transcendental
series.  Over the prime field of order `1000003` it gives

```text
L=1:    36/36,
L=2:   225/225,
L=3:   784/784,
L=4: 2025/2025,
L=5: 4356/4356.                                 (5.1)
```

Thus the exponential gauge independently reproduces all earlier terminal
certificates and extends them by one degree.  As always, these finite-field
computations certify the displayed rational determinants only; they are not
an all-degree proof.
