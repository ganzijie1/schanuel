# Simultaneous tanh gauge on the completed cone

## 1. Global spectral monomialization

Use the completed cone

```text
Rhat=K[[A,B,C]]/(AC-B^2)                         (1.1)
```

and `W(T)=2tanh(T/2)` from note 123.  Define

```text
Psi_0(A)=W(A),
Psi_0(C)=W(C),
Psi_0(B)=B sqrt(W(A)/A) sqrt(W(C)/C).            (1.2)
```

### THEOREM 1.1 -- SIMULTANEOUS-TANH-CONE-GAUGE

The map `Psi_0` is a continuous filtered automorphism of `Rhat` with
identity associated graded.  On the Veronese cover it is

```text
(x,y)->(kappa(x),kappa(y)),                      (1.3)
```

and it is the commuting composition of the lower and upper tanh gauges of
note 123.

### Proof

The cone relation is preserved because

```text
Psi_0(B)^2
 =B^2 W(A)W(C)/(AC)=W(A)W(C)
 =Psi_0(A)Psi_0(C).                              (1.4)
```

Both one-variable substitutions are invertible and the factor multiplying
`B` is a unit.  This gives the inverse and the filtered assertions.  On the
cover, squaring (1.3) gives the images of `A=x^2` and `C=y^2`, while their
product gives the image of `B=xy`.  The two coordinate substitutions
commute.

## 2. Exact effect on the finite modules

The rectangle ideal is unchanged as an ideal:

```text
(kappa(x)^(L+1),kappa(y)^(L+1))
 =(x^(L+1),y^(L+1)),                             (2.1)
```

because `kappa(x)/x` and `kappa(y)/y` are units.  Thus the parity Koszul
resolution and its finite Gorenstein quotient are carried to themselves up
to rescaling the generators by units.

After the Hahn source change of note 120, the two frequency factors are

```text
W(A)^k W(C)^l,       0<=k,l<=N.                 (2.2)
```

Applying `Psi_0^(-1)` sends (2.2) exactly to

```text
A^k C^l.                                         (2.3)
```

Hence the entire finite spectral rectangle is globally monomialized; no
lower/upper overlap determinant remains in the frequency box.

## 3. Why this is not yet saturation

On the cover, the two amplitude generators are

```text
U=z(1+t)=x(1+xy)/y,
V=(1+t)/z=y(1+xy)/x.                            (3.1)
```

They are sections of opposite angular line bundles and contain `x/y` or
`y/x`.  Neither pair is simultaneously regular at both boundary charts of
the cone.  The simultaneous gauge sends them to deformed sections with the
same leading divisors; it does not turn the amplitude rectangle into an
ordinary polynomial rectangle in `A,C`.

### BARRIER GLOBAL-GAUGE-DOES-NOT-SPLIT-AMPLITUDE

Global spectral monomialization (2.3) does not imply that the full source
is a tensor product of two polynomial boxes.  The remaining finite-source
problem is precisely the interaction of the monomial frequency rectangle
with the two amplitude line-bundle charts and the vertex.

Notes 121--122 give the two local power kernels and simplex coordinates;
note 124 proves their overlap is unipotent.  Thus the simultaneous gauge
closes the spectral compatibility question while leaving the local
simplex minor of note 126 as the genuine obstruction.

