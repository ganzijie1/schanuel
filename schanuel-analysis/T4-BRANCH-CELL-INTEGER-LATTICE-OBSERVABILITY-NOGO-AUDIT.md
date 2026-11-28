# T4 branch-cell integer-lattice observability audit

Date: 2026-11-27

## 0. Verdict

Put

```text
L=log 3,                 tau=2 pi i,
z_n=L+n tau,
q(X)=sum_(i=0)^A c_i X^i in Z[X],     H(q)<=Q.       (0.1)
```

This note tests whether the integer coefficient lattice, by itself, can
propagate very small values at the first `r` logarithm branches to the next
`A-r` branches.  It cannot.  Define the lattice-restricted observability
constant

```text
mu_(A,r)(Q)=min_(0!=c in Z^(A+1), ||c||_infty<=Q)
             max_(0<=n<r)|q(z_n)|.                  (0.2)
```

A direct simultaneous Dirichlet argument gives

```text
log mu_(A,r)(Q)
 <= -((A+1)/(2r)-1)log Q+O(A log(r+2)+log A).        (0.3)
```

The factor `2r` counts real and imaginary constraints; no unproved
algebraic independence is used.  For the active Roy scales

```text
A=N^(6/5+o(1)),       r=N^(33/50+o(1)),
log Q=N^(1+o(1)),     u=27/20,                       (0.4)
```

the leading negative power in (0.3) is

```text
1+6/5-33/50=77/50>27/20.                            (0.5)
```

Consequently, for all sufficiently large `N`, there is a nonzero integer
polynomial of the permitted degree and height for which

```text
|q(L+n tau)|<exp(-N^u),       0<=n<r.               (0.6)
```

This polynomial cannot remain small.  If `k=deg q`, then

```text
Delta^k(q(L+n tau))|_(n=0)=k! tau^k c_k,             (0.7)
```

and hence

```text
max_(0<=n<=k)|q(L+n tau)| >= k! |tau|^k/2^k
                              =k! pi^k.              (0.8)
```

Since (0.6) is eventually smaller than one, (0.8) first forces `k>=r`
and then forces at least one unobserved branch `r<=n<=k<=A` to satisfy

```text
|q(L+n tau)|>=k! pi^k>1.                             (0.9)
```

Thus even the strict lattice `Z[X]`, coefficient height `exp(N)`, and a
super-Roy small initial branch packet do not imply smallness on the later
cells.  This is an explicit integer **near-kernel**, not an analytic
condition-number heuristic.

The consecutive-node algebra is nevertheless perfectly nondegenerate.  In
the intermediate coefficient lattice of the polynomial `q(L+tau n)` in
`n`, the evaluation matrix has Smith factors

```text
0!,1!,...,A!,                                         (0.10)
```

and the full branch evaluation determinant is

```text
tau^(A(A+1)/2) product_(j=1)^A j!.                   (0.11)
```

There is no contradiction between (0.3) and (0.10).  The change from
integer coefficients of `q(X)` to coefficients in `n` contains the
periods `L` and `tau`; it is not a unimodular map over `Z`.  Smith form
proves exact rank and finite divisibility, while (0.3) measures the
Archimedean position of the integer lattice after this period-valued map.

```text
CONSECUTIVE_INTEGER_NODE_SMITH_FACTORS:            0!,1!,...,A!
BRANCH_EVALUATION_DETERMINANT:                     tau^(A(A+1)/2) PROD_j(j!)
EXACT_INTEGER_KERNEL:                              ABSENT
INTEGER_NEAR_KERNEL_AT_FIRST_r_CELLS:              PRESENT
NEAR_KERNEL_NEGATIVE_POWER_ON_ROY_SCALE:           77/50
AVAILABLE_ROY_NEGATIVE_POWER:                      27/20
FORCED_LATER_BRANCH_ESCAPE:                        AT_LEAST_k!_pi^k
INTEGRALITY_PLUS_HEIGHT_PROPAGATES_CELL_SMALLNESS: FALSE
WHOLE_DISK_PROPAGATION_DISPROVED_BY_THIS_AUDIT:    FALSE
SCHANUEL_PROVED:                                   FALSE
```

## 1. Exact evaluation matrix, determinant, and Smith form

Let `d=A+1` and write

```text
f(n)=q(L+tau n)=sum_(j=0)^A b_j n^j.                (1.1)
```

Binomial expansion gives

```text
b_j=tau^j sum_(i=j)^A binom(i,j)c_i L^(i-j).         (1.2)
```

The coefficient map `c -> b` is triangular, with diagonal

```text
1,tau,tau^2,...,tau^A.                              (1.3)
```

Let `V_A=(n^j)_(0<=n,j<=A)`.  Then the branch evaluation matrix factors as

```text
E_A=( (L+n tau)^i )_(n,i)=V_A T_(L,tau),             (1.4)
```

where `T_(L,tau)` is (1.2).  Therefore

```text
det E_A
 =det V_A det T_(L,tau)
 =product_(0<=m<n<=A)(n-m) tau^(A(A+1)/2)
 =tau^(A(A+1)/2) product_(j=1)^A j!.                 (1.5)
```

