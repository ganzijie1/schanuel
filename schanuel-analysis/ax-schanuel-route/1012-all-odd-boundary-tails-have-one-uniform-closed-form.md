# All odd boundary tails have one uniform closed form

Status: theorem.  Every odd-tail generator in the predicted `4,2` boundary
profile now has an explicit characteristic-zero Hermite-row formula.  This
removes the circular appeal to the transition Hilbert series for the
existence of the higher odd generators.

## 1. Uniform formula

For `m>=0`, put

```text
b_m=2m+1,
h_m=3m+4,
r_m=2m+3.                                         (1.1)
```

Let

```text
T(s,z)=sum_(h>=0)s^hT_h(z),
P(X)=product_(v=0)^(B-1)(X-v),       B=2L+1.      (1.2)
```

Define

```text
R_m^-(z)
 =P(D_z)^r_m [s^h_m](1+sz)^(m+1)T(s,z)
 =P(D_z)^r_m
  sum_(j=0)^(m+1) binom(m+1,j)z^jT_(h_m-j)(z).   (1.3)
```

### Theorem 1.1 -- all odd-tail relations

For every `m>=0` and every `L>=b_m`,

```text
R_m^-(z)=0.                                       (1.4)
```

Angular reflection gives an upper relation `R_m^+=rho R_m^-`.  The two
coefficient recurrences begin in radial relation block

```text
r_m=b_m+2=2m+3.                                   (1.5)
```

The first three cases are

```text
m=0: P^3(T_4+zT_3)=0,
m=1: P^5(T_7+2zT_6+z^2T_5)=0,
m=2: P^7(T_10+3zT_9+3z^2T_8+z^3T_7)=0.          (1.6)
```

The first is the `h=3` coupling of Note 1002; the second is Note 1010.

## 2. Uniform sourcewise proof

A lower-chart spectral source column is

```text
s^beta(1+sz)^e
(exp(s^2z)-1)^U(exp(z)-1)^V,                     (2.1)
```

where, for `beta<=L`,

```text
e=-beta,-beta+2,...,beta.                         (2.2)
```

In (1.3), choose a term `(sz)^k(s^2z)^p`.  Its indices satisfy

```text
beta+k+2p=h_m=3m+4,                               (2.3)
```

and its polynomial degree in `z` is

```text
d=k+p=3m+4-beta-p.                                (2.4)
```

We claim `d<=2m+2=r_m-1` whenever the coefficient is nonzero.

If `beta>=m+2`, this is immediate from (2.4).  Suppose instead
`beta<=m+1`.  The effective binomial exponent after multiplication by
`(1+sz)^(m+1)` is

```text
N=e+m+1>=m+1-beta>=0.                             (2.5)
```

If `d>2m+2`, then `p<=m+1-beta`.  Equations (2.3) and (2.5) give

```text
k-N
 >=3m+4-beta-2p-(beta+m+1)
 =2m+3-2beta-2p
 >=1.                                             (2.6)
```

Hence `k>N`, so the coefficient of `(sz)^k` in the polynomial
`(1+sz)^N` is zero.  This proves the claim.

Finally, `(exp(z)-1)^V` is a linear combination of `exp(vz)` with
`0<=v<B`.  Thus (1.3) is a sum of

```text
z^d exp(vz),       d<r_m,       P(v)=0.           (2.7)
```

The operator `P(D_z)^r_m` has a zero of multiplicity `r_m` at every such
frequency and annihilates (2.7).  This proves (1.4).

## 3. The target odd extreme survives

For `m>=1`, take the target source component

```text
beta=b_m=2m+1,       e=-b_m,       p=0.           (3.1)
```

Then the effective exponent is `-m`, and the selected power is

```text
k=h_m-b_m=m+3.                                    (3.2)
```

Its coefficient is

```text
[x^(m+3)](1+x)^(-m)
 =(-1)^(m+3) binom(2m+2,m+3),                    (3.3)
```

which is nonzero.  Hence (1.3) does not erase the boundary tail it is meant
to represent.  The case `m=0` is the separately verified first coupling.

The former failed ansatz of Note 1011 used layer

```text
2b_m+1=4m+3                                      (3.4)
```

instead of the correct minimal layer `h_m=3m+4`.  The two agree for `m=1`
but diverge from `m=2` onward, explaining exactly why the old coefficient
systems became inconsistent at `b=5`.

## 4. Actual Hermite-row formula

Write

```text
P(X)^r_m=sum_a c_aX^a.                            (4.1)
```

At coefficient shift `q`, (1.3) becomes

```text
sum_(j=0)^(m+1) binom(m+1,j)
 sum_a c_a (q+a)!/q!
 sum_(t=0)^min(h_m-j,q+a-j)
 (-1)^t binom(L+t-1,t)
 ell_(q+a-j-t, h_m-L-q-a).                       (4.2)
```

This is an actual rational Hermite row relation.  Its top term is

```text
(q+r_mB)!/q!
ell_(q+r_mB,h_m-L-q-r_mB).                       (4.3)
```

At relation block `r_m`, the predicted lower boundary width is

```text
c_(r_m)=floor((3r_m+1)/2)=3m+5=h_m+1.            (4.4)
```

Thus (4.3) occupies the last new extreme position, of offset `h_m`; its
upper reflection occupies the opposite position.  They are independent
modulo all earlier-tail and layerwise top symbols.  This is the triangular
reason that each odd block contributes exactly two new minimal chains.

## 5. Verification and consequence

Run

```text
python tools/check-all-odd-tail-formulas.py
```

The checker verifies the sharp degree bound `d=r_m-1`, target survival, and
reflection for `m=0,...,5` at two source sizes each.  It also proves by
literal row-dictionary equality that the `m=0,1` specializations are the
already independently verified first and second odd-tail formulas.

Existence and leading-symbol independence of every odd-tail generator are
therefore closed.  What remains for the complete chart comparison is:

1. construct the source differential expressing all even tails and
   propagated nonminimal odd representatives in terms of consecutive
   `R_m`;
2. prove that these differentials generate every syzygy;
3. tensor this exact chart complex with the frequency-grid and amplitude
   vertex Koszul factors.

The first item is now a finite binomial/Weyl calculation between the explicit
formulas (1.3), rather than an existence problem for unknown higher tails.
