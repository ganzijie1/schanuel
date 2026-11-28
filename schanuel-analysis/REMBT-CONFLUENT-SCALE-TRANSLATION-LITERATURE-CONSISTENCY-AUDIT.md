# Confluent scale-translation bridge: literature and consistency audit

Date: 2026-11-27

## 0. Verdict

The finite algebra in `REMBT-CONFLUENT-SCALE-TRANSLATION-SPECTRAL-BRIDGE.md`
is correct but classical.  It is an instance of primary decomposition by
Hermite interpolation, followed by the terminating logarithm of a unipotent
Jordan block.  What is genuinely new is the proposed **interface** that asks a
theta construction to expose those algebraic projectors while preserving the
same Roy-small analytic packet.  No source found supplies that interface.

The displayed one-projector coefficient-denominator estimate

```text
log D_j=O(A B^2+A log A+A log max(1,|U|))             (0.1)
```

is safe in its `A B^2` term, after two qualifications:

1. it is a denominator for representing a projector as a polynomial in orbit
   powers of `S_U`, not an intrinsic denominator of the projector on the
   coefficient module; the intrinsic projector is integral and has
   denominator `1`;
2. for general rational `U`, `|U|` must be replaced by its rational height,
   or the note must assume `U` is a nonzero integer.

A sharper explicit divisor is proved below.  The audit also finds an important
sample-complexity boundary: ordinary scalar orbit samples still require
`(A+1)(B+1)` generic moments.  Reducing this to `B+1` requires **specified
additional jet observations**, not merely the existence of a theta lift or a
multiplicity-one theorem.

```text
MINIMAL_POLYNOMIAL_AND_PRIMARY_DECOMPOSITION:         CLASSICAL_CORRECT
HERMIT_CRT_SPECTRAL_PROJECTORS:                       CLASSICAL_CORRECT
TERMINATING_BLOCK_LOGARITHM:                          CLASSICAL_CORRECT
ONE_PROJECTOR_POLYNOMIAL_DENOMINATOR_O_AB2:           PROVED_WITH_SCOPE
INTRINSIC_COEFFICIENT_MODULE_PROJECTOR_DENOMINATOR:   ONE
RATIONAL_U_ABSOLUTE_VALUE_BOUND:                      FALSE
RATIONAL_U_HEIGHT_REPAIR:                             PROVED
ORDINARY_ORBIT_SAMPLE_COUNT:                          (A+1)(B+1)
THETA_CONFLUENT_JET_SUPPLIER_IN_LITERATURE:           NOT_FOUND
CS2_ANALYTIC_SUPPLIER:                                OPEN
CS3_ROY_SMALLNESS_TRANSFER:                           OPEN
CS5_SINGLE_FINAL_DENOMINATOR_OWNER:                   OPEN
REMBT_RE6_ACTUAL_BIVARIATE_ATTACHMENT:                OPEN
SCHANUEL_PROVED:                                      FALSE
```

## 1. Exact algebra and what is already known

Let `m=A+1`, `lambda_j=2^j`, and

```text
S_U P(Z,W)=P(Z+U,2W).
```

On `W^j Q[Z]_{<=A}`,

```text
S_U=lambda_j exp(U partial_Z).                        (1.1)
```

For `U!=0`, translation on `Q[Z]_{<=A}` has one Jordan block of size
`m`.  Since the `lambda_j` are distinct,

```text
mu_S(X)=product_(j=0)^B (X-lambda_j)^m.              (1.2)
```

The Chinese remainder idempotent satisfying

```text
E_j=1 mod (X-lambda_j)^m,
E_j=0 mod (X-lambda_k)^m, k!=j                       (1.3)
```

