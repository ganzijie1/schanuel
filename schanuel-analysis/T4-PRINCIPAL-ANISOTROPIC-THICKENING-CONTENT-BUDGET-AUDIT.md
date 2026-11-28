# Principal anisotropic thickening content budget

Date: 2026-11-27

## 1. Verdict

For a fixed principal relation in two variables, the integral cost of the
normal direction is governed by the normal degree, not by the much larger
tangential degree.  A fixed unimodular integral change of coordinates is
enough to write

```text
f(U,V)=c V^d+sum_(k<d) a_k(U)V^k,       c in Z-{0}.       (1.1)
```

Here `d,c` and the polynomials `a_k` are fixed before the Roy parameter
`N`.  For a coefficient box `deg_U<=A, deg_V<=B`, depth `H`, and a
selected exterior packet of rank `r`, both ordinary normal reduction and
the `f`-adic layer readout can be cleared with logarithmic operator loss

```text
O_f(r(B+dH) log(A+B+H+2)).                               (1.2)
```

With the active parameters

```text
B=N^(3/5+o(1)),  H,r=N^(33/50+o(1)),  u=27/20,
```

the exponent in (1.2) is

```text
rho+max(t1,rho)=2rho=33/25 < 27/20=u,                    (1.3)
```

with margin `3/100`.  Thus the fixed-principal normal-form, Smith-content
and layer-readout charge is subcritical on the selected theta packet.  No
factor `A r` or full Hilbert-rank multiplier is present.

This closes one part of `HigherInfinitesimalConormalReturn`: the rational
principal thickening can be placed on a controlled integral lattice and its
selected exterior content returned within budget.  It does not construct
the literal four-face comparison, the actual T2 weighted metric, analytic
minor, or product-formula return.

## 2. Why only the normal degree is charged

Let `f_D` be the highest homogeneous part of a nonzero integral relation.
There is a primitive integer vector `v=(a,b)` with `f_D(v)!=0`: primitive
integer directions are infinite, whereas a nonzero binary homogeneous form
has only finitely many projective zeros.  Complete `v` to a matrix in
`GL_2(Z)` and use its second column as the new `V` direction.  The
coefficient of the highest `V` power is the fixed nonzero integer
`c=f_D(v)`.  Thus (1.1) requires no coordinate denominator and applies to
every fixed nonzero two-variable principal relation.

Reduction of `V^j`, `j>=d`, uses

```text
c V^j=-sum_(k<d) a_k(U)V^(j-d+k).                        (2.1)
```

Every step lowers the `V`-degree and divides by the fixed integer `c`.
At most `B` steps are needed for a box of normal degree `B`.  The
`U`-degree grows by at most `O_f(B)`, while the common denominator
divides `c^B`.  Fixed-rule path counting gives

```text
log ||NF_f||_1 + log den(NF_f)
  =O_f(B log(A+B+2)).                                    (2.2)
```

The important point is that multiplying by `U^i` shifts every rule without
adding reduction steps.  Hence the tangential cutoff `A` enters only
logarithmically through the ambient dimension and coefficient convolution.

## 3. Exact f-adic layer lattice

Over `Q[U]`, the `Hd` vectors

```text
f^h V^k,       0<=h<H, 0<=k<d                            (3.1)
```

form a basis of the polynomials of `V`-degree below `Hd`.  Ordered by
`hd+k`, their coefficient matrix is triangular with diagonal entry `c^h`
repeated `d` times.  Therefore

```text
det L_(d,H)=c^(d H(H-1)/2).                              (3.2)
```

Successive block back-substitution clears the inverse by
`c^(d(H-1))`; the coarse exponent is sufficient and uniform in the lower
coefficients.  Including the normal reduction (2.1), a selected vector has
inverse/readout denominator dividing `c^(B+d(H-1))` and logarithmic
operator norm `O_f((B+dH)log(A+B+H+2))`.

For an `r`-fold exterior packet, singular-value or minor clearing multiplies
this maximum loss by `r`, giving (1.2).  We deliberately do not charge the
determinant of a full basis repeated over all `A+1` tangential monomials:
the proof needs only the selected rank-`r` exterior image.  Conversely,
silently replacing this selected-packet estimate by a full-lattice
determinant would reintroduce a fatal rank multiplier.

## 4. Relation to the theta map

For

```text
Theta_H(P)=sum_(h<H) f^h (D^hP)(V,3) mod f^H,            (4.1)
```

the operator-Vandermonde theorem already proves the required rational rank
on the principal model.  Sections 2--3 add the missing finite-place content
estimate for the selected exterior packet.  The forward `U`-halo is
`A+O_f(B+dH)`; since `A=N^(6/5+o(1))`, this does not alter the leading
tangential exponent.

Ordinary projection to `S/(f)` still kills every positive layer.  The
controlled readout here is the relative `f`-adic/conormal layer readout,
not ordinary evaluation.  Consequently the remaining theorem is narrower:

```text
PrincipalMovingWeightedReturn:
  identify the controlled layer lattice with the literal moving
  production/conormal/four-face endpoint;
  transport the same Roy-small rank-r packet;
  compare its exterior norm with the actual T2 weighted Gram;
  return a nonzero arithmetic determinant without projecting away h>0.
```

## 5. Status

```text
fixed-principal anisotropic normal-form denominator       PROVED;
exact f-adic layer determinant                            PROVED;
selected rank-r exterior content bound                    PROVED;
active exponent 2rho=33/25<u=27/20                       PROVED;
full-Hilbert-rank determinant charged                     FALSE;
principal theta rational rank                             PREVIOUSLY PROVED;
literal four-face moving identification                   OPEN;
actual T2 weighted exterior comparison                    OPEN;
arithmetic product-formula return                         OPEN;
Gate I / Schanuel                                         OPEN.
```

Run

```powershell
python computations/check_t4_principal_anisotropic_thickening_content_budget.py
```

for exact layer determinants, inverse-denominator divisibility, normal-form
denominator checks and the rational exponent ledger.
