# T4 cross-h boundary-cancellation audit

Date: 2026-11-27

## 0. Verdict

Cross-derivative triangular differences cannot eliminate the truncation
boundary while retaining enough rank for the selected Roy minor.

Recall the exact split on the origin kernel:

```text
Q_h(X)=J_(<h) A_h(X)+X^h E_h(X),       deg E_h<=B-1,
A_h(X)=(D^hP)(log(1+X),1+X)/X^(T-h).              (0.1)
```

The union of all clean pieces `J_(<h) A_h`, for `0<=h<=A`, has functional
rank at most `A`.  Indeed these coefficients are triangular combinations of
only the next `A` jets of the same exponential polynomial,

```text
f_P^(T)(0), f_P^(T+1)(0), ..., f_P^(T+A-1)(0).      (0.2)
```

Consequently any exact row combination which kills every `E_h` has rank at
most `A`.  If a transformation leaves boundary rank `s`, its total rank is at
most `A+s`.  For

```text
r=dim Lambda_T=(A+1)(B+1)-T,
```

a nonzero `r x r` minor therefore requires at least `r-A` genuinely
uncontrolled boundary directions.  At the active scales `r-A` is large.

```text
CROSS_H_COMPLETE_BOUNDARY_CANCELLATION_RANK:     AT_MOST_A
PARTIAL_CANCELLATION_TOTAL_RANK:                 AT_MOST_A_PLUS_S
BOUNDARY_DIRECTIONS_REQUIRED_FOR_FULL_MINOR:     AT_LEAST_R_MINUS_A
TRIANGULAR_DIFFERENCE_ALONE_CLOSES_PRODUCT:      FALSE
LABEL_COMPATIBLE_BOUNDARY_ESTIMATE:               OPEN
SCHANUEL_PROVED:                                 FALSE
```

## 1. Why the clean rank is only A

Write `f_P(z)=P(z,e^z)`.  Since `P in Lambda_T`,

```text
f_P(z)=sum_(m>=T) b_m z^m.
```

Applying `D^h` to `P` corresponds to differentiating `f_P` `h` times.
Changing from `z` to `X=e^z-1` is a triangular coordinate change with unit
linear coefficient.  After division by `X^(T-h)`, the coefficients of
degrees `0,...,h-1` are therefore triangular linear combinations of

```text
b_T,...,b_(T+h-1).
```

Taking the union over `h<=A` introduces only `b_T,...,b_(T+A-1)`.  This
proves

```text
rank(P |-> (J_(<h) A_h)_(0<=h<=A)) <= A.            (1.1)
```

Evaluation at any number of selected nodes and arbitrary rational row
combinations cannot increase this rank.

## 2. Complete and partial cancellation

Let `L` be the matrix of the clean evaluations and `E` the matrix of all
boundary evaluations `p_n^h E_h(p_n)` on any source subspace of
`Lambda_T`.  The normalized conormal packet is

```text
Beta=L+E.                                             (2.1)
```

If a row transformation `W` cancels the boundary exactly, then

```text
W E=0,       rank(W Beta)=rank(W L)<=A.               (2.2)
```

More generally, if `rank(W E)=s`, subadditivity gives

```text
rank(W Beta)<=rank(W L)+rank(W E)<=A+s.               (2.3)
```

Thus `rank(W Beta)=r` forces `s>=r-A`.  This conclusion includes arbitrary
cross-`h` finite differences, triangular combinations, confluent
Vandermonde transforms and mixtures of levels.  It is independent of how
the transformation is found.

## 3. Finite-place labels

For a fixed nonzero row-labelled minor, first factor

```text
gamma_(p,h)=p^(T-h) beta_(p,h)
```

from its rows.  Subsequent rational row operations on `Beta` do not erase
that already identified determinant factor, but their denominators and
Vandermonde determinant must be charged.  The rank obstruction above is
stronger: even before those height charges, complete boundary cancellation
leaves too few clean directions.

Combining unnormalized scalar rows directly is worse.  Distinct levels use
coprime primes, and different derivative depths use different powers, so a
scalar difference retains only a gcd-sized divisor unless its coefficients
are multiplied by the missing prime powers.  Those multipliers repay the
claimed finite gain in archimedean height.

## 4. Exact experiments

The checker constructs `Q_h` on saturated integral origin kernels, splits
every evaluation into `L+E`, and computes exact rational ranks.  Tested
tuples include

```text
(A,B,T)=(1,2,3),(2,2,4),(2,3,6),(3,3,7),(3,4,8),(4,4,9).
```

In every case the clean matrix has rank exactly `A`; the left kernel of the
boundary matrix acts on the full packet with clean rank at most `A`.
Additional deterministic partial transformations satisfy (2.3) exactly.

These calculations are regression evidence; inequalities (1.1)--(2.3) are
the uniform proof.

## 5. Consequence

The remaining viable interface cannot be a pure cancellation of the
`E_h`.  It must prove an analytic/height estimate for at least `r-A` boundary
directions, or replace the conormal functional by a new integral functional
whose normalized outputs are analytically owned in `r` independent
directions.

## 6. Reproduction

Run:

```powershell
python computations/check_t4_cross_h_boundary_cancellation.py
```
