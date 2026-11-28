# Anchored Type-I Hermite--Pade: minor gcd, duality, integer-valued bases, and Smith form

Date: 2026-11-28

## 0. Exact target and verdict

For

```text
T=floor(s^2/2),
A_s[h;(j,r)]=(h)_r j^(h-r),
0<=h<T, 0<=j,r<s,
b_s[h]=s^h,
```

the target is an integral solution of

```text
A_s c=-b_s,                    log ||c||_infinity=o(s^2).       (0.1)
```

Equivalently, it is the anchored Type-I exponential Hermite--Pade
construction

```text
exp(sz)+sum_(0<=j<s) P_j(z)exp(jz)=O(z^T),
P_j in Z[z], deg P_j<s,        log max H(P_j)=o(s^2).           (0.2)
```

The literature audited here contains three genuinely relevant mechanisms:

1. a large common divisor of maximal minors for a related Type-II/twin
   exponential Pade matrix;
2. Mahler inverse-transpose duality between Type I and Type II systems; and
3. local denominator bases from integer-valued polynomial and Smith theory.

None of the cited theorems proves (0.1).  The missing step is a relative,
anchored theorem that tracks the distinguished endpoint cofactor through
duality and bounds an integral representative, rather than only a homogeneous
kernel or a total determinantal divisor.

```text
MATALA_AHO_SEPPALA_COMMON_MINOR_FACTOR:          APPLICABLE_TO_RELATED_MATRIX
DIRECT_TRANSFER_OF_THAT_FACTOR_TO_A_s:           FALSE
MAHLER_DUALITY_PRESERVES_ANCHOR_ONE_INTEGRALLY:  NOT_PROVED
GENERAL_INTEGER_VALUED_DERIVATIVE_BASIS:         QUADRATIC_COST
KNOWN_SNF_THEOREM_FOR_LITERAL_RECTANGULAR_A_s:   NOT_FOUND
ANCHORED_TYPE_I_LOG_HEIGHT_LITTLE_O_S2:          OPEN
SCHANUEL_PROVED:                                  FALSE
```

## 1. The strongest directly relevant published gcd theorem

Matala-aho and Seppala study an integer matrix `V(a)` arising from a
Type-II/twin exponential Pade problem.  If its row blocks have sizes
`nu_1,...,nu_m`, Theorem 2.1 proves that the gcd `D(a)` of all maximal minors
is divisible by

```text
prod_j a_j^binom(nu_j,2)
prod_(i<j) (a_i-a_j)^min(nu_i^2,nu_j^2).             (1.1)
```

Primary source:

- T. Matala-aho and L. Seppala, *Hermite--Thue equation: Pade
  approximations and Siegel's lemma*, Theorem 2.1:
  <https://arxiv.org/abs/1805.00750>.

The paper also states two limitations that must be retained:

- for the integer specialization, the required full-rank assertion is left
  open in the paper (discussion immediately after Theorem 2.1 and Section
  6.5);
- in the square twin problem, division by the displayed factor still leaves
  non-explicit polynomial cofactors (discussion after Theorem 2.2).

### 1.1 Formal parameter substitution

To compare scales only, take `s` equally spaced nonzero nodes, every
`nu_j=m=s/2` for even `s`, and `L=s^2`.  Then the number of equations in the
paper's system is

```text
M=sum_j nu_j=s^2/2=T,
L+1-M=s^2/2+1.                                         (1.2)
```

The node-difference part of (1.1) has logarithm

```text
m^2 sum_(d=1)^(s-1) (s-d)log d
 =m^2 log(prod_(k=1)^(s-1) k!)
 =(1/8)s^4 log s-(3/16)s^4+O(s^3 log s).              (1.3)
```

Thus it is a genuinely leading-scale divisor for a Bombieri--Vaaler
calculation.  However, inserting the paper's elementary row-norm bound in
the same surrogate parameters gives

```text
log(prod row norms)=O(s^4 log s).
```

After subtracting (1.3) and taking the
`1/(L+1-M)=Theta(1/s^2)` root, the resulting bound remains

```text
log H=O(s^2 log s),                                    (1.4)
```

not `o(s^2)`.  This is only a budget calculation for their matrix; it is not
an estimate for `A_s`.

### 1.2 Why the theorem cannot be inserted into (0.1)

In the Matala-aho--Seppala matrix, every maximal minor contains every
prescribed row block.  That is why every pair of nodes forces a factor in
(1.1).

