# The first confluent grid ideal and its discrete Wronskian

## 1. Directional differential powers

Let

```text
F(s)=product_(a in S)(s-a),       G(t)=product_(b in S)(t-b),
I=(F(s),G(t)),                    D=alpha partial_s+beta partial_t,
```

where `S` has `n` distinct elements and `(alpha,beta)!=0`.  The ideal of
directional jets of length two on `S^2` is

```text
I_[1]={P : P in I and DP in I}.                            (1.1)
```

This is an ideal: Leibniz shows that both conditions are preserved after
multiplication by an arbitrary polynomial.

## 2. Exact Wronskian presentation

Define

```text
W=beta G'(t)F(s)-alpha F'(s)G(t).                          (2.1)
```

### THEOREM 2.1

Over a characteristic-zero field,

```text
I_[1]=I^2+(W).                                             (2.2)
```

### Proof

The inclusion from right to left is immediate for `I^2`.  Also `W in I`,
and modulo `I` one has

```text
DW=alpha beta G'F'-alpha beta F'G'=0,                     (2.3)
```

so `W in I_[1]`.

For the reverse inclusion it is enough to compare locally.  Away from the
grid both ideals are the unit ideal.  At a grid point `(a,b)`, put
`u=s-a`, `v=t-b`.  Since the grid is reduced, `F'(a)G'(b)!=0`, and

```text
W=F'(a)G'(b)(beta u-alpha v)+terms of order >=2.           (2.4)
```

Choose regular parameters `x,y` with `D=partial_x` at first order and
`y=beta u-alpha v`.  The local directional-jet ideal is

```text
(y,x^2).                                                   (2.5)
```

On the other hand `I^2` localizes to `(u,v)^2=(x,y)^2`, while (2.4) is a
regular parameter congruent to a unit times `y` modulo `(x,y)^2`.
Consequently

```text
I^2+(W)=(x,y)^2+(y)=(y,x^2).                              (2.6)
```

The two zero-dimensional ideals have identical localizations at every
maximal ideal, proving (2.2). `square`

In particular the quotient has length `2n^2`, as required by the two
functionals `P(a,b),DP(a,b)` at every grid point.

## 3. Leading form and the strict rectangle

The top homogeneous part of the extra generator is

```text
W_top=n s^(n-1)t^(n-1)(beta s-alpha t).                   (3.1)
```

Thus the candidate homogeneous model is

```text
J_1=(s^(2n),s^n t^n,t^(2n),
     s^(n-1)t^(n-1)(beta s-alpha t)).                     (3.2)
```

This already explains the expected scale `T<2n`: the first transverse
Wronskian has degree `2n-1`, one below the ordinary square of the grid
ideal.

There is, however, an audit point.  Equality

```text
gr I_[1]=J_1                                               (3.3)
```

does not follow merely by taking the four displayed leading forms;
S-polynomials involving `W` may add initial generators.  Such additions
help vanishing but can complicate a universal split certificate.  The next
finite algebraic task is to compute a standard basis of (2.2) in a Newton
basis and prove that its rectangle normal monomials include

```text
x^q y^k,             0<=q<2n,       0<=k<n,               (3.4)
```

up to, but not including, the terminal layer where exceptional frame
factors are known to occur.

## 4. Higher confluence suggested by the formula

For

```text
I_[U]={P:D^bP in I for 0<=b<=U},                           (4.1)
```

localization gives `(y,x^(U+1))`.  Hence `I_[U]` is a global directional
differential power of the complete intersection `I`.  Theorem 2.1 says its
first nontrivial correction to the ordinary power is a Wronskian.

This suggests constructing `I_[U]` by successive subresultants or
transvectants of `F,G` and their directional derivatives.  A standard
basis whose `j`-th generator has radial cost near `(j+1)n` would be the
constructive directional-Hermite division required in note 257.

The exact formula (2.2) is therefore the first confluent case of the desired
block recurrence, not yet a proof of universal presaturation for arbitrary
`U`.
