# Initial Hahn jet minors and the pure-Jacobi barrier

## 1. Reversed jet matrix

Let `B_(s,k)` be the normalized Hahn even-jet array of note 114 and put

```text
C_(s,j)=B_(s,N-j),       0<=s,j<=N.             (1.1)
```

The strengthened target of note 118 says that `C` is strictly totally
positive.  A standard Neville criterion reduces this to positivity of its
initial solid minors: consecutive row and column intervals for which either
the first row or the first column is used.  The top initial minors are

```text
Delta_d(N,c)=det(C_(r,c+q))_(0<=r,q<d),          (1.2)
```

where `0<=c<=N-d+1`.

## 2. Uniform positivity through order three

Write

```text
D=N-c,       D=E+d-1,       N=c+D,              (2.1)
```

so that the full validity region is `c,E>=0`.

### THEOREM 2.1 -- TOP-INITIAL-MINORS-THROUGH-THREE

For all valid `N,c`,

```text
Delta_1=1,                                      (2.2)

Delta_2=
 (3c^2+6cE+12c+4E^2+16E+15)
 /[12(2E+3)(2E+5)],                             (2.3)
```

and

```text
Delta_3=P_3(c,E)/
 [8640(2E+3)(2E+5)^2(2E+7)^2(2E+9)],           (2.4)
```

where

```text
P_3(c,E)=
 135c^6+810c^5E+2430c^5
 +2160c^4E^2+12960c^4E+19035c^4
 +3240c^3E^3+29160c^3E^2+85860c^3E+82620c^3
 +2880c^2E^4+34656c^2E^3+153648c^2E^2
   +297192c^2E+211410c^2
 +1440cE^5+21792cE^4+129672cE^3+379032cE^2
   +543852cE+306180c
 +320E^6+5856E^5+43904E^4+172560E^3
   +374852E^2+426510E+198450.                  (2.5)
```

In particular all three expressions are strictly positive.

### Proof

Use the exact Frobenius product of note 117 to compute the coefficients
`B_(s,k)` symbolically, form (1.2), and apply the substitutions (2.1).
Equations (2.2)--(2.5) result by exact fraction-free elimination.  Every
coefficient of each numerator and every denominator factor is positive on
`c,E>=0`.  The script `tools/derive-hahn-neville-minors.py` reproduces the
calculation with

```text
--maximum 3 --symbolic-column --gap-form --domain-form.
```

This is a parameter-uniform proof for all `N`; it is not a finite scan over
degrees.

## 3. Why positivity is genuinely Hahn-specific

For an arbitrary finite monic Jacobi recurrence

```text
X p_k=p_(k+1)+beta_k p_(k-1),       beta_k>0,   (3.1)
```

define the same normalized path jets

```text
B_(s,k)=k! [p_k]X^(k+2s)/(k+2s)!.               (3.2)
```

### BARRIER PURE-JACOBI-JET-TOTAL-POSITIVITY

Positive Jacobi weights do not imply total positivity of the reversed jet
matrix.  For `N=4` and

```text
(beta_1,beta_2,beta_3,beta_4)=(1,14,10,6),      (3.3)
```

the minor using jet rows `(0,1)` and reversed columns corresponding to
degrees `(4,0)` is

```text
-8/15.                                          (3.4)
```

Indeed a path with one down-step gives

```text
B_(1,k)=(beta_1+...+beta_(k+1))/((k+1)(k+2)),   (3.5)
```

with `beta_(N+1)=0` at the finite boundary.  Thus (3.4) follows immediately.
The exact checker `tools/test-jacobi-jet-total-positivity.py` independently
constructs all path coefficients and finds this minor.

Consequently neither generic Jacobi oscillation nor generic birth--death
total positivity proves the Hahn jet target.  A valid proof must use the
explicit Hahn coefficients, the quadratic difference spectrum, or the
beta-binomial/Gegenbauer representation.

## 4. Next induction target

### TARGET HAHN-INITIAL-MINOR-POSITIVE-COEFFICIENTS

For every `d`, prove that after (2.1), `Delta_d(N,c)` is a quotient of
polynomials with strictly positive coefficients in `c,E`.

The direct symbolic determinant becomes impractical at `d=4`.  The intended
proof is therefore an induction using the differential-contiguous relation
of note 118 together with the Desnanot--Jacobi identity for adjacent solid
minors.  A proof of the analogous left-boundary initial minors would then
give a complete Neville factorization and strict total positivity.

