# Six-term circuit-lattice transfer gate

## 1. Purpose

Mahler/Ronkin curvature becomes relevant to the two logarithm labels only
after coefficient rescalings have been divided out integrally.  This note
constructs the smallest three-variable support with two coefficient moduli,
attaches those moduli exactly to `log(2),log(3)`, and separates that closed
lattice calculation from the still-open regulator and theta/Roy steps.

## 2. The support and its saturated circuit lattice

Take the six exponent vectors

```
a0 = (0,0,0),  a1 = (1,0,0),  a2 = (0,1,0),
a3 = (0,0,1),  a4 = (1,1,0),  a5 = (1,0,1).
```

Let `A` be the `4 x 6` matrix whose columns are `(1,ai)`.  It has rank four,
and its maximal minors have gcd one.  Hence `coker(A)` is torsion free and
the integral relation lattice is saturated of rank two.  A primitive basis is

```
r1 = (1,-1,-1, 0,1,0),
r2 = (1,-1, 0,-1,0,1).
```

The two identities are the parallelogram circuits

```
a0 + a4 = a1 + a2,   a0 + a5 = a1 + a3.
```

Thus this support has exactly the required coefficient-moduli dimension
`6-(3+1)=2`, with no hidden finite quotient.

## 3. Exact Kummer attachment

Put coefficients `(1,1,1,1,2,3)`, so

```
P(X,Y,Z) = 1 + X + Y + Z + 2XY + 3XZ.
```

The two invariant circuit monomials are

```
z1 = c0*c4/(c1*c2) = 2,
z2 = c0*c5/(c1*c3) = 3.
```

Equivalently, if `E` is the `6 x 2` matrix of prime exponents of the
coefficients at 2 and 3, then

```
C = [r1; r2] E = I_2.
```

Therefore the logarithmic moduli are exactly `(log(2),log(3))`; the label
comparison is saturated, has index one, and introduces neither an auxiliary
prime nor a discriminant factor.  A change of primitive circuit basis acts
by `GL_2(Z)`, so the absolute comparison index is intrinsic.

## 4. What Ronkin positivity would and would not prove

The coefficient Ronkin/Mahler Hessian has a four-dimensional nullspace from
overall and variable rescaling.  Its only potentially useful part is the
form descended to the above circuit quotient.  If that descended form is
finite and positive definite at `(2,3)`, it gives a genuine analytic
rank-two form directly on the two desired logarithm directions.  Unlike the
simplex examples, this is not a fake variation killed by torus rescaling.

This still does not furnish a Schanuel terminal.  The real Hessian is not
automatically an integral weight-three motivic polarization.  One must still
construct, on this same polynomial family:

1. two integral regulator or height classes whose real comparison is the
   descended Hessian;
2. a canonical all-place normalization, including the 2- and 3-adic terms;
3. a positive rank-two owner form and its integral discriminant;
4. a strict inequality after every comparison and return cost; and
5. a theta/Roy consumer that uses these same classes.

Without these steps, numerical positivity is evidence for a mechanism, not
a transcendence theorem.

## 5. Rank-two transfer inequality

Suppose a future construction supplies an integral positive owner form `Q`
of rank two and an integral label comparison `C`.  Then

```
lambda_min(C^T Q C)
    <= sqrt(det(C^T Q C))
     = abs(det C) * sqrt(det Q).
```

For the present circuit attachment `C=I_2`.  Consequently there is no
circuit-index loss to blame or exploit: strict gain must come from a genuine
all-place normalization of `Q` whose return cost is smaller than
`sqrt(det Q)`.  Real whitening, coefficient reparametrization and repeated
copies cannot supply that rebate.

## 6. Status

Closed: minimal six-term support, saturated circuit lattice, exact
`log(2),log(3)` attachment, and unit comparison index.

Open: finiteness and positivity of the descended Hessian at the stated
point; motivic ownership; integral all-place height; strict normalized
surplus; theta/Roy attachment.