For the integer matrix `V_A`, change from powers `n^j` to falling
factorials `(n)_j`.  The change is unitriangular over `Z`, while

```text
(n)_j=j! binom(n,j).                                 (1.6)
```

The Pascal matrix `(binom(n,j))` is lower unitriangular.  It follows that

```text
Smith(V_A)=diag(0!,1!,...,A!).                       (1.7)
```

This is the exact finite-place statement.  It does **not** give a Smith
form for `E_A` over `Z`, because `T_(L,tau)` is period-valued.  Treating
`tau^j` as integer Smith factors or the translation by `L` as a rational
unimodular shear would assume precisely the unavailable arithmetic bridge.

Finite differences give the corresponding triangular inverse.  For a
degree-`k` polynomial,

```text
Delta^k f(0)
 =sum_(n=0)^k (-1)^(k-n)binom(k,n)f(n)
 =k! tau^k c_k.                                      (1.8)
```

The last equality uses only that the leading coefficient of `f(n)` is
`tau^k c_k`.  Since the absolute row sum in (1.8) is `2^k`, (0.8) follows.

## 2. The lattice near-kernel theorem

The following elementary bound is enough and keeps all constants visible.

> **Proposition 2.1 (branch-cell Dirichlet near-kernel).**
> Let `z_0,...,z_(r-1)` be complex numbers with
> `max(1,|z_n|)<=R`.  Put `d=A+1` and let `Q>=1`.  If
> ```text
> K=floor((Q+1)^(d/(2r))/2)>=1,                      (2.1)
> ```
> then there is a nonzero `q in Z[X]`, `deg q<=A`,
> `H(q)<=Q`, such that, provided
> `(Q+1)^(d/(2r))>=4`,
> ```text
> max_(n<r)|q(z_n)| <= 16 d Q R^A/(Q+1)^(d/(2r)).    (2.2)
> ```

To prove it, consider the `(Q+1)^d` coefficient vectors
`c in {0,...,Q}^d`.  Every real and imaginary component of every evaluation
lies in an interval of length at most `2dQR^A`.  Divide each of the `2r`
intervals into `K` equal pieces.  Since

```text
K^(2r)<(Q+1)^d,                                     (2.3)
```

two coefficient vectors land in the same box.  Since the hypothesis gives
`K>=(Q+1)^(d/(2r))/4`, their difference is a nonzero integer vector of sup
norm at most `Q`, and the real and imaginary coordinate widths (and then
the complex modulus) give the deliberately rounded constant `16` in
(2.2).  Counting the imaginary component at the real point `z_0=L` as a
constraint only weakens the estimate, so no special-case saving is being
hidden.

Taking logarithms gives

```text
log mu_(A,r)(Q)
 <= log(16d)+log Q+A log R-(d/(2r))log(Q+1).          (2.4)
```

For `z_n=L+2 pi i n`, one may take `R=C(r+1)`.  Substitution of (0.4)
into (2.4) gives

```text
log mu_(A,r)(Q)
 <=-1/2 N^(77/50+o(1))+N^(6/5+o(1))+N^(1+o(1))
 <=-N^(77/50+o(1)).                                  (2.5)
```

The harmless constant in the last `o(1)` absorbs `1/2`.  Since
`77/50-27/20=19/100`, (0.6) follows with room to spare.

If the observed cells are centered, say `|n|<=r`, repeat the proof with
`2r+1` complex samples.  The coefficient `1/2` in the leading term changes
by a fixed factor, but its power remains `77/50`.  Hence centering the Roy
disk does not change the exponent conclusion.

More generally, the construction beats a requested smallness exponent
`u` whenever

```text
(A/r)log Q >> N^u+A log(r+2).                        (2.6)
```

The statement `r=o(A)` alone is not a quantitative substitute for (2.6):
if `r` is too close to `A`, the Dirichlet gain may be smaller than the
requested negative exponent.  On the active Roy tuple, (2.6) holds
strictly.

### 2.1 Exact relation with a two-period measure

For every sampled cell define

```text
Q_n(X,Y)=q(X+nY) in Z[X,Y].                          (2.7)
```

Then

```text
q(L+n tau)=Q_n(L,tau),                               (2.8)
deg Q_n<=A,
log H(Q_n)<=log Q+A log(1+n)+O(A).                   (2.9)
```

Consequently `mu_(A,r)(Q)` is exactly a simultaneous transcendence
measure for the special translated family

```text
{q(X+nY): 0<=n<r, q in Z[X]}.                        (2.10)
```

This identifies what is hidden by the phrase "the integer structure should
exclude the polynomial-in-the-cell-index near-kernel."  Over `C`, a
degree-`A` cell polynomial can contain

```text
product_(n in S)(T-n),       |S|=r<A,                (2.11)
```

so discrete Remez gives no control outside `S`.  Requiring the original
polynomial to lie in `Z[X]` prevents those roots from being inserted
exactly at `X=L+n tau`; every such branch is transcendental.  Quantitatively,
however, excluding approximate versions of (2.11) is precisely a lower
bound for (2.10), hence a two-period measure at `(L,tau)` for this
translated family.

