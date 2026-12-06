# Fixed-center normality zig-zags

## 1. Growing the number of centers is unnecessary

The parameter choice in note 51 let both `N` and `L` grow in order to make
the height cost negligible compared with the two-radius gain.  This is
sufficient but not necessary.

For the log-product curve (`m=2`, `r=1`), fix `N` and choose

```text
T=epsilon L^2/sqrt(N)
```

with `epsilon>0` below the Hilbert-function margin.  Then, as `L` tends to
infinity,

```text
T/L -> infinity,
NL=o(T),
log T=(2+o(1))log L.
```

The conditional height estimate of note 51 becomes

```text
h(P) <= (2 C_W+o(1)) T log L,
```

whereas the optimized two-radius zero gain has the form

```text
gain >= (c_0+o(1)) N T log L
```

for an absolute analytic constant `c_0>0` after the radii are fixed as in
note 42.  Thus any fixed integer

```text
N>2 C_W/c_0
```

leaves a strict asymptotic margin.  The terms `NL`, `L log N`, and the fixed
center denominators are lower order.

### PROPOSITION 1.1 (fixed-center reduction)

It suffices to prove radial anchor separation along an infinite sequence

```text
(L_j,T_j),  L_j -> infinity,
T_j asymp L_j^2/sqrt(N),
```

for one sufficiently large but fixed `N`.  Uniform anchor separation for
all `N,L,T` is stronger than the transcendence argument requires.

This materially weakens `BOUNDARY-PADE-NORMALITY` from note 53.

## 2. Mahler normality is the correct model

Mahler calls a system of analytic functions perfect when every admissible
Hermite--Padé multi-index is normal: the extremal approximation has exactly
the predicted degrees rather than losing its leading coefficient.  For
distinct parameters, the exponential functions form the basic perfect
system.

In the boundary formulation of note 53, loss of the anchor is exactly a
loss of a distinguished boundary coefficient.  Thus the desired assertion
is a normality statement, not merely existence by dimension count.

Van der Poorten's linked simultaneous approximation theory treats matrices
of formal series and proves a normality zig-zag theorem: for a generic
formal-series matrix there are infinite paths of nonsingular approximation
matrices, with all polynomial degree components tending to infinity.  The
paper is explicitly motivated by constructing multivariable polynomials
with prescribed vanishing at several points.

The fixed-center reduction matches the scope of that result: for a fixed
`N`, the number of linked formal centers is finite, while the polynomial
degree profile grows along the zig-zag.

## 3. Candidate formal-series matrix

Over the function field `K(s)`, put

```text
lambda_(u,v)=2^u3^v,
mu_(u,v)(s)=u s+v a/s.
```

The basic entries of the center-`k` pullback are

```text
lambda_(u,v)^k exp(k w mu_(u,v)(s)).
```

The factors

```text
s^(i-j)(1+w)^(i+j)
```

link the polynomial coefficients belonging to the different additive
degrees.  Consequently the full boundary matrix is a finite linked
simultaneous-approximation problem built from the exponential formal-series
matrix

```text
E_N(w,s)=(lambda_nu^k exp(k w mu_nu(s)))_(1<=k<=N, nu).
```

Two nondegeneracy facts hold:

1. the `lambda_nu` are pairwise distinct by unique factorization;
2. the `mu_nu(s)` are pairwise distinct in `K(s)`, because
   `(u-u')s+(v-v')a/s=0` identically forces `u=u'`, `v=v'`.

Hence every ordinary exponential subsystem is perfect over `K(s)`.  What
remains is to verify that the coefficient links imposed by the box
`0<=i,j<=L` satisfy the stronger generic-matrix hypothesis of the linked
normality theorem.

### THEOREM 3.1 (genericity of the unlinked exponential core)

Let `k_1<...<k_h` be positive integer centers and let
`nu_1,...,nu_h` be distinct frequency indices.  Then

```text
det(lambda_(nu_j)^(k_i)
    exp(k_i w mu_(nu_j)(s)))_(i,j)
```

is a unit of `K(s)[[w]]`.  Moreover, for each fixed `k`, the formal
exponentials

```text
lambda_nu^k exp(k w mu_nu(s))
```

are linearly independent over `K(s)[w]`.

### Proof

The constant term of the displayed determinant is

```text
det(lambda_(nu_j)^(k_i)).
```

Order the distinct positive numbers `lambda_(nu_j)`.  The generalized
Vandermonde factorization expresses this determinant, up to sign and a
nonzero monomial, as the ordinary Vandermonde product times a Schur
polynomial.  The Schur polynomial is positive on positive arguments, so the
constant term is nonzero.  The determinant is therefore a formal-series
unit.

For the second assertion the exponents `k mu_nu(s)` are distinct.  The
standard confluent Wronskian, or successive application of the coprime
operators `partial_w-k mu_nu(s)`, proves polynomial linear independence.
QED.

Thus the unlinked core satisfies a stronger condition than ordinary generic
full rank: every square center-frequency minor is already invertible at
`w=0`.  Any degeneracy must be created by the additive-degree links
`(1+w)^(i+j)s^(i-j)`, not by the exponential frequencies themselves.

## 4. The precise reduced target

### TARGET FIXED-N-ZIGZAG

For every sufficiently large fixed `N`, prove that the linked matrix
`E_N` has an infinite sequence of normal degree profiles whose symmetric
box components satisfy

```text
L_j -> infinity,
T_j >= epsilon_N L_j^2,
```

and for which the distinguished boundary coefficient at
`(w,s)=(-1,log(2))` is nonzero.

The constant `epsilon_N` may be arbitrarily small but must be positive and
independent of `j`.  By Proposition 1.1, one may then enlarge the fixed `N`
until the analytic gain dominates the height constant.

## 5. Exact fixed-center evidence

The finite-field boundary matrix of note 53 gives:

```text
(L,N,T)=(3,1,24): columns 784, rank 620, kernel 164;
(L,N,T)=(3,4,10): columns 784, rank 592, kernel 192;
(L,N,T)=(3,4,12): columns 784, rank 784.
```

The anchor has rank gain one in both nonzero-kernel cases.  Thus at fixed
`N=4` the transition already occurs between `T=10` and `T=12`, on the
quadratic scale `L^2=9`.  This supports the slope required in the target but
is not an asymptotic proof.

## 6. What the cited theorem does not yet prove

The generic normality zig-zag theorem cannot be quoted immediately.

- Its polynomial degree vector is unrestricted, whereas the present source
  uses a symmetric four-dimensional box.
- The factors `(1+w)^(i+j)s^(i-j)` link different formal-series columns;
  they must be encoded in the approximation matrix without enlarging the
  coefficient space.
- Van der Poorten explicitly warns that natural multivariable
  specializations can be degenerate even when a nearby generic system is
  normal.
- Existence of a zig-zag alone gives no slope bound; the path must enter the
  region `T>=epsilon_N L^2` infinitely often.

Thus the literature supplies the right algebraic machine and permits the
fixed-center weakening, but the genericity and slope extraction remain
named proof obligations.

## 7. Research consequence

The current anchor program should no longer aim first at the universal
statement

```text
kernel nonzero => anchor independent for every (L,N,T).
```

The minimal sufficient statement is the existence of a fixed-center normal
zig-zag with quadratic jet slope.  This is both closer to classical
Hermite--Padé theory and quantitatively sufficient for the arithmetic
contradiction.