In `A_s`, a maximal minor chooses `T` columns from `s^2` ordinary-jet
columns.  Since each node supplies `s` columns and `T~s^2/2`, a maximal minor
can omit about half of the nodes.  For any fixed pair of nodes, when `s` is
large there are full-size column selections omitting both.  Alternant
divisibility therefore does not force the full all-pairs factor (1.1) to
divide every maximal minor of `A_s`.

Transposition alone does not repair this mismatch: it exchanges selected
rows and columns but does not turn an optional node block into a mandatory
one.

## 2. Balanced confluent Vandermonde block: exact useful scale, wrong conclusion

For even `s`, put `m=s/2` and retain at every old node only derivative
orders `0,...,m-1`.  This gives a square `T by T` submatrix of `A_s`.  The
classical confluent Vandermonde determinant is

```text
Delta_bal=
 prod_(j=0)^(s-1) prod_(r=0)^(m-1) r!
 prod_(0<=i<j<s) (j-i)^(m^2).                         (2.1)
```

Consequently

```text
log |Delta_bal|
 =(1/8)s^4 log s-(3/16)s^4+O(s^3 log s).              (2.2)
```

Formula (2.2) verifies that the large determinant/common-factor scale is
not an artifact.  It does not give a small anchored solution: Cramer's rule
uses ratios of cofactors, and most of the large Vandermonde product cancels
between numerator and denominator.

A simple warning is visible already in the nodal factor of the balanced
Hermite interpolation basis.  At the exterior point `x=s`,

```text
abs(prod_(i!=j) ((s-i)/(j-i))^m)=binom(s,j)^m.         (2.3)
```

At `j=floor(s/2)`, its logarithm is

```text
(log 2/2)s^2+O(s log s).                               (2.4)
```

The derivative-correction polynomial can change (2.3), so (2.4) is not a
lower bound for the optimal certificate.  It does prove that the naive
balanced Hermite basis itself remains on the critical `Theta(s^2)` scale
and is not the missing construction.

For a modern primary reference on confluent Vandermonde structure and its
classical determinant, see C.-K. Li and J. C.-H. Lin, *Confluent
Vandermonde matrix and related topics*:
<https://doi.org/10.4171/EM/570>.

## 3. Mahler duality: exact over a field, insufficient over the anchored lattice

Mahler's perfect-system theory supplies transfer matrices between Type I
and Type II Hermite--Pade problems.  In modern Riemann--Hilbert language the
two matrix problems are related by inverse transpose.

Primary sources:

- K. Mahler, *Perfect systems*:
  <https://www.numdam.org/article/CM_1968__19_2_95_0.pdf>.
- A. B. J. Kuijlaars, H. Stahl, W. Van Assche and F. Wielonsky, *Type II
  Hermite--Pade approximation to the exponential function*, especially the
  inverse-transpose/Mahler relation in Section 2:
  <https://arxiv.org/abs/math/0510278>.

This duality proves rank, normality, and analytic/asymptotic relations in
settings where the relevant system is perfect.  It does not imply the
integer statement needed here.  If a matrix `Y` has rational polynomial
entries, then

```text
Y^(-t)=adj(Y)^t/det(Y).                                (3.1)
```

Thus integral transfer requires control of `det(Y)` and the contents of the
distinguished cofactors.  A scalar normalization can make a Type-I or
Type-II approximant monic over a field while changing the integer anchor
from `1` to a nonunit.

The exact missing duality theorem would have to prove all of the following:

```text
the endpoint component remains literally 1;
the transformed coefficients remain integral;
the relevant cofactor/content quotient has log height o(s^2);
the estimates are uniform while the number of exponentials grows like s.
```

The cited fixed-rank strong asymptotics do not provide this growing-rank
arithmetic statement.

## 4. Integer-valued polynomials and p-orderings

Bhargava's generalized `P`-orderings and factorial ideals construct local
regular bases for rings of polynomials with integer-valued divided
differences.  This is the right language for assigning denominator content
prime by prime.

Primary source:

- M. Bhargava, *On P-orderings, rings of integer-valued polynomials, and
  ultrametric analysis*:
  <https://doi.org/10.1090/S0894-0347-09-00638-9>.

The theorem is local/integral.  It does not bound the Archimedean height of
the change of basis obtained after gluing all primes, and divided
differences are not identical to the literal ordinary derivatives in
`A_s`.

