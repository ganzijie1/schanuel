# The cutoff-two block-Jacobi symbol

## 1. Normalized tanh factors

Use the global hyperbola coordinates of note 129 and write

```text
X=tanh(a(R)U/2),       Y=tanh(a(R)V/2),
a(R)=1-(1+R)^(-1/2).                              (1.1)
```

The exact formal expansions through relative radial order two are

```text
4X/(RU)=1-3R/4+(5/8-U^2/48)R^2+O(R^3),
4Y/(RV)=1-3R/4+(5/8-V^2/48)R^2+O(R^3).           (1.2)
```

The `U^2` and `V^2` terms come from the cubic term of `tanh`; all lower
corrections are radial scalars.

## 2. A whole spectral packet

Put `n=k+ell`.  Raising (1.2) to the powers `k,ell` gives

```text
4^n X^k Y^ell/(R^n U^k V^ell)
 =1-3n R/4
  +{n(9n+11)/32-(kU^2+ell V^2)/48}R^2
  +O(R^3).                                         (2.1)
```

Therefore a positive-chamber column of note 129 has the form

```text
4^(-n) R^(r+n) U^(e+k)V^ell
 times [the bracket in (2.1)],                     (2.2)
```

and the negative chamber has the identical expression with its natural
leading Laurent monomial.

### THEOREM 2.1 -- CUTOFF-TWO FIXED ANGULAR BANDWIDTH

Relative radial orders zero and one preserve the angular eigenvalue of

```text
J=U d/dU-V d/dV.
```

At relative order two, the only non-diagonal terms are

```text
-(k/48)U^2,       -(ell/48)V^2.                  (2.3)
```

They change the `J` eigenvalue by `+2` and `-2`, respectively.  Hence the
cutoff-two terminal symbol is block tridiagonal after angular weights of one
fixed parity are ordered consecutively.  Its angular bandwidth is independent
of `L`.

### Proof

Equation (1.2) follows by substituting

```text
a(R)/2=R/4-3R^2/16+5R^3/32+O(R^4)
```

into `tanh(s)=s-s^3/3+O(s^5)`.  The quadratic power expansion gives

```text
k(5/8-U^2/48)+ell(5/8-V^2/48)
 + binomial(n,2) 9/16,
```

whose scalar part is `n(9n+11)/32`.  Finally `J(U^2)=2U^2` and
`J(V^2)=-2V^2`.

## 3. The degree-two covariant

On Laurent monomials define

```text
C_2=U^3 d/dU+V^3 d/dV.                           (3.1)
```

Then

```text
C_2(U^k V^ell)=k U^(k+2)V^ell+ell U^k V^(ell+2), (3.2)
```

so the non-scalar second radial symbol in (2.1) is `-C_2/48`.

It is important that `C_2` raises homogeneous degree by two.  It is not an
endomorphism of one fixed `Sym^n` string, so the ordinary Krawtchouk
diagonalization cannot be applied to it directly.  The candidate finite
Jacobi operator is obtained only after composing `C_2` with the Koszul
truncation and Gorenstein reflection maps of note 64.  That composition is
an endomorphism of the terminal relative complex.  Identifying its blocks
with Hahn/dual-Hahn operators remains a target, not a consequence of (3.2).

Representation-theoretically, `C_2` is a degree-two binary-form covariant.
Its decomposition between adjacent symmetric powers is controlled by
Clebsch--Gordan maps.  This explains why a block Hahn operator is plausible,
but it does not prove the required spectrum.

This supplies a structural explanation for the experimental fact from note
127 that amplitude cutoff two already has full rank through `L=5`: cutoff
zero supplies the collision diagonal, while the first genuinely angular
covariant appears exactly at relative radial order two.

The rank observation is evidence, not yet an all-`L` consequence of
Theorem 2.1.

## 4. Remaining all-degree step

### TARGET JACOBI-QUOTA-NONVANISHING

Identify the terminal quota comb with the boundary conditions of the finite
tridiagonal operator (3.2), including the odd Veronese two-component sector,
and prove that zero is absent from every required truncated block.

There are two equivalent proof formats.

1. Compute the continuant and identify it with a Hahn/dual-Hahn value whose
   parameters lie outside its zero set.
2. Use the Koszul--Gorenstein pairing of note 64 to conjugate the block to a
   positive Hodge Laplacian on the terminal relative complex.

The first format is more explicit; the second is better suited to the final
anchor pairing.  Either must also prove compatibility with the actual
filtered terminal rows, not only with the symbol complex.
