# A=1 selector: explicit polynomial right inverse and the remaining height gap

## 1. Result

Let `n=B+1`, let `D=D_B` be the Toeplitz matrix

```text
D_ij=(i-j)/(2^(i-j)-1),   D_ii=0,
```

and let `b=(1,...,1)^T`.  The preceding all-`B` theorem proves that

```text
W=[b,Db,...,D^(n-1)b]                                    (1.1)
```

is invertible.  The reduced A=1 one-extra-node selector is

```text
F_B(U)=[I+UD | Ub].                                      (1.2)
```

This note proves:

**Polynomial right-inverse theorem.**  For every `B>=1`, (1.2) has an
explicit right inverse over `Q[U]` of degree at most `B`.  After the constant
Vandermonde/Lagrange changes and the one degree-one block row operation are
undone, the original A=1 selector `H_(B+2,2)(U)` has an explicit polynomial
right inverse of degree at most `B+1`.

For the projective coefficient norm, the same construction gives

```text
log ||R_B||_proj <= O(B^2 log(B+2)) + Lambda_B,           (1.3)
Lambda_B=max(0,-log |det W|).
```

The proved nonvanishing theorem only says `Lambda_B<infinity`.  Elementary
denominator clearing gives the unconditional but weaker bound

```text
Lambda_B=O(B^4),     log ||R_B||_proj=O(B^4).             (1.4)
```

The conjectural controllability product gives `Lambda_B=O(B^2)` and would
therefore close the Common--Roy target
`O(B^2 log(B+2))`.  Thus degree is closed; quantitative determinant size is
the precise remaining height gap.

## 2. Ackermann feedback certificate

Let `e_n` denote the last standard row vector and define

```text
f^T = e_n^T W^(-1) D^n,
N   = D-b f^T.                                           (2.1)
```

Ackermann's pole-placement identity says that the characteristic polynomial
of `N` is `X^n`: the controllable pair `(D,b)` has been assigned the pole zero
with multiplicity `n`.  Hence

```text
N^n=0.                                                   (2.2)
```

Now set

```text
R_red(U) = [ I  ] sum_(r=0)^(n-1) (-UN)^r.              (2.3)
           [-f^T]
```

Then, identically over `Q[U]`,

```text
F_B(U) R_red(U)
 = (I+UD-Ubf^T) sum_(r=0)^(n-1)(-UN)^r
 = (I+UN) sum_(r=0)^(n-1)(-UN)^r
 = I-(-UN)^n
 = I.                                                    (2.4)
```

This is both an explicit Bezout certificate and a matrix-level construction;
it never computes gcds of maximal minors.  Its degree is at most `n-1=B`.

## 3. Lift to the literal selector

The established all-`B` reduction transforms the base and extra jet-zero
columns to

```text
G(U) = [ I       J          v  ] .                       (3.1)
       [ 0     I+UC         Uz ]
```

Here `C=Z D Z^(-1)`, `z=Zb`, and all matrices except the lower block-row
operation are constant in `U`.  Conjugating (2.3) by `Z` gives a right inverse
of `[I+UC|Uz]`.  If that lower right inverse is `R_C`, then a right inverse of
(3.1) is

```text
[ I   -[J v]R_C ] .                                     (3.2)
[ 0       R_C    ]
```

Undoing the lower row operation `row_2 <- row_2-UT row_1` multiplies (3.2)
by a matrix of degree one.  Therefore the literal selector degree is at most
`B+1`.  The Vandermonde, `Z`, permutations and divided-power normalizations
are constant and do not increase `U`-degree.

## 4. Height accounting without repeated condition numbers

A naive bound on the powers `(D-bf^T)^r` would charge the size of `f` once
per power and lose an extra factor `B`.  The rank-one feedback algebra avoids
that loss.

Put

```text
rho=e_n^T W^(-1),       f^T=rho D^n.                    (4.1)
```

The dual Krylov identities are

```text
rho D^k b = 0  (0<=k<n-1),       rho D^(n-1)b=1.        (4.2)
```

Expand `(D-b rho D^n)^r` as words in `D` and the rank-one correction.  Any
word containing several corrections contracts as

```text
(... b rho D^a)(D^c b rho D^d ...)
 = (... b) (rho D^(a+c)b) (rho D^d ...).                (4.3)
```

