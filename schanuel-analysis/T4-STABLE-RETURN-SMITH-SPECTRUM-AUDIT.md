# T4 stable period-return Smith-spectrum audit

Date: 2026-11-27

## 0. Verdict

Let

```text
K=ker_Z O_(A,B,T),
O_(A,B,T)P=((D^kP)(0,1))_(0<=k<T),
D=partial_Z+W partial_W,
R_c(P)=P(Z,c),       d=c-1 != 0.
```

In the stable range `B>=T`, the full specialization index is exactly

```text
[Z[Z]_(<=A):R_c(K)]=|d|^T.                            (0.1)
```

This is a determinant statement, not a formula for the largest Smith
factor.  Nevertheless the stable presentation has an explicit truncated-log
conormal.  Put

```text
ell_T(X)=sum_(1<=r<T) (-1)^(r+1) X^r/r,
L_T=lcm(1,...,T-1),       M_T=L_T^A,
u_i(X)=ell_T(X)^i mod X^T,
a_i=M_T u_i(d),           g=gcd(a_0,...,a_A),
h=gcd(|d|^T,g),           m=|d|^T/h.                  (0.2)
```

Then `a_i` are integers, `a/g` is primitive, and every returned vector
`q=R_c(P)` satisfies

```text
sum_(i=0)^A (a_i/g) q_i == 0 mod m.                   (0.3)
```

Write the Smith factors as `D_0|...|D_A=D_max`.  Then (0.3) proves

```text
 |d|^T/gcd(|d|^T,L_T^A) <= m <= D_max <= |d|^T,       (0.4)
 product_(j=0)^(A-1) D_j = |d|^T/D_max
                         <= gcd(|d|^T,L_T^A).           (0.5)
```

Thus the full determinant cannot be silently identified with `D_max`, but
its failure to concentrate in the top cyclic factor is explicitly bounded.
For the main fixed level `c=3`,

```text
D_max >= 2^(T-A floor(log_2(T-1))),
product_(j<=A) D_j <= 2^(A floor(log_2(T-1))).         (0.6)
```

The conormal congruence (0.3), unlike the exact index statement (0.1), does
not require `B>=T`.  If

```text
c!=1,             T<=B(A+1),                         (0.7)
```

then `R_c(K)` has full rational rank and the same lower bound for `D_max`
holds.  At the active scales

```text
A=N^(6/5+o(1)), B=N^(3/5+o(1)), T=N^(27/20+o(1)),
```

condition (0.7) holds by the power margin `9/20`, and for `c=3`

```text
log D_max >= (T-A floor(log_2(T-1)))log 2
          = T log 2-o(T).                            (0.8)
```

In the separate stable range, the logarithm of the entire non-top product
in (0.6) is

```text
O(A log T)=N^(6/5+o(1))=o(T).                         (0.9)
```

This is a genuine near-cyclic concentration theorem.  It does **not** yet
prove `QuotientConormalSubcriticality`: a balanced representative of the
character (0.3) has only the critical general height bound `O(T)`, and the
audit does not prove that the actual Waldschmidt short lattice has nonzero
image under this character.

```text
B>=T FULL RETURN INDEX:                         |c-1|^T
ACTIVE T<=B(A+1) RETURN RANK FOR c!=1:          A+1
FULL INDEX EQUALS LARGEST SMITH FACTOR:         FALSE IN GENERAL
EXPLICIT TRUNCATED-LOG QUOTIENT CHARACTER:      PROVED
NON-TOP PRODUCT FOR c=3:                        <=2^(A floor(log_2(T-1)))
ACTIVE c=3 CYCLIC QUOTIENT ORDER:               2^(T-o(T))
STABLE-RANGE NON-TOP LOGARITHMIC COST:          o(T)
EXPLICIT CHARACTER HAS SUBCRITICAL HEIGHT:      NOT PROVED
ACTUAL SHORT-BODY SURVIVAL:                     NOT PROVED
QUOTIENT_CONORMAL_SUBCRITICALITY:               OPEN
SCHANUEL PROVED:                                FALSE
```

## 1. Why the jet lattice stabilizes

The column indexed by `Z^iW^j` is

```text
v_(i,j)(k)=(k)_i j^(k-i),       0<=k<T.          (1.1)
```

For fixed `i`, every coordinate is a polynomial in `j` of degree at most
`T-1-i`.  Integer-valued polynomial interpolation in the binomial basis
shows that every column with integer `j>=T` is an integral combination of
the columns with `0<=j<T`.  Hence

```text
im_Z O_(A,B,T)=im_Z O_(A,T-1,T),     B>=T-1.      (1.2)
```

The exact general index formula already established in
`T4-ORIGIN-HERMITE-PADE-PERIOD-RETURN-AUDIT.md` is

```text
[Z^(A+1):R_c(K)]
 =|d|^T Delta(A,B-1,T)/Delta(A,B,T),              (1.3)
```

where `Delta` is the maximal-minor content of the origin matrix.  Equation
(1.2) makes the two `Delta` terms equal for `B>=T`, proving (0.1).

The restriction `B>=T` matters.  Below stabilization the determinant ratio
in (1.3) can contribute an additional factor.

## 2. Exact logarithmic presentation

Translate the `W` coordinate by writing `X=W-1` and

```text
P(Z,1+X)=sum_(i=0)^A Z^i p_i(X),       p_i in Z[X].  (2.1)
```

The substitutions

```text
X=exp(z)-1,       z=log(1+X)                         (2.2)
```

are inverse in the truncated rational power-series rings because both have
linear coefficient one.  Therefore the first `T` origin jets of `P` vanish
if and only if

