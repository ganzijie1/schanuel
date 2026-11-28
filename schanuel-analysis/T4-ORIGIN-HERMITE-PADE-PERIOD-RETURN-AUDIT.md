# T4 origin Hermite--Pade zero versus period-return audit

Date: 2026-11-27

## 0. Verdict

Let

```text
F(z)=sum_(j=0)^B p_j(z)exp(jz),
p_j in Z[z],  deg p_j<=A,  H(p_j)<=exp(N),
ord_0 F>=T,
tau=2 pi i,       q(z)=sum_(j=0)^B p_j(z).           (0.1)
```

At every integral period cell,

```text
F(n tau)=q(n tau).                                  (0.2)
```

There are two exact conclusions.

First, the origin zero gives a genuine Taylor-remainder extension.  If
`T>A`, `B>=1`, `|z|>=1`, and

```text
B|z| <= (T-A+1)/2,                                 (0.3)
```

then

```text
|F(z)| <= 2 exp(N) B(A+1)|z|^A
          (B|z|)^(T-A)/(T-A)!.                     (0.4)
```

For the active scales

```text
A=N^(6/5+o(1)),       B=N^(3/5+o(1)),
T=N^(27/20-o(1)),     u=27/20,                     (0.5)
```

where the `o(1)` in `T` includes the known logarithmic loss, (0.4) is
exponentially small for period indices

```text
|n| <= N^(rho+o(1)),       rho<u-t_1=3/4.           (0.6)
```

This improves the original disk exponent `s_1=33/50` by `9/100`.
It still falls short of the `A+1` cells needed to recover the degree-`A`
polynomial `q`: the deficit is

```text
t_0-(u-t_1)=6/5-3/4=9/20.                           (0.7)
```

At the required cells `|n|=Theta(A)`, the decisive ratio in (0.4) is

```text
B|n|/T=N^(t_0+t_1-u+o(1))=N^(9/20+o(1)),           (0.8)
```

so the remainder estimate changes sign and becomes an upper-growth bound.

Second, this failure is structural, not merely a weak estimate.  Over any
characteristic-zero field, if

```text
1<=T<=B(A+1)+1,                                    (0.9)
```

then the image of the exact-zero space under period return is exactly

```text
{q in K[z]: deg q<=A, q(0)=0}.                      (0.10)
```

Thus the `T` origin conditions impose only the already obvious condition
`q(0)=F(0)=0`; every other coefficient of `q` is free.  In the Roy regime,

```text
T=N^(27/20-o(1)) << B(A+1)=N^(9/5+o(1)),           (0.11)
```

so (0.10) applies with a power margin `9/20`.  Classical
Hermite--Pade perfectness proves nondefect of the relevant jet matrices,
but it cannot turn the low-order, high-dimensional Waldschmidt kernel into
period-return observability.

The projection theorem is over `Q` (and hence over `C`).  It is not, by
itself, an integer-height counterexample with height `exp(N)`: the auxiliary
integer jet matrix is not unimodular, and crude denominator bounds are
supercritical.  This is the exact remaining arithmetic distinction.  Any
successful theorem must use the special short integral vector selected by
Waldschmidt/Roy, not merely its order of vanishing or generic
Hermite--Pade structure.

```text
ORIGIN_ZERO_TAYLOR_RETURN_RADIUS_EXPONENT:          3/4
GAIN_OVER_ROY_DISK_EXPONENT:                        9/100
DEFICIT_TO_FULL_PERIOD_RECOVERY_EXPONENT:           9/20
PERIOD_RETURN_IMAGE_CODIMENSION:                    1
ONLY_FORCED_RETURN_CONDITION:                       q(0)=0
CLASSICAL_HERMITE_PADE_PERFECTNESS_CLOSES_GATE:     FALSE
INTEGER_HEIGHT_COUNTEREXAMPLE_PROVED_HERE:          FALSE
ORIGIN_ZERO_ALONE_PROPAGATES_TO_A_CELLS:            FALSE
SCHANUEL_PROVED:                                    FALSE
```

## 1. Exact Taylor remainder on the imaginary axis

Write

```text
p_j(z)=sum_(i=0)^A c_(i,j)z^i.                     (1.1)
```

Because the first `T` Taylor coefficients of `F` vanish and `T>A`, the
polynomial color `j=0` contributes no tail.  Hence

```text
F(z)=sum_(j=1)^B sum_(i=0)^A c_(i,j)z^i
       sum_(m>=T-i) (jz)^m/m!.                     (1.2)
```

