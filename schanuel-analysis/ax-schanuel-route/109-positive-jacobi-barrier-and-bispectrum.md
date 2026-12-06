# The positive-Jacobi barrier and the Hahn bispectrum

## 1. Universal edge-weight positivity is false

Note 108 suggested strengthening the terminal statement from the centered
Hahn coefficients to arbitrary positive Jacobi coefficients.  This is false
already for `L=2`.

### BARRIER UNIVERSAL-POSITIVE-JACOBI-DETERMINANT

The exact integer checker `sample-positive-jacobi-terminal.py` multiplies
each order-`q` row by `q!`, constructs the two parity blocks over `Z`, and
computes their determinants with FLINT.  Positive integer weights give all
four possible sign profiles.  Examples include

```text
(20,5,18,4)  -> (-,-),
(9,6,5,18)   -> (-,+),
(8,14,16,13) -> (+,-),
(2,3,2,20)   -> (+,+).                           (1.1)
```

The positive cone is connected, so the sign changes also force singular
positive Jacobi operators between these examples.  Entrywise positivity,
perfect matching, and one-dimensional Hahn-walk total positivity therefore
do not imply the coupled terminal determinant.

The degree-one identity of note 108 remains true, but its proposed
all-positive-weight extrapolation is superseded.  For `L=2`, the centered
Hahn weights, after common multiplication by `35`, are

```text
(70,49,36,20),                                   (1.2)
```

and their exact parity sign profile is `(-,+)`.

## 2. The extra Hahn difference spectrum

The actual coefficients are distinguished by a second spectral equation.
Put `N=2L`, use the uncentered node `x=a+L`, and define

```text
A(x)=(x+1)(x-N),       C(x)=x(x-N-1),            (2.1)
(D_N f)(x)=A(x)f(x+1)-(A(x)+C(x))f(x)+C(x)f(x-1). (2.2)
```

Boundary terms vanish at `x=0,N`.  The operator is self-adjoint for the
uniform measure on `0,...,N`.

### THEOREM 2.1 -- HAHN-BISPECTRAL-EQUATION

For the degree-`k` Hahn polynomial,

```text
D_N p_k=k(k+1)p_k.                               (2.3)
```

This is the specialization `alpha=beta=0` of DLMF 18.22.9--18.22.11.
Thus the special Jacobi weights are accompanied by the simple quadratic
difference spectrum `k(k+1)`, a structure absent for arbitrary positive
weights.

## 3. Exact transfer to the exponential kernel

In centered coordinates, set `c=L(L+1)`.  Direct expansion gives

```text
A=a^2+a-c,       C=a^2-a-c.                      (3.1)
```

For the kernel `exp(ax)`,

```text
D_N exp(ax)=H_(L,x) exp(ax),                     (3.2)
H_(L,x)=2(cosh(x)-1)(partial_x^2-c)
        +2sinh(x)partial_x.                      (3.3)
```

### Proof

Substitute (3.1) into (2.2), factor out `exp(ax)`, and replace multiplication
by `a,a^2` with `partial_x,partial_x^2`.  The even and odd shift terms become
`2(cosh x-1)` and `2sinh x`.

Consequently the discrete Hahn transform

```text
Phi_k(x)=sum_(a=-L)^L p_k(a)exp(ax)/||p_k||^2    (3.4)
```

satisfies the differential equation

```text
H_(L,x) Phi_k=k(k+1)Phi_k.                       (3.5)
```

## 4. Corrected target

### REFINED TARGET HAHN-BISPECTRAL-TERMINAL-INTERTWINER

Use (3.2) independently in the two frequency coordinates to filter the
terminal matrix by the simple joint spectrum

```text
(k(k+1), l(l+1)).                                (4.1)
```

Construct row operators, compatible with the Newton amplitude depth and the
central angular quotient, whose leading symbols separate these joint
eigenvalues.  The resulting diagonal blocks should be confluent
Vandermonde matrices in (4.1).

This target uses exactly the special information required by the barrier in
Section 1.  Positivity remains useful for controlling the resulting diagonal
orientation, but is no longer asserted to prove regularity by itself.

Note 113 shows that direct scalar conjugation is not filtered.  Notes
114--116 replace it with a jet-kernel sign-regularity theorem plus an
amplitude-compensated Ferrers elimination.
