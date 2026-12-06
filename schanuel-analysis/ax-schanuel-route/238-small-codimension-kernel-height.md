# Small-codimension height of the global radial kernel

> **Arithmetic correction (note 271).**  The source-kernel height bounds in
> Sections 1--3 remain valid.  The comparison in Section 4 with a primitive
> terminal Hasse minor omits row-dependent factorial content, so Corollary
> 4.1 does not close the terminal determinant problem.

## 1. An arithmetic kernel lemma

Let `K_0` be a fixed number field, let `E=K_0^N` carry the standard
coordinate lattice, and let

```text
A:E -> K_0^M                                                (1.1)
```

have rank `c`.  Suppose every row of a matrix for `A` has logarithmic
projective height at most `H`.

### THEOREM 1.1 -- DUAL SMALL-CODIMENSION BOUND

For the saturated kernel `L=ker A`,

```text
h_Gr(L)<=c(H+log N+log M)+O_(K_0)(c).                       (1.2)
```

If the ambient lattice is obtained from the standard one by fixed filtered
coordinate-ring gauges of slope `sigma_E`, the last term can be replaced by

```text
O_(K_0)(c)+c sigma_E.                                      (1.3)
```

### Proof

Choose `c` independent rows of `A`.  Their wedge represents the row space.
Hadamard's inequality at every archimedean place and the ultrametric
triangle inequality at every finite place give

```text
h(row(A))<=c(H+log N+log M)+O_(K_0)(c).                    (1.4)
```

With the standard self-dual lattice, Hodge-star duality identifies the
primitive Plucker line of `ker A` with that of the row space.  At finite
places this is the equality between complementary primitive minors; at
infinite places it is the usual exterior-power isometry.  In particular,
there is no error proportional to the ambient rank `N`.  This proves (1.2).
Changing the metric in the `c` complementary directions adds at most
`c sigma_E`, proving (1.3). QED.

The important feature is the factor `c`, rather than `N-c`.  No maximum
slope of an individual first-survival quotient is used.

### THEOREM 1.2 -- IMAGE OF A KERNEL THROUGH A QUOTIENT

Let `pi:B->E` be surjective, put `Z=ker pi`, and let `A:B->F`.  Give
`F/A(Z)` its saturated quotient lattice and quotient norms.  The induced map

```text
A_bar:E -> F/A(Z),       A_bar(pi(b))=A(b) mod A(Z)          (1.5)
```

satisfies

```text
pi(ker A)=ker A_bar.                                       (1.6)
```

If `s:E->B` is a linear section, the local operator norms of `A_bar` are at
most those of `A o s`.  Consequently Theorem 1.1 bounds `pi(ker A)` by the
rank of `A_bar`, with no term involving `dim B`.

### Proof

The class `A_bar(e)` vanishes exactly when `A(s(e))=A(z)` for some `z in Z`.
Then `s(e)-z` lies in `ker A` and maps to `e`; the converse is immediate.
Every saturated quotient projection has local norm at most one, proving the
height assertion. QED.

## 2. Integral matrix for radial conditions

Work in the fixed arithmetic coordinate ring of

```text
E_R(W)=C x G_m^m                                           (2.1)
```

and use its standard-monomial lattice in bidegree `(U,V)`.  Fix integral
Groebner data for the ideals of `C` and `W`, after clearing one constant
denominator depending only on the chosen models.

For a source monomial `x^alpha y^nu`, put `b=|alpha|`.  In the local radial
parameter `u` centered at the identity of the flow,

```text
x^alpha y^nu |-> x^alpha y^nu
                 (1+u)^b exp((nu dot x)u).                 (2.2)
```

The factorial-normalized `q`-th coefficient is

```text
q![u^q](1+u)^b exp((nu dot x)u)
 =sum_(j=0)^min(b,q)
    (q)_j binom(b,j)(nu dot x)^(q-j).                      (2.3)
```

It is an integral polynomial in `x` and `nu`.

### LEMMA 2.1 -- ROW HEIGHT

After reduction to the fixed standard-monomial lattice of `W`, every
coefficient row of all conditions