For `x>=0` and `M>=1`, if `x<=(M+1)/2`, then the ratio of consecutive
terms in the exponential tail is at most `1/2`, and therefore

```text
sum_(m>=M) x^m/m! <= 2x^M/M!.                      (1.3)
```

Under (0.3), this applies uniformly with `x=B|z|` and `M=T-i`.
Moreover `T-A>=B` on the active scale, and

```text
r_i=|z|^i(B|z|)^(T-i)/(T-i)!
```

satisfies `r_(i+1)/r_i=(T-i)/B>=1`.  Summing (1.2) first over the
colors and then over `i` gives (0.4).

Put `|z|=2 pi |n|` with `|n|<=N^rho`.  Stirling's lower bound gives

```text
log|F(z)|
 <= N+O(log(AB))+A log|z|
    +(T-A)log(eB|z|/(T-A)).                        (1.4)
```

If `rho+t_1<u`, the last term equals

```text
-(u-t_1-rho+o(1))T log N=-N^(u+o(1)),              (1.5)
```

while `N+A log|z|=o(N^u)`.  This proves (0.6).  At `rho=t_0`, the
coefficient in (1.5) has the opposite sign because every admissible Roy
tuple satisfies `u<t_0+t_1`.

The integral Taylor formula says the same thing less sharply:

```text
F(z)=z^T/(T-1)! integral_0^1 (1-s)^(T-1)F^(T)(sz) ds. (1.6)
```

On an imaginary segment the exponentials have modulus one.  Formula (1.2)
keeps the polynomial degree shift `T-A` visible and is therefore the useful
version of the Hermite remainder here.

## 2. Exact period-return projection theorem

Let `K` be a field of characteristic zero and set

```text
V_(A,B,T)={ (p_0,...,p_B): deg p_j<=A,
             ord_0 sum_j p_j(z)e^(jz)>=T }.         (2.1)
```

Define

```text
R:V_(A,B,T) -> K[z]_(<=A),       R(p)=sum_j p_j.    (2.2)
```

> **Proposition 2.1 (period-return projection).**  If `B>=1` and
> `1<=T<=B(A+1)+1`, then
> ```text
> im R={q:deg q<=A, q(0)=0}.                        (2.3)
> ```

The inclusion from left to right follows from `F(0)=q(0)`.
For the reverse dimension statement, use the dual jet matrix.  A linear
functional on `q` vanishes on `R(ker J_T)` precisely when it is represented
by a linear combination

```text
sum_(k=0)^(T-1) c_k F^(k)(0).                       (2.4)
```

Put `C(x)=sum_(k=0)^(T-1)c_k x^k`.  The coefficient of the `i`-th jet of
`p_j` in (2.4), apart from the harmless factor `i!`, is

```text
C^(i)(j)/i!.                                        (2.5)
```

For (2.4) to depend only on `q=sum_jp_j`, (2.5) must be independent of
`j=0,...,B` for every `0<=i<=A`.  Consequently

```text
Delta C(x)=C(x+1)-C(x)                              (2.6)
```

and its first `A` derivatives vanish at `x=0,...,B-1`.  Thus

```text
product_(r=0)^(B-1)(x-r)^(A+1) divides Delta C(x).  (2.7)
```

The divisor has degree `B(A+1)`.  But `deg C<=T-1<=B(A+1)`, so a
nonconstant `C` would have `deg Delta C<=B(A+1)-1`.  Hence `Delta C=0`,
and characteristic zero forces `C` to be constant.  The dual annihilator
therefore has dimension one and is generated by evaluation `q -> q(0)`.
This proves (2.3).

The threshold is sharp.  Let

```text
S(x)=product_(r=0)^(B-1)(x-r)^(A+1).                (2.8)
```

There is a polynomial `C` of degree `B(A+1)+1` with `Delta C=S`
(discrete antidifferentiation).  It gives a second return constraint once
`T=B(A+1)+2`.  The checker verifies this threshold and the projection ranks
exactly for a grid of small `A,B`.

## 3. The integer jet lattice is not unimodular

Eliminate `p_0=q-sum_(j=1)^B p_j`.  The auxiliary functions are

```text
z^i(e^(jz)-1),       1<=j<=B, 0<=i<=A.              (3.1)
```

Their positive-order integral jet matrix is

