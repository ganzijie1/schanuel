# Radial jet compression

## 1. One arithmetic vector field detects scalar multiplicity

Let

```text
D_i=partial_(x_i)+y_i partial_(y_i)
```

and define the rational algebraic vector field

```text
R=sum_(i=1)^m x_i D_i.
```

For a polynomial `P`, put

```text
f_P(t)=P(t c,exp(t c)).
```

The chain rule gives the exact identity

```text
(R P)(t c,exp(t c))=t f_P'(t).
```

Therefore

```text
(R^j P)(k c,exp(k c))=(t d/dt)^j f_P(t)|_(t=k).
```

For `k>=1`, the operators `(t d/dt)^j`, `0<=j<T`, and the ordinary
derivatives `d^j/dt^j`, `0<=j<T`, are related by a triangular Stirling
matrix with nonzero diagonal entries `k^j`. Hence:

### LEMMA 1.1

The conditions

```text
(R^jP)(k c,exp(k c))=0,  0<=j<T,
```

are equivalent to a zero of order at least `T` of `f_P` at `k`.

Thus the full collection of `binom(T+m-1,m)` partial jets used in note 43
can be replaced by only `T` iterates of one vector field.

## 2. Compatibility with integer dilation

For

```text
phi_k(P)(x,y)=P(kx,y^k),
```

the basic vector fields satisfy

```text
D_i phi_k = k phi_k D_i.
```

Multiplying by `x_i` gives

```text
R phi_k = phi_k R.
```

This exact commutation identity ensures that radial jets can be imposed on
the fixed arithmetic model `W`:

```text
phi_k(R^jP) mod I(W)=0.
```

Evaluation at the exceptional point of `W` then gives Lemma 1.1 at every
integer center.

## 3. Radial relative jet map and dimension bound

Define

```text
J^R_(L,N,T): A_L -> direct_sum_(1<=k<=N,0<=j<T) R_(kL+j)

P |-> (phi_k(R^jP) mod I(W))_(k,j).
```

The filtration index `kL+j` is valid because `R` leaves the Laurent
exponents unchanged and raises the additive box degree by at most one per
application.

### THEOREM 3.1 (radial kernel bound)

If `dim W=r`, then

```text
codim ker J^R_(L,N,T)
 <= C_W sum_(k=1)^N sum_(j=0)^(T-1) (kL+j+1)^r
 <= C_W N T (NL+T+1)^r.
```

### Proof

Each component has rank at most the indicated Hilbert-function value.
Summing the component ranks and applying rank-nullity proves the first
bound; monotonicity gives the second. QED.

For a minimal defect-one counterexample, `r=m-1`. In the regime

```text
T >> NL,
```

the upper bound is asymptotic to

```text
C_W N T^m.
```

Choose a sufficiently small fixed `epsilon>0` and set

```text
T=epsilon L^2/N^(1/m).
```

Then the rank bound is at most a fixed small fraction of
`dim A_L asymp L^(2m)`. The regime condition holds whenever

```text
L >> N^(1+1/m).
```

For example `L=N^(m+1)` gives

```text
T/L asymp N^(m+1-1/m) -> infinity.
```

This is a substantially larger analytic surplus than the full-directional
choice in note 43.

## 4. Restoring nonvanishing with T-flat perturbation

Radial jets control only the scalar direction, so the first perturbation in
note 48 would change the low-order Taylor coefficients at the nodes. Use
instead

```text
h_N(t)=product_(j=0)^N(t-j),
z_w(t)=t c+w h_N(t)^T.
```

At every `k=0,...,N`,

```text
z_w(t)-t c=O((t-k)^T).
```

If `f_P` has a zero of order `T` at `k`, holomorphy of
`F_P(z)=P(z,exp(z))` gives

```text
F_P(z_w(t))-F_P(t c)=O((t-k)^T).
```

Consequently

```text
g_(P,w)(t)=F_P(z_w(t))
```

has the same order-`T` zeros and the same anchor value `P(o)`.

The open-set argument of note 48 still shows that arbitrarily small generic
`w` makes `g_(P,w)` nonzero. On `|t|<=R`, choose

```text
||w|| <= delta (R+N)^(-T(N+1)).
```

Then the perturbation is bounded by `delta`, so

```text
log ||g_(P,w)||_R
 <= h_sigma(P)+C_cLR+O_m(L log(R+2)+L delta+log dim A_L).
```

The very small analytic parameter `w` has no arithmetic height cost.

## 5. Height ledger

The coefficients of `R^j` have logarithmic size

```text
O(j log(L+j+1)),
```

and dilation contributes at most

```text
O((L+j)log N).
```

The target quotient degree is at most `NL+T`, which is `O(T)` in the chosen
regime. Arithmetic Hilbert--Samuel and the slope form of Siegel's lemma
therefore give, conditional on radial anchor consistency,

```text
h(P) <= C_W(T log(T+N+2)+NL).
```

With `L=N^(m+1)` and `T asymp L^2/N^(1/m)`, this is

```text
o(NT log(T/L)).
```

The optimized two-radius gain is of order

```text
NT log(T/(C_cL)),
```

so the radial construction retains a diverging strict margin after all
known height terms.

## 6. The remaining radial anchor theorem

### TARGET RADIAL-ANCHOR

For a fixed-margin parameter sequence satisfying the radial kernel bound,
prove that

```text
ker J^R_(L,N,T)
```

contains a polynomial `P` with `P(o)!=0`, after removing the bad centers
for which `o in [k]W`.

This is strictly narrower than `RELATIVE-FISCHLER`: only powers of one
arithmetic vector field occur. It is also quantitatively more favorable,
because the permissible order is `T asymp L^2/N^(1/m)`.

## 7. Exact log-product evidence

For the curve `W_a` of note 47, the radial matrix can be written explicitly
using

```text
R(x_1^i x_2^j y_1^u y_2^v)
 =(i+j)x_1^i x_2^j y_1^u y_2^v
 +u x_1^(i+1)x_2^j y_1^u y_2^v
 +v x_1^i x_2^(j+1)y_1^u y_2^v.
```

The exact finite-field checker is

```text
tools/check-logproduct-radial-anchor.py.
```

At the prime `1000003`, it verified anchor rank gain one in every tested
nonzero-kernel case, including

```text
(L,N,T)=(2,2,7):  dim kernel=87,
(L,N,T)=(3,2,12): dim kernel=392,
(L,N,T)=(3,3,10): dim kernel=340.
```

These orders are already much larger than `L`, and the restriction rows
have internal dependencies. The computation is evidence for
`RADIAL-ANCHOR`, not a proof for unbounded parameters.

## 8. Conditional closure

`RADIAL-ANCHOR`, the height estimate above, the T-flat nonvanishing
perturbation, and note 42 yield a contradiction to a minimal defect-one
counterexample. Therefore the full Schanuel route may now be reduced to the
one-vector-field radial anchor theorem, provided its subgroup/collision
alternatives are shown to descend to smaller arity.