is the primary spectral projector.  This is standard Hermite polynomial
functional calculus for Jordan blocks, as presented for matrix functions in
[Higham, *Functions of Matrices*, SIAM](https://doi.org/10.1137/1.9780898717778).
The same translation/difference algebra belongs to the finite operator
calculus of
[Rota--Kahaner--Odlyzko (1973)](https://doi.org/10.1016/0022-247X(73)90172-8).

On the `j`-th block,

```text
N_j=lambda_j^(-1)S_U-I=exp(U partial_Z)-I,
N_j^m=0,

log(I+N_j)=sum_(r=1)^A (-1)^(r+1)N_j^r/r
            =U partial_Z.                            (1.4)
```

This is the ordinary primary matrix logarithm specialized to a unipotent
block.  Thus (1.2)--(1.4), the recovery of `W partial_W=sum j E_j(S_U)`, and
the recovery of `partial_Z` are known finite-dimensional operator calculus.
Their use on the particular Roy coefficient packet is a useful repackaging,
not a new spectral theorem.

## 2. Mahler--Amice and difference-Galois comparison

Mahler's original interpolation theorem expands continuous `p`-adic functions
in the binomial basis; it also gives the derivative coefficients through the
terminating/formal relation `D=log(1+Delta)` in finite degree.  See
[Mahler (1958)](https://doi.org/10.1515/crll.1958.199.23).  Amice's
[1964 interpolation paper](https://doi.org/10.24033/bsmf.1606) develops the
corresponding local-field interpolation framework.  These sources support:

```text
translation <-> exp(U D),
difference  <-> exp(D)-1,
finite logarithm on bounded-degree polynomials.       (2.1)
```

They do not provide a theta-generated set of generalized-eigen jets, nor do
they assert that Roy smallness survives a confluent spectral projection.

Difference Galois theory studies algebraic relations and Galois groups of
difference modules; the modern scope is summarized in the official AMS volume
by [Hardouin--Sauloy--Singer](https://www.ams.org/books/surv/211/).
It can encode `S_U` as a constant-coefficient difference module and recognize
its primary decomposition.  It does not bound the height of the Hermite
functional on a selected Diophantine auxiliary polynomial.  Consequently it
does not imply `CS-2`, `CS-3`, or `CS-5`.

## 3. A rigorous and sharper projector-denominator formula

Fix `j` and put

```text
delta_jk=lambda_j-lambda_k,
g_j(X)=product_(k!=j)(X-lambda_k)^m.                  (3.1)
```

The unique representative of `E_j` of degree less than `m(B+1)` is

```text
E_j(X)=g_j(X) sum_(s=0)^A c_(j,s)(X-lambda_j)^s,     (3.2)
```

where `c_(j,s)` is the coefficient of `Y^s` in

```text
1/g_j(lambda_j+Y)
=product_(k!=j) delta_jk^(-m)
 product_(k!=j)(1+Y/delta_jk)^(-m).                  (3.3)
```

The binomial-series coefficients in (3.3) are integers.  A term indexed by
nonnegative `t_k` with `sum t_k=s<=A` has denominator dividing

```text
product_(k!=j) |delta_jk|^(m+t_k).                   (3.4)
```

For every prime `ell`, the largest valuation needed among these terms is

```text
m sum_(k!=j) v_ell(delta_jk)
 +A max_(k!=j) v_ell(delta_jk).                      (3.5)
```

Hence every coefficient denominator of `E_j` divides the explicit integer

```text
Dproj_j
 = |product_(k!=j) delta_jk|^m
   lcm_(k!=j)(|delta_jk|)^A.                         (3.6)
```

This is sharper than the coarse but also valid

```text
product_(k!=j)|delta_jk|^(m+A).                      (3.7)
```

Since

```text
log_2 |2^j-2^k| < max(j,k),
sum_(k!=j) max(j,k) <= j^2+B(B+1)/2,                 (3.8)
```

(3.6) proves uniformly

```text
log Dproj_j=O(A B^2).                                (3.9)
```

The block logarithm adds at most

```text
log lcm(1,...,A)+jA log 2+log |U|                   (3.10)
```

when `U` is a nonzero integer.  The elementary bound
`log lcm(1,...,A)<=log(A!)=O(A log A)` proves the claimed safe scale.
In fact the `U` contribution in (1.4) is only `log|U|`, so the displayed
`A log|U|` is safe but non-sharp for integral `U`.

For `U=a/b` in lowest terms, translation already contains the coefficient
`U^A=a^A/b^A`.  Thus a uniform rational-step statement needs

```text
O((A+1) log H(U)),  H(U)=max(|a|,|b|),               (3.11)
```

not `A log max(1,|U|)`.  Taking `U=1/M` makes the latter zero while the
translation matrix has denominator `M^A`.

## 4. Intrinsic denominator versus orbit-coordinate denominator

The most important ownership distinction is exact:

```text
E_j(S_U)(sum_k W^k P_k(Z))=W^j P_j(Z).               (4.1)
```

Therefore, in the displayed monomial coefficient basis, `E_j(S_U)` is a
diagonal `0/1` matrix.  Its intrinsic denominator is `1`, independently of
the rational coefficients of `E_j(X)`.  Similarly `partial_Z` and
`W partial_W` are integral matrices in that basis.

The `O(A B^2)` denominator belongs only to the representation

```text
E_j(S_U)=sum_(n< m(B+1)) e_(j,n) S_U^n,              (4.2)
```

when the available data are orbit samples and the coefficients `e_(j,n)`
must be applied before their cancellations are visible.  This yields two
exclusive cases:

1. If the final consumer has direct access to the coefficient module and its
   `W` grading, no `A B^2` denominator may be charged; projection is integral.
2. If it has only orbit evaluations, (4.2) is relevant, but `CS-3` must bound
   both rational coefficient height and the analytic norm of the resulting
   linear combination.  A denominator estimate alone does not prove
   preservation of Roy smallness.

Using all projectors separately can also cost more than the one-projector
bound.  Conversely, the sum `sum jE_j(S_U)=W partial_W` is intrinsically
integral and may exhibit total cancellation.  `CS-5` therefore requires an
actual common-denominator/cancellation calculation at the final observation
map; the phrase “charge once” is not yet a theorem.

## 5. Why ordinary orbit samples still require the full confluent count

For `P_j in W^j Q[Z]_{<=A}`,

```text
S_U^n P_j
=lambda_j^n exp(nU partial_Z)P_j
=lambda_j^n sum_(r=0)^A (nU)^r/r! partial_Z^r P_j.   (5.1)
```

After applying a generic scalar observation, the sequence has the form

```text
y_n=sum_(j=0)^B sum_(r=0)^A c_(j,r)n^r lambda_j^n.  (5.2)
```

The `m(B+1)` functions `n^r lambda_j^n` form the standard confluent
Vandermonde/Prony system.  Generic recovery therefore needs

```text
m(B+1)=(A+1)(B+1)                                   (5.3)
```

scalar moments.  Confluent Prony systems are classical; see, for example,
[Batenkov--Yomdin, SIAM J. Applied Mathematics](https://doi.org/10.1137/110836584)
for the confluent system and its conditioning.

Providing `B+1` orbit nodes can suffice only if every node carries `m`
independent, correctly normalized jet observations.  Those jets must be
identified with the columns in (5.1), and their height and smallness must be
proved.  This is exactly the missing mathematical content of (4.1) in the
bridge note; calling it “vertical multiplicity” does not construct it.

## 6. Theta terminology does not supply `CS-2`

There are at least three different notions of multiplicity in nearby theta
literature:

1. Howe duality/multiplicity one concerns uniqueness of an irreducible theta
   correspondent.  The representation-theoretic source is Howe's
   [*Transcending classical invariant theory*](https://doi.org/10.1090/S0894-0347-1989-0985172-6)
   and its later local refinements.  It does not produce order-`0..A`
   derivatives of one auxiliary polynomial at each scale eigenvalue.
2. Multiplicity of a theta divisor is a vanishing-order/singularity invariant
   of a section on an abelian variety.  It does not automatically give
   independent nonzero jets, and high vanishing can instead kill low jets.
3. Taylor coefficients of theta functions are genuine jets, but a theorem
   identifying them with the generalized-eigen observations in (5.1), with
   controlled arithmetic height and Roy smallness, would be new input.

No primary source located asserts the implication

```text
theta lift or theta multiplicity
 => m independent generalized-eigen jets at every lambda_j
 => same-object Roy smallness after Hermite projection.       (6.1)
```

Accordingly, the literature establishes neither `CS-2` nor the analytic
part of `RE-6`.  Literature existence must not be recorded as an analytic
supplier.

## 7. Corrected interface

The bridge becomes a rigorous conditional interface if its hypotheses are
strengthened to the following typed form:

```text
CS-2a  specify observation maps J_(n,r) on the actual Roy packet;
CS-2b  prove that their matrix is the confluent system in (5.1);
CS-2c  prove rank (A+1)(B+1) using only the allowed B+1 base nodes;
CS-2d  bound the arithmetic height and complex/p-adic norm of every J_(n,r);

CS-3a  distinguish direct coefficient projection (denominator 1) from
       orbit-polynomial reconstruction (denominator dividing (3.6));
CS-3b  prove a norm bound after the full rational linear combination;

CS-5a  compute the common final denominator after all projector cancellations
       and primitive-content removal, rather than multiplying local bounds.
```

At the full Roy scales `A=N^(6/5+o(1))`, `B=N^(3/5+o(1))`, the safe
one-projector polynomial denominator in (3.9) has exponent `12/5`, still
below `52/15`.  The exponent `9/5` applies only to a synchronized restricted
block `A'=B=N^(3/5+o(1))`; no theorem says that block is sufficient for the
full Roy determinant.  Neither comparison is, by itself, evidence that the
actual final consumer pays the cost only once or that the projected Roy
determinant remains small.

```text
ONE_PROJECTOR_FULL_ROY_EXPONENT:                      12/5
RESTRICTED_SYNCHRONIZED_BLOCK_EXPONENT:               9/5
RESTRICTED_BLOCK_SUFFICIENCY_FOR_FULL_ROY:            OPEN
```
