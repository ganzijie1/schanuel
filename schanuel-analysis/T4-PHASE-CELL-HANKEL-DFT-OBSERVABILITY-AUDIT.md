# T4 phase-cell Hankel/DFT observability audit

Date: 2026-11-27

## 0. Verdict

Let

```text
P(Z,W)=sum_(0<=i<=A,0<=j<=B) c_(i,j) Z^i W^j,
L=log 3,        tau=2*pi*i,        omega=exp(2*pi*i/M),
f(t)=P(L+t,3exp(t)).                                  (0.1)
```

The proposed two-dimensional phase-cell table is

```text
S_(a,n)=P(L+tau(n+a/M),3 omega^a)=f(tau(n+a/M)),
0<=a<M.                                                (0.2)
```

There is a real algebraic gain which should not be discarded.  If `M>B`,
flattening `(a,n)` by `k=a+Mn` turns (0.2) into consecutive samples of one
known-node confluent exponential sequence.  Its generic rank and its
minimal recurrence order are

```text
R=(A+1)(B+1).                                          (0.3)
```

Consequently a rectangle of `r` cells and `M` phases is algebraically
injective as soon as `Mr>=R`.  This can replace the requirement of `A+1`
cells at each separate phase by a single coupled full-rank system.  At the
current exponents it requires

```text
M >= R/r = N^(57/50+o(1)).                             (0.4)
```

Thus the two-dimensional arrangement repairs the *formal prefix kernel* if
one grants sufficiently many same-`D`-flow samples.  It does not repair the
quantitative Roy estimate.  The table is only a rearrangement of the scalar
orbit `f`; it is not independent two-variable information.  DFT at fixed
`Z` diagonalizes the integer `W`-spectrum, but Roy controls the sheared
diagonal (0.2), where `Z` changes with `a`.  In that table every nonconstant
`Z`-jet leaks into all Fourier modes.

For the minimal square choice `Mr=R`, normalize the observed interval by
`x=k/R`.  The coefficient-to-sample matrix is

```text
V_(k,(j,i))=(k/R)^i lambda_j^k,
lambda_j=exp(2*pi*i*j/M),
0<=k<R, 0<=j<=B, 0<=i<=A.                             (0.5)
```

Writing `m=A+1`, `q=B+1`, its exact confluent determinant is

```text
det V
 =R^(-q*m*(m-1)/2)
  product_j lambda_j^(m*(m-1)/2)
  product_(i=0)^(m-1)(i!)^q
  product_(j<l)(lambda_l-lambda_j)^(m^2).              (0.6)
```

Since `M=R/r`, `B/M asymp r/A=o(1)`, the last product gives

```text
-log|det V|=Theta(R^2 log(A/r))                       (0.7)
```

up to lower-order `O(A^2 B log B)` terms.  All entries in the normalized
matrix have modulus at most one.  Hence at least one singular value is at
most

```text
exp(-Omega(R log(A/r))),                              (0.8)
```

and a uniform exact inverse pays at least that amount.  The power exponent
is `t0+t1=9/5`, above the available `u=27/20`.  This is the same confluent
rank charged by Turan--Nazarov; the two-dimensional notation has not reduced
it.

The determinant conclusion is not limited to the unnecessarily strong task
of reconstructing every coefficient.  An explicit confluent exponential
spline is uniformly

```text
exp(-Omega(R log(A/r)))
```

on the whole initial disk after normalization, while one fixed-`Z` Fourier
mode has constant coefficient one.  Hence even target-specific recovery has
the `9/5` lower bound on the unrestricted complex coefficient space.  The
spline is not an allowed height-`exp(N)` integral Roy polynomial; this is
exactly why an arithmetic restriction, rather than another analytic frame
identity, remains the only possible escape.

Hankel, Toeplitz, Prony and the ordinary large sieve do not change this
ledger.  The sequence has characteristic polynomial

```text
chi_M(X)=product_(j=0)^B (X-lambda_j)^(A+1),           (0.9)
```

