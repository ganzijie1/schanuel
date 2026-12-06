# Exact Jacobi spectrum on the coordinate edges

## 1. Edge eigenbasis

On either coordinate edge, use the unimodular basis

```text
B_r(t)=(1+t)^(L-r)(2+t)^r,       0<=r<=L.       (1.1)
```

Define

```text
J_L=-(1+t)(2+t) d/dt+L(2+t).                    (1.2)
```

### THEOREM 1.1 -- EDGE JACOBI DIAGONALIZATION

The operator `J_L` preserves polynomials of degree at most `L` and

```text
J_L B_r=r B_r.                                  (1.3)
```

Hence its spectrum is the simple set

```text
{0,1,...,L}.                                    (1.4)
```

### Proof

Put `y=(2+t)/(1+t)`.  Then

```text
B_r=(1+t)^L y^r,
y d/dy=-(1+t)(2+t)d/dt,
y/(y-1)=2+t.                                    (1.5)
```

Conjugating `y d/dy` by the common factor `(1+t)^L` gives exactly (1.2),
and `y d/dy` has eigenvalue `r` on `y^r`.  This proves (1.3)--(1.4).

## 2. Tridiagonal Taylor form

On `t^h`, `0<=h<=L`, one has

```text
J_L(t^h)
 =-2h t^(h-1)+(2L-3h)t^h+(L-h)t^(h+1).         (2.1)
```

Thus `J_L` is a finite tridiagonal operator.  It is the exact edge version
of the block-Jacobi symbol anticipated in notes 129--130; no asymptotic or
cutoff-two approximation is involved.

The eigenvector matrix is the edge Wronskian of note 146 and has determinant

```text
(-1)^(L(L+1)/2).                                (2.2)
```

Therefore its diagonalization is integral and preserves 3-adic height.

## 3. Consequence for truncated A3 strings

Every coordinate-edge mode with `r>0` has nonzero Jacobi eigenvalue.  The
only zero mode is

```text
B_0=(1+t)^L,                                    (3.1)
```

which is the corner `r=0,e=+L` on `E_x` and its reflected corner on `E_y`.
Consequently a coordinate-edge periodic string can survive only by entering
one of the two intersections with the bottom edge `E_0`; there is no zero
mode supported in the open coordinate edge.

To turn this spectral statement into full terminal exactness, the
chain-compatibility target of note 146 must identify the induced edge
Bockstein transfer with `J_L` tensored with the spectral Bernstein flag.
After that identification, all noncorner coordinate-edge homology vanishes
by (1.4), leaving only the bottom edge and two corner pairings.

## 4. Verification

The exact-integer checker

```text
tools/verify-edge-jacobi.py                     (4.1)
```

verifies (1.3) coefficientwise and (2.2) by an integer determinant.