Farhi gives a sharp diagnostic for the generic conversion cost.  If `E_n`
is the module of integer-valued polynomials of degree at most `n`, the
smallest positive integer `c_n` such that

```text
c_n P' is integer-valued for every P in E_n
```

is

```text
c_n=lcm(1,2,...,n).                                    (4.1)
```

Primary source:

- B. Farhi, *On the derivatives of the integer-valued polynomials*,
  Theorem 2.1 and the higher-derivative generalization:
  <https://arxiv.org/abs/1810.07560>.

At `n=T~s^2/2`, the paper's elementary lower bound already gives

```text
log c_T >= (T-1)log 2=(log 2/2+o(1))s^2.              (4.2)
```

The prime number theorem sharpens `log lcm(1,...,T)~T`, again
`Theta(s^2)`.  Therefore a generic integer-valued-polynomial-to-ordinary-
derivative conversion cannot prove `o(s^2)`.  A successful use of
`P`-orderings must exploit the special two-index staircase `(j,r)` and avoid
paying the universal degree-`T` derivative multiplier.

## 5. Smith normal form: what it proves and what it does not

For a full-row-rank integer matrix, the gcd of maximal minors is its top
determinantal divisor and the product of its nonzero Smith factors.  Put

```text
B_s=[A_s | b_s].
```

Then

```text
b_s belongs to A_s Z^(s^2)
```

is equivalent to equality of the column lattices generated by `A_s` and
`B_s`; equivalently, their top determinantal divisors agree.  This is an
exact endpoint-one existence test.

It is not a height theorem.  Smith factors do not bound the entries of the
unimodular transformation matrices, and equality of the two column lattices
does not produce a representative of the prescribed affine coset with
small sup norm.

The closest structured SNF source found was:

- A. R. Miller and D. Stanton, *Orthogonal polynomials and Smith normal
  form*: <https://arxiv.org/abs/1704.03539>.

Its theorems concern Hankel, Toeplitz, Gram, and related moment matrices.
They do not include the rectangular ordinary-jet confluent Vandermonde
matrix `A_s`.  General Pascal-matrix and confluent-Vandermonde inversion
papers likewise do not supply the relative anchored cofactor height.

## 6. Papers that are genuinely related but do not scale to this target

The strong asymptotic papers for quadratic exponential Hermite--Pade use a
fixed `3 by 3` Riemann--Hilbert problem.  Here the number of exponentials,
polynomial degrees, and confluence all grow with `s`.  Their conclusions
cannot be substituted uniformly.

Likewise, scalar Pade arithmetic for `exp(z)` describes generalized
Laguerre polynomials, irreducibility, or Galois groups, not the growing-rank
anchored integer fiber:

- J. Cullinan and N. Scheel, *On the arithmetic of Pade approximants to the
  exponential function*: <https://arxiv.org/abs/2007.01329>.

No conclusion toward (0.1) follows from these similarities alone.

## 7. Highest-priority theorem to invent or locate

The best-supported next target is not the full SNF of `A_s`.  It is a
relative anchored cofactor theorem.

**Anchored reduced-cofactor/Mahler theorem.**  Construct a growing-rank
Type-II transfer matrix dual to (0.2), and prove that after removing the
forced confluent Vandermonde content:

```text
1. the distinguished endpoint cofactor is primitive relative to the old
   coefficient cofactors;
2. the inverse-transpose transfer is integral in the endpoint-one fiber;
3. one representative has log height o(s^2).                       (7.1)
```

The likely algebraic coordinates are the Newton/falling-factorial basis in
the node index and an order-`s` `P`-ordering in the derivative index.  The
ordinary binomial change in the node variable costs only `exp(O(s))`, which
is harmless.  The decisive issue is to prove that the mixed staircase avoids
the universal `lcm(1,...,T)` derivative cost in (4.2).

Equivalently, a proof must demonstrate a structured cancellation of the
critical central factor `binom(s,floor(s/2))^(s/2)` visible in (2.3), using
the redundant derivative orders `s/2,...,s-1`.  None of the audited papers
contains this cancellation theorem.

## 8. Reproduction

Run

```powershell
python computations/check_t4_h3_hermite_pade_minor_gcd_literature.py
```

The checker verifies the exact confluent determinant formula on small
instances, the factorial/Vandermonde scale, the Matala-aho--Seppala
surrogate budget, the central Hermite factor, and the `lcm(1,...,T)` cost.