Thus every non-pure word contains only one surviving copy of `rho`, however
large `r` is.  The intervening scalars `rho D^m b` are last coordinates of
`D^m b` in the Krylov basis.  For `m>=n` they obey the characteristic
recurrence of `D`; they depend on the characteristic coefficients, not on a
new copy of `W^(-1)`.  This proves directly that the condition number is paid
once in every coefficient of (2.3).

Equivalently, standard Brunovsky reduction writes `N=T S_0 T^(-1)` with
`S_0` the unit nilpotent shift and `T=W L`, where the unit triangular factor
`L` is built from the same characteristic recurrence.  The word contraction
(4.3) makes the one-condition-number accounting explicit.

For `q=2`, every entry of `D` has absolute value at most `2B`, and its row
sum is at most `2B^2`.  Consequently

```text
log ||W|| <= B log(2B^2)+O(log B),
log ||adj(W)|| = O(B^2 log(B+2)).                       (4.4)
```

The characteristic coefficients of `D`, and therefore `L,L^(-1)`, have
logarithmic size `O(B^2 log(B+2))`.  Cramer's rule gives

```text
log ||W^(-1)||
 <= O(B^2 log(B+2)) + Lambda_B.                         (4.5)
```

There are at most `2^B` words in (4.3).  The characteristic coefficients are
bounded by the elementary symmetric-function estimate for a matrix of row
norm `2B^2`; iterating their recurrence only through exponent `2B` costs
`O(B^2 log(B+2))`.  Equations (2.3), (4.1)--(4.5) therefore prove (1.3).
The geometric Vandermonde inverse
and the diagonal Lagrange matrix `Z^(+-1)` each have entrywise logarithmic
height `O(B^2)`; the lift in Section 3 stays within the same bound.

This estimate is projective: clearing the common rational denominator scales
both the certificate and the produced constant.  It does not remove the
archimedean factor `1/|det W|`, which is why `Lambda_B` remains in (1.3).

## 5. What follows without the unproved product

Put

```text
M_B=product_(k=1)^B (2^k-1),
S_B=B(B+1)/2.
```

Every entry of `M_B D` is integral.  The `r`-th column of `W` becomes integral
after multiplication by `M_B^r`.  Since `det W` is nonzero,

```text
0 != M_B^S_B det W in Z,
|det W| >= M_B^(-S_B).                                  (5.1)
```

Furthermore

```text
log M_B <= log(2) B(B+1)/2.
```

This proves `Lambda_B=O(B^4)` and hence (1.4).  This is a theorem, but it is
two powers of `B` above the determinant size suggested by the exact data.

The conjectural product specializes at `q=2` to

```text
det W=(-1)^S_B product_(k=2)^B (2^k-1)^
       (2(B-k+1)(B-2k+1)).                              (5.2)
```

Since

```text
sum_(k=2)^B 2(B-k+1)(B-2k+1) k = -2B(B-1),
```

and `log(2^k-1)=k log 2+O(2^(-k))`, (5.2) would give
`Lambda_B=O(B^2)`.  It would close (1.3) at the requested Common--Roy scale.
Equation (5.2), however, is still open and is not used to claim that bound.

## 6. Exact theorem/open boundary

```text
right inverse of reduced pencil, degree <=B:       THEOREM;
right inverse of literal A=1 selector, degree <=B+1: THEOREM;
height O(B^2 log B)+Lambda_B:                      THEOREM;
unconditional height O(B^4):                      THEOREM;
Lambda_B=O(B^2 log B):                            OPEN;
projective height O(B^2 log B):                   OPEN;
closed controllability product:                   OPEN.
```

The remaining Common--Roy input is now one scalar quantitative lemma:

```text
|det W| >= exp(-C B^2 log(B+2)).                    (6.1)
```

Strict total positivity proves that the left side is nonzero, but by itself
does not supply (6.1).

## 7. Reproduction

Run

```powershell
python computations/check_a1_selector_explicit_right_inverse.py
```

The checker constructs `f,N` and all coefficient matrices of (2.3), verifies
`N^n=0` and the right-inverse coefficient identities, and checks the integral
denominator certificate (5.1).  Its finite size records are diagnostics, not
the proof of the all-`B` pole-placement identity.
