# The amplitude Rees parameter as a flat hyperbola family

## 1. Restoring all amplitude orders

Introduce a parameter `lambda` in the amplitude units:

```text
(1+t)^|e|(2+t)^r
 -> (1+lambda t)^|e|(2+lambda t)^r.             (1.1)
```

The coefficient of `lambda^h` is exactly amplitude order `h`.  Thus the full
terminal family is

```text
M_full(lambda)=sum_(h>=0) lambda^h A_h,          (1.2)
```

and the pencil of note 131 is its two-jet

```text
M_<=2(lambda)=A_0+lambda A_1+lambda^2 A_2.       (1.3)
```

## 2. Exact family coordinates

Define

```text
R_lambda=t(2+lambda t),
U_lambda=z(1+lambda t),
V_lambda=(1+lambda t)/z.                         (2.1)
```

Then

```text
U_lambda V_lambda=1+lambda R_lambda.             (2.2)
```

Let

```text
a_lambda(R)
 =[1-(1+lambda R)^(-1/2)]/lambda,                (2.3)
```

where the removable value at `lambda=0` is `R/2`.  On the formal branch at
`t=0`,

```text
a_lambda(R_lambda)=t/(1+lambda t),               (2.4)
```

and hence

```text
tz=a_lambda(R_lambda)U_lambda,
t/z=a_lambda(R_lambda)V_lambda.                  (2.5)
```

All identities are exact.

## 3. Global column form over the family

For `e>=0`, the full amplitude column is

```text
U_lambda^e R_lambda^r
 tanh(a_lambda(R_lambda)U_lambda/2)^k
 tanh(a_lambda(R_lambda)V_lambda/2)^ell.         (3.1)
```

For `e<=0`, replace `U_lambda^e` by `V_lambda^(-e)`.  Indeed,

```text
z^e t^r(1+lambda t)^|e|(2+lambda t)^r
```

is exactly the displayed monomial prefactor in the corresponding chamber.

At `lambda=1`, this is the global hyperbola normal form of note 129.  At
`lambda=0`,

```text
R_0=2t,       U_0=z,       V_0=z^(-1),
U_0V_0=1,       a_0(R)=R/2.                      (3.2)
```

Thus `A_0` is the special fibre kernel on the Laurent torus.

### THEOREM 3.1 -- FLAT HYPERBOLA DEGENERATION

The amplitude Rees family lives on

```text
Spec K[lambda,R,U,V]/(UV-1-lambda R).            (3.3)
```

It is flat over `K[lambda]`, and every geometric fibre is smooth.  The
Smith strings of note 131 measure failure of the selected finite terminal
jet functionals to remain transverse at the special fibre; they do not come
from a singularity of the ambient hyperbola.

### Proof

The defining polynomial is monic in the product `UV` and the quotient is
torsion-free over `K[lambda]`, hence flat.  A singular point would require

```text
U=V=lambda=0,
```

which contradicts `UV-1-lambda R=0`.

## 4. Relation to the cutoff-two calculation

The exact family contains amplitude terms `A_h` for `h>=3`; the cutoff-two
pencil deliberately discards them.  Therefore long Smith strings of
`M_<=2` must not be identified automatically with the Smith strings of
`M_full`.  They prove that repeated use of the first two deformation maps
eventually removes all special-fibre modes in the computed degrees.

There are now two possible all-degree strategies.

1. Prove directly that the two-jet is transverse for every `L`, using the
   parity-block Koszul complex of note 132.
2. Use the flat family (3.3) to prove the full matrix is transverse and use
   the mod-3 valuation filtration to show that terms `h>=3` cannot cancel
   the leading determinant at `lambda=1`.

The second strategy uses more geometry and may require a weaker explicit
Smith classification.  In both strategies, generic nonvanishing in
`lambda` is insufficient: the specialization `lambda=1` must be controlled.