```text
R^qP|_W=0,       0<=q<T,                                   (2.4)
```

has height

```text
H_A<=C_W(T log(U+V+T+2)+U+V+1).                           (2.5)
```

### Proof

In (2.3),

```text
log |(q)_j binom(b,j)|
 <=O(U+q log(q+1)),                                        (2.6)
```

and expansion of `(nu dot x)^(q-j)` contributes at most
`O(q log(mV+q+1))`.  The fixed Groebner reductions for `C` and `W` are
iterations of finitely many multiplication and reduction matrices.
Coefficient height therefore grows at most linearly in the bidegree
`(U+q,V)`; this is absorbed by the right side of (2.5).  Clearing the fixed
model denominator changes only `C_W`. QED.

Using the `q!`-normalized rows is exactly the divided-power normalization
of notes 176, 228, and 234.  The factorial content is therefore recorded
once, not twice.

## 3. Height of the abundant kernel

Let

```text
A_(U,V,T):B_(U,V) -> F_(U,V,T)                              (3.1)
```

be the matrix formed by all normal-form coefficients in (2.4), and put

```text
K_(U,V,T)=ker A_(U,V,T),
c=rank A_(U,V,T).                                          (3.2)
```

The rank estimate in note 229 gives, in the abundant regime,

```text
c/R=O_W(omega^(-(a+1))),
R=(U+1)(2V+1)^m.                                           (3.3)
```

### THEOREM 3.1 -- SOURCE PLUCKER HEIGHT

The primitive source Plucker line of `K_(U,V,T)` satisfies

```text
h_Gr(K_(U,V,T))
 <=C_W c(T log(U+V+T+2)+U+V+log dim B).                    (3.4)
```

After quotienting by the generic trajectory kernel, the primitive source
pivot coordinate of the terminal image satisfies the sharper estimate

```text
h_Gr(image K)
 <=C_W q(T log(U+V+T+2)+U+V+log R),                       (3.5)
```

where `q=codim_E(image K)<=c` and `dim E=R`.

### Proof

Apply Theorem 1.1 and Lemma 2.1 to (3.1) for (3.4).

For the trajectory quotient choose an additive coordinate `x_1` which is
not identically zero on the direction cone.  The `R` monomials

```text
x_1^b y^nu,       0<=b<=U, |nu_i|<=V                       (3.6)
```

are independent in the envelope coordinate ring and restrict to a basis of
the generic trajectory space.  They give an explicit section of the
trajectory quotient.  Apply Theorem 1.2.  At specialization the diagonal
factors `x_1^b y^nu` have slope `O_W(U+V)`; the symmetric Laurent box
cancels their full determinant, and the complementary `q`-plane costs only
`q O_W(U+V)`.  This is absorbed in (3.5).  No term proportional to `dim B`
occurs. QED.

## 4. Comparison with the analytic gain

Take

```text
V=U^gamma,       gamma>a/(a+1),
T=V U^(1/(a+1))/omega,       omega=U^o(1), omega->infinity. (4.1)
```

Then

```text
log(T/V)=(1/(a+1)+o(1))log U,                              (4.2)
log(U+V+T)=O(log U),                                      (4.3)
(U+V)/T=o(1).                                             (4.4)
```

Let `r=R-q`.  Combining (3.3) and (3.5) gives

```text
h_Gr(K)/(r T log(T/V))
 =O_W(omega^(-(a+1)))+o(1)=o(1).                          (4.5)
```

### COROLLARY 4.1 -- TARGET 5.2 OF NOTE 237

The dual kernel-height estimate of note 237 holds, and the primitive source
pivot height is strictly below the analytic terminal gain.

## 5. Scope of the conclusion

Theorem 3.1 controls the source pivot, while note 237 proves that the
polarized terminal comparison preserves that pivot coordinate after
explicit saturation.  Thus the former partial Schur--Plucker maximum-slope
problem is absent from the intrinsic determinant line.

The remaining assembly is to combine this height bound with the terminal
analytic estimate and the product formula at the bounded-height algebraic
specialization of note 229.  This is carried out separately so that the
analytic normalization and every explicit gauge are audited once.