```text
sum_(i=0)^A ell_T(X)^i p_i(X) == 0 mod X^T           (2.3)
```

in `Q[X]/(X^T)`.  This congruence is an exact description for every `B`,
not an asymptotic approximation.  In the stable range, terms of degree at
least `T` also contribute the independent sublattice `d^T Z^(A+1)` after
evaluation at `X=d`.

This presentation also explains why the Smith spectrum is highly
concentrated but not literally rank one: denominators of the truncated
logarithm create the smaller invariant factors.

## 3. The explicit conormal and its modulus

Every coefficient denominator of `ell_T^i`, `i<=A`, divides `L_T^i`.
Consequently multiplication of (2.3) by `M_T=L_T^A` gives an integral
polynomial divisible by `X^T`.  Evaluation at `X=d` yields

```text
sum_i a_i q_i ==0 mod d^T.                            (3.1)
```

Divide the row by its coefficient gcd `g`.  The elementary implication

```text
n | g x   =>   n/gcd(n,g) | x                         (3.2)
```

gives (0.3).  Since `g|a_0=M_T`, one has

```text
h<=gcd(|d|^T,L_T^A),                                  (3.3)
```

which proves the first inequality in (0.4).

This part used neither `B>=T` nor the index formula.  To see when it gives
a genuine full-rank Smith quotient below stabilization, suppose a rational
linear functional on `R_c(K)` vanished.  As in the period-return projection
argument, it would be represented by a polynomial

```text
C(x)=sum_(k<T) gamma_k x^k
```

whose derivatives satisfy

```text
C^(i)(j)=lambda_i c^j,       0<=i<=A, 0<=j<=B.       (3.4)
```

Therefore every derivative through order `A` of

```text
Delta_c C(x)=C(x+1)-cC(x)                             (3.5)
```

vanishes at `0,...,B-1`.  The polynomial
`prod_(j=0)^(B-1)(x-j)^(A+1)` divides `Delta_c C`.  Under (0.7), its degree
is at least `T`, whereas `deg Delta_c C<T`.  Hence `Delta_c C=0`.  For
`c!=1`, no nonzero polynomial satisfies `C(x+1)=cC(x)`, so `C=0` and the
return image has full rank `A+1`.  Thus (0.4)'s lower bound for `D_max`
applies in the actual `B<T` regime as well.

The other two inequalities use distinct facts.  A primitive row whose
values on an image lattice are all divisible by `m` exhibits a cyclic
quotient of order at least `m`, hence `m<=D_max`.  Conversely every Smith
factor divides the determinant/index, so `D_max<=|d|^T`.  Combining this
with (0.1) gives (0.5).  At no point is the determinant declared to be a
scalar content.

For `d=2`,

```text
v_2(L_T)=floor(log_2(T-1)),                            (3.6)
```

and (0.6) follows immediately.  In the active regime only the lower bound
for `D_max` is asserted; the full index also contains the determinant-divisor
ratio in (1.3), so (0.5)'s bound for the product of all non-top factors is
reserved for `B>=T`.

## 4. Exact spectra and what they show

The checker obtains, all with `B=T`,

```text
(c,A,T)=(3,1,8):   Smith=(4,64),
(c,A,T)=(3,2,9):   Smith=(2,4,64),
(c,A,T)=(3,3,10):  Smith=(2,2,2,128),
(c,A,T)=(4,3,10):  Smith=(3,3,3,2187),
(c,A,T)=(7,3,10):  Smith=(6,6,6,279936).              (4.1)
```

Each product is exactly `|c-1|^T`, but the largest factor is strictly
smaller than the product.  In these `c=3` samples, the entire non-top part
is a small power of two, illustrating the concentration predicted by (0.6).
The uniform theorem is the bound (0.5), not the stronger sample pattern.

The truncated-log character need not itself realize `D_max`; it only gives
the certified lower bound `m`.  Determining the exact spectrum requires
the integral denominator interactions among `1,ell_T,...,ell_T^A`, and no
closed formula for all of those invariant factors is asserted here.

## 5. Consequence for the Schanuel route

This audit removes one possible obstruction at fixed return level.  Even in
the active `B<T` range, the explicit character proves that a fixed-level
cyclic quotient retains `2^(T-o(T))` finite order.  In the stable range it
also proves that all factors except the largest consume only
`O(A log T)=o(T)` logarithmic content.

Two independent gates remain.

1. **Conormal compression.**  Produce a primitive representative of a
   quotient of order `2^(T-o(T))` whose labelled coefficient height is
   `o(T)`.  Reducing (0.3) modulo its order gives only height `O(T)`.
2. **Short-body transversality.**  Prove that the actual Roy/Waldschmidt
   short lattice has nonzero image in that quotient.  The existence of the
   quotient and the concentration estimate do not imply this survival.

A precise next interface is therefore

```text
StableTopConormalCompression(A,T):
  a primitive row chi_(A,T) and modulus m_(A,T) with
  log m_(A,T)=T log 2-o(T),
  chi_(A,T)(R_3(K)) == 0 mod m_(A,T),
  log ||chi_(A,T)||=o(T),
  and nonzero image on the actual short lattice.                (5.1)
```

The first two clauses hold without the height clause by (0.3)--(0.7).  The
last two are not supplied here.

## 6. Reproduction

Run:

```powershell
python computations/check_t4_stable_return_smith_spectrum.py
```

The checker verifies the truncated-log kernel identity on saturated kernel
bases, the five exact spectra in (4.1), stability from `B=T` to `B=T+1`,
the full index `|c-1|^T`, the explicit conormal divisibility, the largest
Smith lower bound, and the strict distinction between total index and top
factor.
