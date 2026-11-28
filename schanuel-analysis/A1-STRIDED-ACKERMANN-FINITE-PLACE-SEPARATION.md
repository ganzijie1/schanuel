# A=1 strided Ackermann certificate: archimedean ratio versus finite owner

Date: 2026-11-26

## 1. Correction

Let

```text
F_B(U)=[I+U D(q_B) | U b],
F_B(U)R_B(U)=I,
q_B=2^L,   L=O(log(B+2)),   sqrt(q_B)>=C(B+1)^4.
```

The strided determinant theorem and the Ackermann construction prove

```text
log ||R_B||_(1,coeff) = O(B^2 log(B+2)).                 (1.1)
```

Here the norm is the ordinary absolute value norm of the rational
coefficients, before clearing denominators.  This is the norm consumed when
the selector is applied to complex Roy-small columns.  Therefore the A=1
strided selector preserves their smallness with loss
`exp(O(B^2 log(B+2)))`.

The absolute Weil/projective height of the complete rational coefficient
tuple is a different quantity.  It includes all finite-place denominators
and is not bounded by (1.1).  More importantly, it is not the finite Smith
divisor of the integral endpoint.  The earlier label
`OPEN_FINITE_PLACE_CANCELLATION` mixed these two roles.

This correction does not close the finite Smith/content theorem for the
actual Common--Roy endpoint, general growing `A`, CRC-1, Gate I, or
Schanuel's conjecture.

## 2. Proof of the archimedean bound

Put `n=B+1`, `W=[b,Db,...,D^B b]`,

```text
rho=e_n^T W^(-1),   f^T=rho D^n,   N=D-bf^T,
R_B(U)=[I;-f^T] sum_(r=0)^(n-1)(-UN)^r.                (2.1)
```

For every integer `q>=2`, the entries of `D(q)` have absolute value at most
`2B`, and its row norm is at most `2B^2`.  Hadamard's inequality therefore
gives

```text
log ||adj(W)|| = O(B^2 log(B+2)).                       (2.2)
```

The strided spectral theorem gives

```text
-log |det W| = O(B^2 log(B+2)).                         (2.3)
```

Consequently `log ||rho||` and `log ||f||` are
`O(B^2 log(B+2))`.  Expanding powers of `N` does not repeat this inverse
condition number.  Indeed, the dual Krylov identities

```text
rho D^k b=0 (0<=k<n-1),   rho D^(n-1)b=1               (2.4)
```

contract every word with two rank-one factors to a word with one surviving
`rho`; the intervening scalars are coordinates of `D^m b` in the Krylov
basis and obey the characteristic recurrence of `D`.  The characteristic
coefficients, all recurrence steps through order `2B`, and the at most
`2^B` words cost only `O(B^2 log(B+2))`.  This is the same one-condition-
number estimate proved for the fixed-ratio Ackermann formula, and its proof
uses only the displayed row-norm bound plus (2.3).  It proves (1.1).

Undoing the geometric Vandermonde/Lagrange conjugations and the degree-one
block row operation costs `O(B^2 log q_B)=O(B^2 log(B+2))` in absolute
operator norm.  Thus (1.1) also holds for the literal A=1 selector.

## 3. Why denominator clearing does not enter the complex smallness ratio

Write all coefficients of a rational selector row as `c=(c_i)` and let `d`
be any positive common denominator.  If the selected complex value is

```text
E=sum_i c_i y_i,
```

then the cleared integral identity produces `dE=sum_i (dc_i)y_i`, and

```text
sum_i |dc_i| / d = sum_i |c_i|.                         (3.1)
```

Hence

```text
|E| <= ||c||_1 max_i |y_i|
```

and the identical inequality after clearing are the same projective
archimedean statement.  No bound on `d` is needed for this step.  At
`B=N^(3/5+o(1))`, (1.1) costs `N^(6/5+o(1))`, below
`N^(27/20)` by the already computed margin `3/20`.

## 4. Strict no-go: right-inverse height is not FINITE-OWNER

There is no implication in either direction between the full rational
right-inverse height and the Smith exponent of the underlying integral
matrix.

First take

```text
H=[1 0],             R_M=[1,1/M]^T.                    (4.1)
```

Then `H R_M=1` and `H` is integrally surjective, so every nonzero Smith
factor is one.  But the primitive projective coordinates of `R_M` are
`[M:1]`, whose height is `log M`.  The number `M` is arbitrary.  This is
exactly the freedom to add a rational kernel vector to a right inverse.

Conversely, for

```text
H_M=[M],             R_M=[1/M],                         (4.2)
```

the rational coefficient norm is `1/M`, while the cokernel and Smith
exponent have order `M`.  Thus an archimedean norm estimate cannot supply
the finite divisor either.

For a fixed integral polynomial matrix `H`, the intrinsic finite object is
the integer ideal

```text
I_H={d in Z : H X=d I for some X in Mat(Z[U])}.          (4.3)
```

Equivalently it is controlled by the contraction to `Z` of the maximal-
minor ideal.  A chosen rational right inverse gives one element of `I_H`,
usually a nonminimal one.  Adding a rational polynomial kernel matrix can
inflate its denominator without changing `H`, its determinantal ideal, or
any endpoint Smith invariant.  Therefore a p-adic analysis of the complete
Ackermann tuple cannot by itself be used as the `FINITE-OWNER` ledger.

The actual finite obligation remains the primitive adjacent Smith/content
bound on the single integral Common--Roy endpoint matrix, including
saturation and endpoint torsion.  It must be proved directly on that matrix
(for example by the Hasse--Smith local theorem), not by charging the common
denominator of (2.1).

## 5. Correct status boundary

```text
strided A=1 determinant height:                         THEOREM;
strided A=1 rational archimedean coefficient norm:      THEOREM;
strided A=1 complex smallness transfer:                 THEOREM;
complete Ackermann tuple absolute projective height:    NOT NEEDED / unbounded by (1.1);
Ackermann denominator as intrinsic FINITE-OWNER:        FALSE IN GENERAL;
actual endpoint adjacent Smith/content bound:           OPEN;
general growing-A selector:                             OPEN;
CRC-1 / Gate I / Schanuel:                              OPEN.
```

## 6. Reproduction

Run

```powershell
python computations/check_a1_strided_ackermann_finite_place_separation.py
```

The checker verifies exact Ackermann identities, equality (3.1), the two
Smith counterexamples, and the exponent margin.  Bounded coefficient-height
records remain diagnostics and are not used as an asymptotic theorem.