The distinction between full and restricted measures is important.

* A lower bound for every bivariate integer polynomial at `(L,tau)` is a
  general two-period transcendence measure and is stronger than needed.
* A lower bound only for (2.10) is the exact lattice-restricted
  observability statement considered here.
* A lower bound only on the actual sublattice selected by the Roy
  construction could be weaker and is not refuted unless that sublattice
  contains the vectors produced by Proposition 2.1.

For the full translated family, Proposition 2.1 already supplies the
opposite upper bound (2.5).  Therefore no uniform measure of the form

```text
max_(n<r)|Q_n(L,tau)| >= exp(-N^u+o(N^u))            (2.12)
```

can hold in the active degree-height box.  This is stronger than saying
that no suitable theorem is currently known: (2.12) is false.

## 3. Escape from the observed cells is exact

Take the polynomial supplied by Proposition 2.1 on the Roy scale.  Its
first `r` values are eventually smaller than one.  Let `k=deg q`.

If `k<r`, all values in the finite-difference identity (1.8) are observed,
but (1.8) gives

```text
max_(0<=n<=k)|q(z_n)|>=k!pi^k>=1,                    (3.1)
```

where the case `k=0` says that a nonzero integer constant has absolute
value at least one.  This contradicts (0.6), so `k>=r`.

Apply (1.8) again.  At least one of `f(0),...,f(k)` has absolute value at
least `k!pi^k`.  None of the first `r` values can be that entry.  Hence
there is an `n` with

```text
r<=n<=k<=A,       |q(z_n)|>=k!pi^k.                  (3.2)
```

This makes the failure of propagation sharp in sign as well as in rank:
the initial values can be smaller than the required Roy scale, while a
later value is not merely uncontrolled but larger than one.

For a small numerical witness, take

```text
q(X)=-2+3X+X^2+8X^3-9X^4.                           (3.3)
```

Then

```text
|q(log 3)| < 5.37 10^(-6),
|q(log 3+2 pi i)| > 1.47 10^4.                      (3.4)
```

This finite example is illustrative only; Proposition 2.1 supplies the
asymptotic family needed for the budget statement.

## 4. Why transcendence does not repair observability

Every `z_n` is transcendental: if a nonzero `z_n` were algebraic, the
Lindemann--Weierstrass theorem would make `exp(z_n)` transcendental, whereas

```text
exp(z_n)=3.                                          (4.1)
```

Thus evaluation at even one branch has no exact kernel on `Z[X]`.  The
near-kernel theorem shows why exact injectivity is irrelevant to the
required quantitative inference.  A lattice may inject into a complex
space while its shortest evaluated vector is exponentially smaller than
the target budget.

Nor does (1.5) provide a product-formula lower bound.  Its determinant lies
in the period ring generated by `tau`, and the translation shear contains
`L`.  It is not the determinant of an integral or number-field lattice
map.  Algebraic independence of `L` and `tau` would imply additional exact
injectivity statements, but Schanuel is being used to prove such period
independence, so it cannot be assumed.  More importantly, even algebraic
independence is qualitative and is compatible with the quantitative
near-kernels of Proposition 2.1.

A transcendence measure strong enough to propagate (0.6) would have to
contradict the explicit Dirichlet upper bound (2.4), which is impossible
for arbitrary integer polynomials in this degree-height box.  It could
only succeed by using extra restrictions selecting the actual Roy
polynomial, not by using `q in Z[X]`, its degree, and its height alone.

## 5. Exact scope and remaining interface

This audit rules out the implication

```text
integer coefficients + degree A + height exp(N)
 + smallness at r branch cells
 => smallness at the later branch cells.             (5.1)
```

It does not construct a polynomial small on the complete complex disk
`|t|<=r`, nor one satisfying every Roy real-grid derivative constraint.
A disk supremum contains continuum information and is strictly stronger
than the cell packet used here.  Therefore this note does not supersede
the analytic-continuation audit and does not disprove a future theorem
that exploits the full same-object Roy construction.

What it does prove is that the proposed
`ArithmeticPeriodCellObservability` interface cannot be obtained from an
integer-lattice/Smith argument applied only to the sampled values.  Any
successful theorem must expose an additional constraint on the selected
Roy polynomial that excludes the Dirichlet near-kernel, for example:

1. a common complex norm controlling the whole imaginary segment;
2. an adelic quotient on which the actual Roy vector, not every integer
   coefficient vector, has a product formula;
3. a structural recurrence linking the real Roy grid to all period cells
   with loss `o(N^u)`.

The factorial Smith form and determinant already give all available exact
linear algebra.  The remaining gap is a same-object analytic or adelic
restriction, not uncomputed rank or finite content.

## 6. Reproduction

Run

```text
python computations/check_t4_branch_cell_integer_lattice_observability.py
```

The checker verifies the consecutive Vandermonde determinants and Smith
factors, the symbolic finite-difference identity, the Dirichlet box count,
the active exponent inequalities, and the numerical integer near-kernel
(3.3)--(3.4).
