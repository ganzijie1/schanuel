# Signed near-return amplification

## 1. A near return of the exponential orbit

Let `M>=2`.  Dirichlet approximation applied to `log(2)/log(3)` gives
integers `m,n`, not both zero, such that

```text
|m|+|n|=O(M),
0<|zeta|=|m log 2+n log 3|=O(1/M).                 (1)
```

The nonvanishing in `(1)` is elementary unique factorization.  Necessarily
one of `m,n` is negative.  This is why the usual nonnegative Roy grid does
not see the near return.

## 2. Schwarz gain from the exact origin zero

Let

```text
f(z)=P(z,exp z),
sup_(|z|<=R)|f(z)|<=exp(-U),
ord_0(f)>=T.
```

Writing `f(z)=z^T h(z)`, the maximum principle gives

```text
sup_(|z|<=R)|h(z)|<=exp(-U)R^(-T).                 (2)
```

For `|zeta|<R/2` and `0<=k<T`, Leibniz and Cauchy applied to `h` give

```text
|f^(k)(zeta)|
 <= exp(-U) R^(-T) |zeta|^(T-k)
    * exp(O(k log(T+1)+k log(R/(R-|zeta|)))).      (3)
```

The deliberately coarse error in `(3)` is `o(U)` for `k<=N^s0` under the
standard exponents.  Combining `(1)`--`(3)`, with `R` comparable to `M`,
produces the main extra term

```text
-T log(R/|zeta|) <= -(2s1+o(1))T log N.            (4)
```

The origin integrality argument can use the radius instead of discarding
it.  Cauchy's inequality shows exact vanishing while

```text
log(k!)-k log R-U<0.
```

Hence one may take, for any fixed `epsilon>0`,

```text
T=(1-epsilon)U/log(U/R)
  =(1-epsilon+o(1))U/((u-s1)log N).                (5)
```

Equations `(4)` and `(5)` give an additional decay

```text
exp(-(2s1/(u-s1)-o(1))U).                          (6)
```

For `(s1,u)=(0.7,1.3)`, the coefficient in `(6)` is `7/3`.

## 3. Denominators are lower order

At the target point `(x,y)=(log 2,log 3)`, define

```text
q_(m,n,k)(X,Y)=D^kP(mX+nY,2^m 3^n).
```

Then `q_(m,n,k)(x,y)=f^(k)(zeta)`.  If `deg_W(P)<=B`, multiplication by

```text
Q_(m,n)=2^(B max(-m,0)) 3^(B max(-n,0))            (7)
```

makes every coefficient of every `q_(m,n,k)` integral; differentiation by
`D` does not increase `W`-degree.  Its logarithmic cost is

```text
log Q_(m,n)=O(BM)=O(N^(t1+s1))=O(N^1.2)=o(N^u).   (8)
```

Thus all `k<=N^s0` jets at the same signed near-return point retain the
critical improvement `(6)` after denominator clearing, because

```text
k log T=O(N^s0 log N)=o(N^u).
```

### A packet of near returns

The construction is not limited to one point.  Choose an integer `L` and
apply Dirichlet with denominator bound `Q=M/L`.  It gives a base pair
`(m,n)` with size `O(Q)` and `|zeta|=O(1/Q)`.  For `1<=ell<=L`, the multiples

```text
(ell*m,ell*n),   zeta_ell=ell*zeta
```

all have coefficient size `O(M)` and

```text
|zeta_ell|=O(L^2/M).                            (9)
```

Consequently, whenever `L=N^a` with `a<s1/2`, there are `N^a` distinct
signed shifts tending to zero.  The denominator bound `(8)` is unchanged,
while the Schwarz bonus at every point in the packet is

```text
exp(-(2(s1-a)/(u-s1)-o(1))U).                  (10)
```

This gives a two-index family of `N^(a+s0)` small values indexed by
`(ell,k)`.  They are not automatically independent directions; that is a
Smith--Plucker rank question, not a counting consequence.

## 4. What this changes

Previous determinant attempts had only one exceptionally small ordinary
Taylor functional.  The signed return supplies `N^s0` consecutive small
`D`-jets at one arithmetic point, with a common denominator of lower order
and a strict critical-scale Schwarz bonus.

This is not yet a Schanuel proof, and the distinction between `D`-jets and
ordinary Taylor columns is essential: many small generators can still be
small under the same rank-one evaluation functional.  The remaining exact
question is whether these consecutive jets occupy multiple independent
primitive directions after reduction modulo a hypothetical relation
`G(log 2,log 3)=0`, or whether the confluent determinant and certificate
height consume the whole gain.  Since `(6)` improves a leading constant but
not the power `N^u`, it closes only an argument already sharp at exponent
`u`; it cannot repair a supercritical power loss by itself.