so its generic Hankel rank is `R`.  Root-of-unity periodicity gives the
alternative annihilator `(X^M-1)^(A+1)`, of order `M(A+1)>=R`, not a shorter
one.  The ordinary DFT/large sieve is the semisimple case `A=0`; here every
frequency carries a Jordan chain of length `A+1`.

The result is therefore a precise boundary, not an absolute impossibility
claim.  Oversampling beyond `Mr=R` could close the gate only through a new
**arithmetic restricted-frame theorem** for the actual integral Roy short
space whose inverse loss is `o(N^u)`.  Existing DFT, recurrence, Prony,
large-sieve and scalar analytic-continuation estimates do not supply such a
theorem.  Fixed-`Z` phase values may not be inserted as additional small
data: they are transverse Euler samples, not values on the controlled
`D`-orbit.

```text
PHASE_CELL_TABLE_IS_ONE_DFLOW_SEQUENCE:              TRUE
GENERIC_HANKEL_AND_RECURRENCE_RANK:                  (A+1)(B+1)
ALGEBRAIC_RECTANGLE_INJECTIVITY_CONDITION:           M*r >= R
MINIMUM_PHASE_EXPONENT_AT_CURRENT_R:                 57/50
FIXED_Z_DFT_DIAGONALIZES_W_SPECTRUM:                 TRUE
SHEARED_DFLOW_DFT_DIAGONALIZES_W_SPECTRUM:           FALSE
MINIMAL_SQUARE_INVERSE_LOSS_EXPONENT:                9/5
TARGET_SPECIFIC_ANALYTIC_NEAR_KERNEL_EXPONENT:        9/5
AVAILABLE_NEGATIVE_EXPONENT:                         27/20
ROOT_OF_UNITY_SHORTENS_CONFLUENT_RECURRENCE:          FALSE
CURRENT_DFT_HANKEL_PRONY_LARGE_SIEVE_BYPASS:          NO
ARITHMETIC_RESTRICTED_OVERSAMPLED_FRAME:              OPEN
SCHANUEL_PROVED:                                     FALSE
```

## 1. The exact flattening and rank

Write

```text
P(Z,W)=sum_(j=0)^B p_j(Z)W^j,       deg p_j<=A.
```

For `k=a+Mn`, (0.2) becomes

```text
s_k=S_(a,n)
   =sum_(j=0)^B 3^j p_j(L+tau*k/M) lambda_j^k,
lambda_j=omega^j.                                    (1.1)
```

The functions `k^i lambda_j^k`, `0<=i<=A`, `0<=j<=B`, are the standard
solutions of a constant-coefficient difference equation with the distinct
roots `lambda_0,...,lambda_B`, each of multiplicity `A+1`.  Because `M>B`,
the roots are distinct.  Therefore any `R` consecutive samples form a
confluent Vandermonde system of rank `R`; fewer than `R` samples have rank at
most their number.

If all phases are taken in each of `r` consecutive cells, then the flattened
indices are exactly

```text
k=0,1,...,Mr-1.                                      (1.2)
```

Thus the exact rank is `min(Mr,R)`, and algebraic injectivity begins at
`Mr=R`.  With

```text
t0=6/5, t1=3/5, s1=33/50,
R=N^(t0+t1+o(1)), r=N^(s1+o(1)),                     (1.3)
```

the least phase exponent is

```text
t0+t1-s1=9/5-33/50=57/50.                            (1.4)
```

This exceeds both the spectrum exponent `t1=3/5` and the observed-cell
exponent `s1=33/50`.  It is a genuine dense sampling construction, not a
rank compression: the total number of scalar observations remains `R`.

The quantity statement is important.  The original Roy theorem supplies
small values only on its `D`-flow packet (or, in the stronger grant used in
the continuation audits, on the whole initial `D`-disk).  Formula (0.2) is
on that same flow, so it is the strongest legitimate phase-cell table one
may grant.  By contrast,

