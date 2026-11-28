# Primorial transverse hierarchy: rank, shift covariance, and bulk survival

Date: 2026-11-28

## 0. Typed verdict

Let

```text
V=Z[Z,X]_(deg_Z<m, deg_X<=B),
D=partial_Z+E,  E=X partial_X,
F_h(P)=(D^h P)(0,1),
L=intersection_(0<=h<T) ker_Z F_h.                 (0.1)
```

For `k>=1` and `a>=0`, put

```text
ell_(k,a)(P)=(D^a E^k P)(0,1).                    (0.2)
```

The proposed hierarchy is real.  If `p` is prime,
`p>max(m,B)`, and `kp+a<T`, then

```text
F_(kp+a) = ell_(k,a) mod p.                        (0.3)
```

Consequently every such `p` divides `ell_(k,a)(L)`.  For `k=1`,
the first `R` functionals are independent on `L` under an explicit degree
condition which is overwhelmingly satisfied by the active schedule.  Their
common kernel therefore has rank exactly `rank(L)-R`.

The common kernel is stable under spectral shifts, although the individual
`ell_(1,a)` for `a>0` are not shift invariant: shifts act by a lower
triangular Pascal matrix.  The full `(k,a)` rectangle is likewise stable
when all lower `k` levels are retained.

At the active exponents, removing `R=O(T)` one-level quotient directions, or
`KR=O(T)` directions for fixed `K`, leaves
`N^(9/5+o(1))` dimensions.  This proves **dimension survival only**.  It
does not prove that the surviving integral lattice has a short basis or the
required covolume distribution.  Nor does a large image gcd alone make every
high-`a` quotient a short dual/HN direction, because the coefficient norm of
`ell_(k,a)` also grows with `a`.  The two-dimensional hierarchy supplies
additional primorial quotients of logarithmic size about `T/k`, but no
uniform `KR`-rank theorem is claimed here beyond the proved `k=1` slice and
the exact finite-rank computation.

```text
PRIMORIAL_ROW_IDENTITY_KA:                         PROVED
ONE_LEVEL_TRANSVERSE_RANK_CRITERION:               PROVED
ONE_LEVEL_COMMON_KERNEL_RANK:                      EXACT_UNDER_CRITERION
ONE_LEVEL_SHIFT_ACTION:                            LOWER_TRIANGULAR_PASCAL
MULTILEVEL_SHIFT_ACTION:                           BIVARIATE_LOWER_TRIANGULAR
SUCCESSIVE_IMAGE_GCD_FORMULA:                      PROVED_BY_DETERMINANTAL_DIVISORS
ACTIVE_ONE_LEVEL_PRIMORIAL_QUOTIENT_RANK:          R_FOR_R_EQUALS_O_T
ACTIVE_PROVED_SHORT_DUAL_BATCH:                    R_EQUALS_o_T_OVER_LOG_T
ACTIVE_BULK_DIMENSION_AFTER_REMOVAL:               N^(9/5+o(1))
ACTIVE_BULK_SHORT_BASIS:                           NOT_PROVED
MULTILEVEL_UNIFORM_KR_INDEPENDENCE:                NOT_PROVED
SCHANUEL_PROVED:                                   FALSE
```

## 1. Coefficient formula and prime rows

On the monomial `Z^i X^j`,

```text
F_h[ i,j ]=(h)_i j^(h-i),
ell_(k,a)[ i,j ]=(a)_i j^(a-i+k),                 (1.1)
```

where the entry is zero when `i>a`.  Take `h=kp+a`.  Since `i<m<p`,

```text
(kp+a)_i = (a)_i mod p.                            (1.2)
```

If `i<=a` and `j!=0 mod p`, Fermat gives

```text
j^(kp+a-i)=(j^p)^k j^(a-i)=j^(k+a-i) mod p.       (1.3)
```

If `i>a`, both sides of (0.3) vanish modulo `p` because `(a)_i=0`.
The `j=0` column also vanishes because `k>=1`.  This proves (0.3), with no
restriction such as `a<p`.

For