```text
M_(k;(j,i))=
  0,                                      k<=i,
  k!/(k-i)! j^(k-i),                      k>i.       (3.2)
```

The projection theorem says that the first `T-1` rows have full rational
rank whenever `T-1<=B(A+1)`.  It does not say that (3.2) is integrally
surjective.  For example, at `A=1,B=2` and the full four positive jets,
the Smith factors are

```text
1,1,2,12.                                            (3.3)
```

Already `A=0,B=2` gives `1,2`.  Factorial divisibility is therefore real,
but it obstructs arbitrary integral lifting rather than forcing later
period values to be small.

A crude Hadamard/Cramer estimate for a `T`-row minor of (3.2) has

```text
log |minor|=O(T^2 log(B+T)),                         (3.4)
```

whose power benchmark is `2u=27/10`, far above both the height exponent
`1` and the desired negative exponent `u`.  This does not prove that every
lift is expensive; it proves that generic Hermite interpolation plus
Cramer's rule is not the missing height theorem.  A balanced short-vector
argument tied to the actual Waldschmidt lattice would be additional work.

## 4. Why the standard Hermite--Pade literature does not close the gate

The classical system

```text
1,e^z,...,e^(Bz)                                    (4.1)
```

is a perfect Hermite--Pade system.  For equal polynomial degree `A`, its
type-I extremal remainder has order essentially the full ambient dimension
`(A+1)(B+1)`.  Contour and integral formulas, nondefect, and fixed-`B`
asymptotics are available.  These facts validate the confluent-rank side
of the audit.

They do not apply directly to the active object for three separate reasons:

1. the Waldschmidt/Roy zero has order `T=N^(27/20-o(1))`, far below the
   ambient dimension `N^(9/5+o(1))`, so it belongs to a large kernel rather
   than the one-dimensional extremal Hermite--Pade line;
2. the period-return projection of that large kernel is (2.3), so
   perfectness supplies no return constraint beyond `q(0)=0`;
3. the classical asymptotics normally keep the number of exponentials
   fixed, whereas here `B=N^(3/5+o(1))` grows, and the required statement
   must also preserve the integral height `exp(N)`.

The ordinary two-color Pade remainder

```text
P_n(z)e^(-z)+Q_m(z)
 =(-1)^m z^(m+n+1)/m!
   integral_0^1 u^n(1-u)^m e^(-uz)du              (4.2)
```

is a useful model for (1.6), but it controls its specially normalized
extremal pair, not every vector satisfying only `ord_0 F>=T`.

Primary/technical sources checked:

1. F. Wielonsky, *Asymptotics of Diagonal Hermite--Pade Approximants to
   e^z*, J. Approx. Theory 90 (1997), 283--298.  Equations (1.1), (2.1),
   and (2.2) give the maximal-order type-I problem and contour formulas:
   https://www.i2m.univ-amu.fr/perso/franck.wielonsky/8.pdf
2. Y. Nesterenko, *Mahler and Transcendence*, Documenta Math., Extra Volume
   Mahler Selecta (2019), 123--148.  Equations (1)--(4) record Hermite's
   integral and residue identities:
   https://ems.press/content/book-chapter-files/27396?nt=1
3. N. M. Temme and K. J. Driver, *Zero and pole distribution of Pade
   approximants to the exponential function*, CWI report MAS-R9701,
   especially (1.1)--(1.5) for (4.2):
   https://www.cwi.nl/documents/199312/MAS-R9701.pdf

These sources support the formulas and perfectness context.  None states
the growing-`B`, low-order-kernel, integral-height period-return estimate
needed here.

## 5. Exact specialization-index formula

There is a useful finite-place refinement, but it is an exterior index, not
scalar smallness propagation.  Let

```text
O_(A,B,T)=( (k)_i j^(k-i) )_(0<=k<T; 0<=i<=A,0<=j<=B)
Delta_(A,B,T)=gcd of all T by T minors of O_(A,B,T). (5.1)
```

The matrix has row rank `T` in the range in use.  Let `K=ker O_(A,B,T)`
be its saturated integer kernel and, for an integer `c`, let

```text
R_c:K -> Z[z]_(<=A),       R_c(P)=P(z,c).            (5.2)
```