```text
T_(a,n)=P(L+tau*n,3 omega^a)                          (1.5)
```

is horizontal in phase at fixed `Z` and is not Roy-small data.

## 2. Why the DFT does not diagonalize the controlled table

For the unavailable fixed-`Z` table (1.5), the discrete Fourier transform
gives, when `M>B`,

```text
(1/M)sum_(a=0)^(M-1) omega^(-ak) T_(a,n)
 =3^k p_k(L+tau*n),        0<=k<=B.                  (2.1)
```

This is the attractive semisimple decomposition.  It cannot be applied to
the small data (0.2), because

```text
S_(a,n)=sum_j 3^j omega^(aj)
         exp((a/M)tau*partial_Z)p_j(L+tau*n).         (2.2)
```

Taking DFT yields the operator blocks

```text
H_(k-j)(N)
 =(1/M)sum_(a=0)^(M-1)
       omega^(a(j-k)) exp((a/M)tau*N),
N=partial_Z,       N^(A+1)=0.                        (2.3)
```

The constant term of `H_d` is zero for `d!=0`, but for every positive jet
order `h` the coefficient contains

```text
(tau/M)^h/h! * (1/M)sum_a a^h omega^(-ad),            (2.4)
```

which is generally nonzero for all `d`.  Thus (2.3) is a full matrix of
nilpotent leakage blocks.  Exact diagonalization requires recovering all
`A+1` normal jets in every one of the `B+1` spectral blocks, namely rank
`R`.  Equivalently,

```text
T_(a,n)=sum_(h=0)^A (-a*tau/M)^h/h!
        *partial_Z^h P(L+tau(n+a/M),3 omega^a),       (2.5)
```

and values alone do not provide the derivatives in (2.5).  Replacing
`partial_Z` by `D-E` asks for the missing Euler operator and is circular.

This is the exact place where treating phase as an independent second
coordinate would violate the Roy quantifier.

## 3. Hankel, Toeplitz and Prony state dimension

Equation (1.1) gives

```text
chi_M(E)s=0,
chi_M(X)=product_(j=0)^B(X-lambda_j)^(A+1).           (3.1)
```

For a generic coefficient vector every top Jordan coefficient is nonzero,
so no proper divisor of `chi_M` annihilates `s`.  Hence:

```text
minimal recurrence order = R,
generic infinite Hankel rank = R,
known-node Prony sample dimension = R.               (3.2)
```

If the nodes were unknown, classical Prony identification would require
additional samples; knowing the roots cannot lower the amplitude dimension
below `R`.

Since `lambda_j^M=1`, one also has

```text
(E^M-1)^(A+1)s=0.                                    (3.3)
```

But (3.3) has order `M(A+1)`.  Under the necessary `M>B`, this is at least
`(B+1)(A+1)` up to the harmless endpoint convention and is much worse for
the dense choice (0.4).  Subsampling a fixed phase gives the short row
recurrence `(E_n-1)^(A+1)`, but its `M` independent initial rows contain
`M(A+1)` states.  Coupling the rows returns exactly (3.1), not an order-`A`
global recurrence.

Toeplitz displacement rank and FFT multiplication can make the linear
algebra faster.  They do not change either the rank or the inverse norm, so
algorithmic complexity is irrelevant to the negative-exponent ledger.

## 4. Exact determinant and the `9/5` conditioning cost

Take the most economical full-rank rectangle, `Mr=R`, and use its `R`
consecutive flattened samples.  Normalize the physical interval by
`x=k/R`, producing (0.5).  Standard confluent Vandermonde evaluation gives
the exact formula (0.6).  It can also be derived by writing

```text
k^i lambda_j^k=(lambda_j d/dlambda_j)^i lambda_j^k
```

and triangularly converting Euler derivatives to ordinary derivatives.

For `0<=j<l<=B` and `B/M=o(1)`,

```text
|lambda_l-lambda_j|
 =2 sin(pi(l-j)/M)
 =Theta((l-j)/M).                                    (4.1)
```