```text
Pi_(k,a)=product_(p prime, p>max(m,B), kp+a<T) p,  (1.4)
```

we obtain

```text
Pi_(k,a) divides gcd ell_(k,a)(L).                 (1.5)
```

When the image is nonzero, this is an ordinary positive gcd.  For fixed
`k`, `a<=cT`, and `(T-a)/k` larger than `max(m,B)` by a fixed power margin,

```text
log Pi_(k,a)=theta((T-a)/k)-theta(max(m,B))
            =(T-a)/k+o(T).                         (1.6)
```

Thus the normal order `k` has primorial scale approximately `T/k`.

## 2. Exact one-level rank theorem

The rows `F_0,...,F_(T-1)` are independent for
`T<=m(B+1)`, by the square confluent Vandermonde matrix.  A dependence among
these rows and `ell_(1,0),...,ell_(1,R-1)` is equivalent to polynomials

```text
A(x)=sum_(h<T) alpha_h x^h,   deg A<T,
C(x)=sum_(a<R) beta_a x^a,    deg C<R,              (2.1)
```

satisfying, for `j=0,...,B`,

```text
A(x)+j C(x) = 0 mod (x-j)^m.                        (2.2)
```

Indeed the `i`-th derivative of (2.1) at `j` is exactly the coefficient of
the column `(i,j)` in the row dependence.

Set `W=A'C-AC'`.  From (2.2), locally at `x=j`,

```text
A=-jC+(x-j)^m U_j,
```

so `(x-j)^(m-1)` divides `W`.  Hence

```text
product_(j=0)^B (x-j)^(m-1) divides W.              (2.3)
```

But `deg W<=T+R-3`.  Therefore `W=0` whenever

```text
T+R-3 < (m-1)(B+1).                                (2.4)
```

Then `A` and `C` are proportional.  In (2.2), all but at most one of the
`B+1` scalars of proportionality are nonzero, so a nonzero `C` would be
divisible by at least `B` distinct factors `(x-j)^m`.  This is impossible
when

```text
R<=mB.                                               (2.5)
```

The cases `A=0` or `C=0` obey the same conclusion.  We have proved:

> If `B>=1`, `T<=m(B+1)`, (2.4), and (2.5), then the augmented rows have
> rank `T+R`.  Equivalently, the restrictions of
> `ell_(1,0),...,ell_(1,R-1)` to `L` have rank `R`, and their common kernel
> has rank `m(B+1)-T-R`.

This is a sufficient criterion, not a classification at the boundary.
Small exact examples show special Hermite--Pade dependencies can occur after
the degree condition fails.

## 3. Image gcd at each layer

Let `A_0=J_T` and inductively append `ell_(1,r)` to obtain `A_(r+1)`.
Let `Delta(A)` denote the gcd of its maximal minors.  When the new row raises
rank by one, the image of `ell_(1,r)` on the saturated lattice
`ker_Z A_r` is

```text
g_r Z,   g_r=Delta(A_(r+1))/Delta(A_r).             (3.1)
```

This is the determinantal-divisor form of the Smith image-index formula.
For the image on the original `L`, rather than the successive common kernel,

```text
gHat_r=Delta([J_T;ell_(1,r)])/Delta(J_T).           (3.2)
```

Since `ker A_r` is contained in `L`, `gHat_r` divides `g_r`.  Therefore the
primorial (1.4) divides both indices whenever the corresponding image is
nonzero.

Two exact examples illustrate why (3.1) and (3.2) must not be conflated:

```text
(m,B,T)=(2,3,4):
  individual gcds  = [6,2,2,2]
  successive gcds  = [6,2,2,18]

(m,B,T)=(3,4,7):
  individual gcds  = [30,30,6,6]
  successive gcds  = [30,30,6,6].                  (3.3)
```

## 4. Shift covariance

For integer spectral shift `s`, multiplication by `X^s` gives

```text
D(X^sP)=X^s(D+s)P,   E(X^sP)=X^s(E+s)P.            (4.1)
```

If `P in L` and `a<T`, then

```text
ell_(1,a)(X^sP)
 =sum_(b=0)^a binom(a,b)s^(a-b) ell_(1,b)(P),       (4.2)
```