> **Proposition 5.1 (exact specialization index).**  Suppose
> `T<=B(A+1)`.  If `c!=1`, then `R_c(K)` has full rank `A+1` and
> ```text
> [Z[z]_(<=A):R_c(K)]
>  =|c-1|^T Delta_(A,B-1,T)/Delta_(A,B,T).          (5.3)
> ```
> If `c=1`, then `R_1(K)` has rank `A`, is contained in
> `z Z[z]_(<=A-1)`, and
> ```text
> [z Z[z]_(<=A-1):R_1(K)]
>  =(T-1)! Delta_(A,B-1,T-1)/Delta_(A,B,T).         (5.4)
> ```

Here is a proof that also explains every extra factor seen experimentally.
For integral `c`, polynomial division in the spectral coordinate is a
unimodular change of coefficient lattice:

```text
P(z,W)=q(z)+(W-c)Q(z,W),       deg_W Q<=B-1.         (5.5)
```

The origin-jet matrix on `(W-c)Q` factors as

```text
H_c=M_c O_(A,B-1,T),                              (5.6)
```

where `M_c` is the lower triangular Leibniz matrix for multiplication by
`exp(z)-c`.  Its diagonal is constantly `1-c`, so

```text
det M_c=(1-c)^T,
Delta(H_c)=|c-1|^T Delta_(A,B-1,T).                 (5.7)
```

The elementary lattice projection lemma

```text
[target : projection(ker[H_c,J])]
       =Delta(H_c)/Delta([H_c,J])                  (5.8)
```

applies because `H_c` has full row rank.  The column change (5.5) identifies
`[H_c,J]` with `O_(A,B,T)`, proving (5.3).

For `c=1`, row zero of `H_1` vanishes and `q(0)=0`.  Delete that row and
the constant coefficient of `q`.  Multiplication by `exp(z)-1` from source
jets `0,...,T-2` to target jets `1,...,T-1` has lower triangular diagonal

```text
1,2,...,T-1,                                       (5.9)
```

and determinant `(T-1)!`.  The same projection lemma proves (5.4).

This corrects the tempting but false formula `|c-1|^T`.  For example,

```text
(A,B,T)       index at c=3
(2,3,8)       2^8 * 4
(3,4,14)      2^14 * 3
(4,4,18)      2^18 * 27.                           (5.10)
```

The extra factors are exactly
`Delta_(A,B-1,T)/Delta_(A,B,T)`, not numerical noise.  At the actual
period return `c=1`, the corresponding indices are respectively

```text
1260,       21621600,       154378224000.           (5.11)
```

Their prime factors resemble a primorial because of `(T-1)!`, but the two
determinant divisors in (5.4) perform essential cancellations.  Thus a
formula such as

```text
sum_p min(A,floor((T-1)/p)) log p                  (5.12)
```

is at best a scale diagnostic, not the exact valuation law.

Most importantly, (5.4) is an `A`-dimensional lattice index.  It does not
say that every coefficient of every returned `q` has a common primorial
factor.  If a prime `p` divided the entire return lattice, its contribution
to the index would be at least `p^A`; any retained prime with
`v_p(index)<A` is therefore necessarily distributed among quotient
directions rather than common scalar content.  For instance the primes
`5,7` occur only once in the first index in (5.11), and `7,11,13` only once
in the second.

Evaluation or differentiation at `z=n tau` is one scalar linear functional
on this coefficient lattice.  A determinant index cannot be inserted as a
divisor of that scalar without an additional primitive quotient functional.
At `c=1` the large sublattice `(W-1)Q` is killed identically by return; the
nonzero rank-`A` image in (5.4) proves that not everything falls into this
kernel, but the factorial/primorial gain lives in an exterior packet.  To
use it one would need `A` independent returned polynomials (or a proved
rank-one Smith quotient selected by the same Roy vector).  The present
construction supplies only one auxiliary polynomial, so no scalar
primorial gain has been established.

## 6. Consequence for the Schanuel assembly

The high origin multiplicity is not useless: (0.4) gives a rigorous new
period-cell packet of radius exponent `3/4`.  It should replace the older
`33/50` packet wherever only scalar period-return values are needed.

It cannot be iterated as a scalar Hermite--Pade argument to reach all
`A+1` cells.  Proposition 2.1 proves that the missing return coefficients
are genuinely free inside the exact-zero space.  A next-stage argument
must add information not encoded by `ord_0 F>=T`, for example the full Roy
small disk, simultaneous translated jets, or a finite-place property of
the particular short integral vector.  Calling generic perfectness,
Chebyshev structure, or the factorial Smith factors alone is insufficient.

Reproduction:

```text
python computations/check_t4_origin_hermite_pade_period_return.py
```