Moreover,

```text
sum_(0<=j<l<=B) log(l-j)
 =sum_(d=1)^B (B+1-d)log d
 =(1/2)B^2 log B+O(B^2).                             (4.2)
```

Since `M=R/r asymp AB/r`, the cross-root part of (0.6) is

```text
m^2 [ (1/2)B^2 log B-(1/2)B^2 log M+O(B^2) ]
 =-(1/2+o(1)) A^2 B^2 log(A/r).                      (4.3)
```

The factorial and `R^-i` part is only

```text
O(A^2 B log B),                                      (4.4)
```

smaller than (4.3) by a factor of order `B`.  Therefore (0.7) follows.

Every entry of `V` has modulus at most one.  If its singular values are
`sigma_1,...,sigma_R`, then

```text
product sigma_i=|det V|,
min sigma_i <= |det V|^(1/R)
 <=exp(-Omega(R log(A/r))).                          (4.5)
```

Thus an inverse valid on the full coefficient space has logarithmic cost at
least `Omega(R log(A/r))`.  For the current tuple,

```text
R log(A/r)=N^(9/5+o(1)),
9/5 > 27/20.                                         (4.6)
```

This determinant is not used as an arithmetic nonvanishing certificate for
the selected Roy polynomial.  It is a conditioning audit of the proposed
linear recovery operator.  In particular it does not claim that the actual
integral Roy vector lies in the worst singular direction.  Proving that it
uniformly avoids that direction at subcritical cost is exactly the new
arithmetic restricted-frame theorem isolated below.

## 5. A target-specific analytic near-kernel

The preceding full-matrix determinant could in principle overstate the cost
of recovering only the Euler packet.  The following explicit construction
removes that ambiguity on the unrestricted analytic space.

Put `m=A+1`, `q=B+1`, `R=mq`, and define `F` by its Laplace transform

```text
Laplace(F)(s)=product_(j=0)^B (s-j)^(-m).             (5.1)
```

Partial fractions give

```text
F(t)=sum_(j=0)^B p_j(t) exp(jt),      deg p_j<=A.     (5.2)
```

Equivalently, `F` is the convolution of the `B+1` functions

```text
t^A exp(jt)/A!,       0<=j<=B.                        (5.3)
```

It follows at once that `F` has a zero of order `R-1` at the origin and,
for complex `|t|<=r`,

```text
|F(t)| <= exp(B r) r^(R-1)/(R-1)!.                   (5.4)
```

We now show that this near-kernel is visible to the transverse target.  At
the endpoint pole `j=B`, write

```text
g_B(s)=product_(d=1)^B (s-(B-d))^(-m).
```

The constant coefficient `p_B(0)` is the coefficient of `(s-B)^(-1)` in
the partial fraction expansion, hence

```text
p_B(0)=g_B^(A)(B)/A!.                                 (5.5)
```

Expanding at `s=B+x` gives

```text
g_B(B+x)=(B!)^(-m) product_(d=1)^B(1+x/d)^(-m).
```

All coefficients have the same alternating sign.  In particular

```text
|p_B(0)| >= (B!)^(-m).                                (5.6)
```

Normalize `G=F/p_B(0)`.  Then the fixed-`Z` Fourier-mode target satisfies
`p_B^G(0)=1`, while (5.4)--(5.6) give

```text
log sup_(|t|<=r)|G(t)|
 <=m log(B!)+B r+(R-1)log r-log((R-1)!)
 =-R log(A/r)+O(R+B r).                               (5.7)
```

Here `Br` has exponent

```text
t1+s1=63/50<9/5,                                     (5.8)
```

and `A/r=N^(27/50+o(1))`, so (5.7) is
`-Omega(N^(9/5)log N)`.  Any coefficient-blind linear rule recovering even
this single fixed-`Z` Fourier coefficient from the complete initial disk
therefore has norm at least

```text
exp(Omega(N^(9/5)log N)).                             (5.9)
```

