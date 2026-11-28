# Anchored Type-I Hermite--Pade formulation of endpoint height

Date: 2026-11-28

## 0. Exact equivalence

Put `N=floor(s^2/2)`.  For an integer array
`c=(c_(j,r))_(0<=j,r<s)`, define

```text
P_j(z)=sum_(r=0)^(s-1)c_(j,r)z^r,
R_c(z)=exp(sz)+sum_(j=0)^(s-1)P_j(z)exp(jz).         (0.1)
```

Then for every `h>=0`,

```text
R_c^(h)(0)
 =s^h+sum_(j,r)c_(j,r)(h)_r j^(h-r).                (0.2)
```

Consequently the literal endpoint-one integer system

```text
A_s c=-b_s,
(A_s)_(h;(j,r))=(h)_r j^(h-r),
(b_s)_h=s^h,              0<=h<N,                  (0.3)
```

is equivalent to the anchored Type-I Hermite--Pade condition

```text
ord_(z=0) R_c(z)>=N.                                 (0.4)
```

The coefficient of `exp(sz)` is fixed literally to one, and

```text
H(c)=max_(j,r)|c_(j,r)|=max_j H(P_j).               (0.5)
```

Thus the missing endpoint inequality is exactly an integral, anchored,
rectangular Type-I Hermite--Pade height theorem:

```text
there exist P_0,...,P_(s-1) in Z[z], deg P_j<s,
ord_0(exp(sz)+sum_(j<s)P_j exp(jz))>=floor(s^2/2),
log max_j H(P_j)=o(s^2).                             (0.6)
```

```text
ENDPOINT_SYSTEM_IFF_ANCHORED_TYPE_I_HP:              PROVED
HEIGHT_PRESERVED_BY_HP_REFORMULATION:                PROVED
ANCHOR_COEFFICIENT_EQUALS_ENDPOINT_GRADE:            PROVED
INTEGRAL_ANCHORED_HP_LITTLE_O_S2:                    OPEN
SCHANUEL_PROVED:                                     FALSE
```

## 1. Proof of the identity

Leibniz gives

```text
(d/dz)^h(z^r exp(jz))|_(z=0)
 =binom(h,r)r!j^(h-r)
 =(h)_r j^(h-r),                                    (1.1)
```

with the value zero when `r>h`.  Applying (1.1) termwise to (0.1) proves
(0.2), and vanishing of its first `N` derivatives is exactly (0.3).

This is not a heuristic analogy: it is the same integer matrix, the same
affine fiber, and the same coefficient height.

## 2. Endpoint grades are Hermite--Pade anchor levels

Replacing the leading term in (0.1) by `d exp(sz)` gives

```text
A_s c=-d b_s.                                       (2.1)
```

Therefore the grade `d` in the augmented Jacobi-theta lattice is precisely
the coefficient of the distinguished exponential `exp(sz)` in the integral
Hermite--Pade module.  The phase-layer DFT and multilevel theta construction
measure the height distribution among anchor levels.

This explains why a homogeneous Siegel lemma is insufficient.  It may
produce a short nonzero exponential polynomial with distinguished
coefficient zero or `d!=1`.  Dividing by `d` destroys integrality; multiplying
by a modular inverse can cost the full endpoint phase order.

## 3. Relation to existing Hermite--Pade arithmetic

Matala-aho and Seppala study an integer binomial/Vandermonde coefficient
matrix for exponential Hermite--Pade approximation and prove a large common
factor of all maximal minors:

```text
prod_j a_j^(binom(nu_j,2))
prod_(i<j)(a_i-a_j)^min(nu_i^2,nu_j^2).              (3.1)
```

See T. Matala-aho and L. Seppala, *Hermite--Thue equation: Pade
approximations and Siegel's lemma*,
https://arxiv.org/abs/1805.00750, Theorem 2.1.  Their paper explicitly
connects the common divisor of maximal minors with the Bombieri--Vaaler
height gain and with the coordinates of a Hermite--Pade solution.

This is structurally close to the confluent-minor/Smith calculations already
used here.  It does not prove (0.6), for four precise reasons:

1. its displayed system is a homogeneous Type-II/twin system, whereas
   (0.3) is an affine Type-I system with one literal coefficient fixed;
2. the theorem gives a divisor of maximal minors, not a short vector in one
   specified quotient-generator fiber;
3. in the rectangular case the paper itself retains an integer-rank
   hypothesis before applying Bombieri--Vaaler;
4. the required conclusion is `o(s^2)` after all factorial and anchoring
   costs, not merely a nontrivial improvement of a homogeneous Siegel bound.

The strong asymptotic Type-I/Type-II Mahler relation for a fixed number of
exponentials is developed, for example, in A. B. J. Kuijlaars, H. Stahl,
W. Van Assche and F. Wielonsky, *Type II Hermite--Pade approximation to the
exponential function*, https://arxiv.org/abs/math/0510278.  Our number of
exponentials and their polynomial degrees both grow with `s`, so fixed-rank
Riemann--Hilbert asymptotics cannot be inserted without a new uniform
growing-rank theorem.

## 4. Two live ways to use the formulation

### 4.1 Anchored Hermite--Thue minor theorem

Study the maximal minors after adjoining the endpoint column `b_s`, but
retain the cofactor corresponding to the distinguished anchor.  The desired
statement is not a large gcd of all minors; it is a balanced quotient between
that distinguished cofactor ideal and the kernel covolume which yields a
representative with anchor exactly one and height `exp(o(s^2))`.

This is the Hermite--Pade version of the endpoint phase-weighted theta/CVP
problem.

### 4.2 Direct integral Type-I construction

Construct the polynomials `P_j` using a Newton/falling-factorial basis in
the exponent index `j`, so that the fixed coefficient of `exp(sz)` remains
one throughout.  Any denominator clearing must be charged before the height
claim.  A construction with a common scalar multiplier only proves a higher
anchor grade and does not solve (0.6).

## 5. New exact research target

The most economical missing theorem can now be stated without lattice
terminology:

```text
Anchored growing-rank exponential Hermite--Pade theorem.

For every sufficiently large s there are P_0,...,P_(s-1) in Z[z],
deg P_j<s, such that

  exp(sz)+sum_(j<s)P_j(z)exp(jz)=O(z^floor(s^2/2))

and log max_j H(P_j)=o(s^2).
```

It is exactly equivalent to the unresolved integral endpoint-height gate.
It is not claimed as proved.

## 6. Reproduction

Run

```powershell
python computations/check_t4_h3_anchored_type_i_hermite_pade.py
```

The checker verifies (0.2)--(0.5) symbolically and on exact endpoint
certificates for small `s`.
