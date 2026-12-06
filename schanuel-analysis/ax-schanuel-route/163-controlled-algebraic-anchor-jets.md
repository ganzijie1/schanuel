# Controlled algebraic anchor jets and their analytic boundary

## 1. One-coordinate confluent system

Put

```text
d=(L+1)(2L+1).                                  (1.1)
```

The one-coordinate exponential-polynomial space is

```text
E_L=span_K{x^a exp(nu x):
           0<=a<=L, -L<=nu<=L}.                 (1.2)
```

### THEOREM 1.1 -- ONE-POINT CONFLUENT UNISOLVENCE

The Taylor map

```text
E_L -> K^d,
f |-> (f^(j)(0))_(0<=j<d)                      (1.3)
```

is an isomorphism.

### Proof

For each distinct node `nu`, the functions

```text
exp(nu x), x exp(nu x),...,x^L exp(nu x)
```

form the standard multiplicity-`L+1` block of a confluent exponential
Vandermonde system.  Its Wronskian at zero is, up to nonzero factorials,

```text
product_(mu<nu)(nu-mu)^((L+1)^2),               (1.4)
```

which is nonzero because the integer nodes are distinct.

## 2. Tensor anchor jets

For `m` coordinates the finite source restricts on the exponential graph to
the tensor product `E_L^(tensor m)`.  Let

```text
D_i=partial_(x_i)+y_i partial_(y_i).            (2.1)
```

At the identity `o=(0,1)`, `D^alpha P(o)` is the ordinary mixed Taylor
coefficient of `P(x,exp(x))`, up to `alpha!`.

### THEOREM 2.1 -- CONTROLLED ALGEBRAIC ANCHOR JET

For every nonzero finite-source polynomial `P`, there is a multi-index
`alpha` such that

```text
0<=alpha_i<d,
|alpha|<=m(d-1),
D^alpha P(o)!=0.                                (2.2)
```

If `P` has coefficients in a number field `K`, this value belongs to `K`.

### Proof

Tensoring the isomorphisms (1.3) shows that the functionals

```text
P |-> D^alpha P(o),       0<=alpha_i<d,          (2.3)
```

form a basis of the dual of the full source box.  Therefore they cannot all
vanish on a nonzero `P`.  The order and coefficient-field statements are
immediate.

### COROLLARY 2.2 -- NONZERO JET ON EVERY NONZERO KERNEL

For any linear jet map `J_L` with nonzero kernel, there are

```text
0!=P in ker J_L,       alpha_i<d,
D^alpha P(o)!=0.                              (2.4)
```

Thus the affine system obtained by normalizing this anchor jet to one is
consistent.  The inhomogeneous Siegel argument of note 45 applies with the
additional row height

```text
O(|alpha| log(L+|alpha|+1)).                    (2.5)
```

## 3. Fixed-center scale

In the fixed-center regime of note 54,

```text
T asymp epsilon_N L^2,
d=2L^2+O(L).                                    (3.1)
```

Hence (2.2) gives

```text
|alpha|=O_(m,N,epsilon_N)(T).                   (3.2)
```

This proves the algebraic consistency and height part of the controlled
leading-anchor-jet alternative in note 44.  No assumption about whether
`o` belongs to `W` is needed.

## 4. Dual Krylov form

Under the source Gorenstein pairing of note 162, let `A_i` be the adjoint of
`D_i`.  The dual vectors of the anchor jets are

```text
A_1^alpha_1 ... A_m^alpha_m v_(o,L).            (4.1)
```

Theorem 2.1 says that the rectangular Krylov family

```text
0<=alpha_i<d                                    (4.2)
```

is a basis of the source box.  Equivalently, `v_(o,L)` is a cyclic vector
for each tensor confluent frequency operator.  This is the all-arity
algebraic form of the Krawtchouk--Krylov anchor mechanism.

## 5. Analytic barrier

Theorem 2.1 does **not** by itself close the product-formula argument.
The radial kernel gives high-order zeros of

```text
t |-> P(t c,exp(t c))                            (5.1)
```

at the integer centers.  Its first nonzero derivative at zero involves the
transcendental direction `c` and need not be algebraic.  The algebraic jet
in (2.2) generally lies in a different rational direction.

Changing the analytic interpolation curve so that it has that rational
jet at zero while remaining `T`-flat at `1,...,N` has a genuine capacity
cost.  The disk Schwarz bound forces a perturbation with prescribed
nonzero derivative and `T`-fold zeros at the nodes to have boundary norm at
least of the same exponential scale as the multicenter zero saving.  After
composition with exponentials this cost can be larger still.

Therefore the following implication is invalid:

```text
controlled algebraic multijet at o
  => usable algebraic leading coefficient for the scalar radial function.
                                                               (5.2)
```

The separated-identity branch still needs `P(o)!=0`.  In the identity
stratum one needs either a capacity-efficient way to transport the
algebraic jet to the radial curve, or a genuinely multivariate/product
formula that uses (2.2) directly.  This is the remaining analytic part of
the leading-jet alternative in note 44.