This is stronger input than the actual Roy grid and already includes
arbitrarily dense phase oversampling.  Thus oversampling alone cannot beat
the product-rank loss.

The construction deliberately lives in the unrestricted centered basis
`p_j(Z-L)` and uses rational partial-fraction denominators.  Expanding in
`Z` inserts powers of `L`, and clearing all rational denominators has
supercritical height.  Therefore `G` is not a counterexample inside the
actual integral height-`exp(N)` Roy lattice.  Rather, it proves that any
successful improvement must use that arithmetic restriction in an
essential way.

## 6. Why the ordinary large sieve is insufficient

For `A=0`, (2.2) has no nilpotent leakage.  The phase DFT is exact, the
columns are ordinary characters, and Parseval/large-sieve orthogonality
controls the inverse.  For `A>0`, each character is replaced by the chain

```text
lambda_j^k, k lambda_j^k, ..., k^A lambda_j^k.        (5.1)
```

The frequency separation remains `1/M`, while the multiplicity grows as
`A+1`.  An upper large-sieve inequality controls the sampling operator; the
needed propagation is a lower frame bound for this confluent system on a
short interval.  Formula (4.5) shows that the minimal square lower bound is
supercritical.

The classical large sieve also concerns freely chosen scalar amplitudes for
distinct characters.  It does not say that a coefficient vector already
selected by the Waldschmidt--Roy lattice avoids the high-multiplicity near
kernel.  Fast DFT, block Toeplitz solvers, or Prony algorithms compute the
same ill-conditioned inverse and cannot improve its norm.

For background on the exact confluent matrix, see R. Schappelle,
*Matrix Exponentials and Inversion of Confluent Vandermonde Matrices*,
Electronic Transactions on Numerical Analysis 18 (2004), 91--100,
<https://www.emis.de/journals/ETNA/vol.18.2004/pp91-100.dir/pp91-100.pdf>.
This citation supports the confluent representation, not the Schanuel
conclusion or the exponent audit, which are derived above.

## 7. Exact surviving interface

The coupled phase-cell idea reduces the missing assertion to the following
quantified statement.

> **ArithmeticRestrictedPhaseCellFrame.**  For the same integral
> Waldschmidt--Roy polynomial `P_N`, let `S_N` be the samples (0.2) with
> `|n|<=r` and enough phases that `Mr>=R`.  On the actual Roy short lattice,
> not on the full complex coefficient space, the map from `P_N` to the Euler
> packet at fixed `Z=L` has inverse logarithmic norm `o(N^u)`.

Such a theorem would be strong enough: all its input values lie on the same
controlled `D`-flow, and the exact reconstruction would then preserve the
Roy negative exponent.  It must do more than ordinary oversampling.  It has
to use integrality, the coefficient height, and the full Roy grid relations
to prove quantitative avoidance of the confluent near-kernel exhibited by
(0.6)--(0.8).

What is now excluded is more precise:

1. DFT alone cannot use fixed-`Z` phase orthogonality, because those values
   are not known small.
2. The diagonal DFT retains all `R` generalized eigenvectors.
3. Hankel/Toeplitz/Prony retain recurrence rank `R`.
4. Minimal exact dense recovery has inverse-loss exponent `9/5`.
5. The ordinary large sieve supplies no restricted arithmetic lower frame
   bound for the selected Roy lattice; the target-specific spline (5.1)
   rules out a coefficient-blind oversampling repair.

Oversampling plus a genuinely new same-object arithmetic lower-frame
theorem remains open.  No Schanuel conclusion follows from the present
two-dimensional sampling identities alone.

## 8. Reproduction

Run

```text
python computations/check_t4_phase_cell_hankel_dft_observability.py
```

The checker verifies flattening, full rank, the exact recurrence, generic
Hankel rank, fixed-`Z` DFT, diagonal DFT leakage, the confluent determinant,
the target-specific exponential-spline near-kernel, the phase-count
exponent and the final budget comparison.