because the omitted terms are multiples of `F_b(P)=0`.  Thus only
`ell_(1,0)` is individually invariant; the flag of common kernels is
invariant under the lower triangular Pascal action.

More generally,

```text
ell_(k,a)(X^sP)
 =sum_(b<=a,c<=k) binom(a,b)binom(k,c)
    s^(a-b+k-c) ell_(c,b)(P),                       (4.3)
```

where `ell_(0,b)=F_b`.  Hence a rectangle containing all
`1<=c<=K, 0<=b<R` has shift-stable common kernel.  Formula (4.3) is meant in
the natural translated or enlarged coefficient box; multiplication by
`X^s` need not preserve a fixed finite rectangle.

## 5. Multilevel rank: proved scope

For a finite rectangle define

```text
r_(K,R)=rank_Q([J_T; ell_(k,a), 1<=k<=K,0<=a<R])-T. (5.1)
```

Then its common kernel has exact dimension `rank(L)-r_(K,R)`, and always

```text
R <= r_(K,R) <= min(KR,rank(L))                    (5.2)
```

under the one-level criterion, because the `k=1` slice is independent.
The checker computes (5.1) exactly in small cases.  For example,

```text
(m,B,T,K,R)=(3,3,6,2,3): r_(K,R)=6,
(m,B,T,K,R)=(4,4,10,3,3): r_(K,R)=9.               (5.3)
```

These examples support a genuine two-dimensional core, but they are not a
proof of uniform `KR` independence.  A general proof would require a
multi-polynomial Hermite--Pade/Wronskian argument controlling relations
`A+sum_k j^k C_k` at every confluent node.  That step remains open here.

## 6. Active exponent audit

The active schedule has

```text
m=N^(6/5+o(1)), B=N^(3/5+o(1)), T=N^(27/20+o(1)),
d=rank(L)=N^(9/5+o(1)).                             (6.1)
```

For `R<=cT` with fixed `c<1`, both (2.4) and (2.5) hold because
`T+R=N^(27/20+o(1))` while `mB=N^(9/5+o(1))`.  Hence the one-level bad
quotient has rank exactly `R`, each layer has logarithmic primorial size
`Omega(T)`, and

```text
rank(common bulk)=d-R=N^(9/5+o(1)).                 (6.2)
```

For fixed `K` and `KR=O(T)`, even without a full multilevel rank theorem,

```text
rank(multilevel common bulk)>=d-KR=N^(9/5+o(1)).    (6.3)
```

This answers the dimension question positively.  It does not answer the
metric question.  A sublattice of codimension `O(T)` can still have poor
successive minima or covolume concentration.  Before re-entering a Schanuel
production proof, one still needs a theorem giving short vectors or a
controlled determinant for this common bulk in the declared metric.

There is, however, a rigorously short growing prefix.  In the ordinary
coefficient norm, the crude bound

```text
||ell_(1,a)||_2
 <= sqrt(m(B+1)) max(1,a^a B^(a+1))                (6.4)
```

gives

```text
log ||ell_(1,a)||_2=O(a log(a+B)+log(mB)).          (6.5)
```

For `R=o(T/log T)`, uniformly for `a<R`, (1.6) is `T-o(T)` while
(6.5) is `o(T)`.  Projection to `L_R` cannot increase norm, so the normalized
functionals `ell_(1,a)/gHat_a` give `R` independent dual classes of norm
`exp(-Omega(T))`.  Thus a growing `o(T/log T)` HN prefix is proved.  For
`R` proportional to `T`, (6.5) is only `O(T log T)` and the present argument
does not prove short dual vectors.  Better representatives modulo the jet
row space might improve this, but no such reduction theorem is available
here.

## 7. Reproduction

Run

```powershell
python computations/check_t4_primorial_transverse_hierarchy.py
```

The checker verifies the `(k,a)` prime-row identity, the one-level rank
criterion on exact examples, individual and successive Smith image gcds,
the bivariate shift law, the small multilevel ranks, and the active exponent
inequalities.
