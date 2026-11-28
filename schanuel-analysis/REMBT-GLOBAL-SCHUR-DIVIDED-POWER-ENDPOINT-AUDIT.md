# Global Schur divided-power factorial endpoint audit

Date: 2026-11-28

## 0. Verdict

There is a canonical rank-`n` arithmetic endpoint which owns the HCIZ
factorial

```text
F_n=product_(k=0)^(n-1) k!.
```

It is the ordinary-to-divided-power lattice comparison

```text
C_F(n)=[M_n --iota_n--> Gamma_n],
iota_n=diag(0!,1!,..., (n-1)!).                    (0.1)
```

Its finite cokernel has order `F_n`, and its top exterior section is the
denominator of the lowest Schur cell in the exponential-kernel
Cauchy--Binet expansion.  This gives a genuine global owner for `F_n`; it
does not reuse either finite Hasse numerator.

The endpoint maps canonically to the *associated graded* (lambda-zero)
line of the exponential-kernel determinant.  It does not presently admit a
based integral map to the full GESD section.  The Schur tail is a filtered
lift, not an integral unit at every prime.  In the first relevant GESD
example, `n=4`, the actual polynomial is `1-2U^2`, whose coefficient content
is one, whereas `F_4=12`.  Thus an integral based attachment which simply
factors `F_n` from the full GESD section is impossible.

The signed shuffle divisor is also realized exactly, but as the determinant
of a virtual perfect complex.  Negative local lengths are legitimate there;
even when every signed length is nonnegative, the virtual complex need not
be a single finite cokernel.

```text
GLOBAL_RANK_N_FACTORIAL_ENDPOINT:                    CONSTRUCTED
FACTORIAL_ENDPOINT_COKERNEL_ORDER:                   F_n
FACTORIAL_ENDPOINT_SMITH_FACTORS:                    (0!,1!,...,(n-1)!)
LOWEST_SCHUR_CELL_SAME_OBJECT_ATTACHMENT:            PROVED
SIGNED_SHUFFLE_VIRTUAL_PERFECT_COMPLEX:               CONSTRUCTED
SIGNED_SHUFFLE_IS_ALWAYS_FINITE_COKERNEL:             FALSE
FINITE_HASSE_NUMERATOR_RECOUNTED:                    FALSE
MAP_TO_LAMBDA_ZERO_EXPONENTIAL_KERNEL_LINE:           CONSTRUCTED
FORMAL_GESD_HAS_UNIVERSAL_F_N_CONTENT:                FALSE
LOG2_ALGEBRAIC_P_ADIC_SPECIALIZATION:                 UNAVAILABLE
BASED_INTEGRAL_MAP_TO_ACTUAL_FULL_GESD:               OPEN
MINIMAL_FULL_GESD_CONTENT_OBSTRUCTION:                (n,F_n,D)=(4,12,1-2U^2)
HCIZ_F_N_SAME_OBJECT_CANCELLATION_IN_FULL_GESD:       NOT_PROVED
SCHANUEL_PROVED:                                      FALSE
```

## 1. The rank-n arithmetic endpoint

Let `E_Q` have basis `e_0,...,e_(n-1)`.  Inside it put

```text
Gamma_n = direct_sum_(k=0)^(n-1) Z gamma_k,
M_n     = direct_sum_(k=0)^(n-1) Z m_k,
m_k=k! gamma_k.                                     (1.1)
```

Thus `M_n` is the ordinary-power lattice and `Gamma_n` is the
divided-power lattice.  Give the two-term based complex `C_F(n)` in (0.1)
degrees zero and one.  It is injective and

```text
H^0(C_F(n))=0,
H^1(C_F(n))=direct_sum_(k=0)^(n-1) Z/(k!),
|H^1(C_F(n))|=F_n.                                  (1.2)
```

The displayed diagonal entries are already a Smith chain because
`k! | (k+1)!`.  Consequently the determinant-line section is literally
`F_n`, with no choice of nodes and no Hasse derivatives.

This is a global endpoint: its rank is the rank `n` of the exponential
kernel, rather than the number of local node labels.  It is also independent
of the two collision lattices.  Therefore its divisor is not one of the
ordinary/Hasse comparison factors `F_r^s`, nor one of the confluent
Vandermonde factors `F_s^(r^2)`.

## 2. Exact attachment to the lowest Schur cell

For finite node lists `x=(x_i)` and `y=(y_j)`, write

```text
E(t)_(i,j)=exp(t x_i y_j).
```

The exterior Cauchy--Binet identity is

```text
det E(t)
 =sum_(0<=k_1<...<k_n)
   det(x_i^(k_a)) det(y_j^(k_a))
   t^(sum k_a) / product_a k_a!.                   (2.1)
```

The unique least-degree index is `K_0=(0,1,...,n-1)`.  Hence, with
`N=n(n-1)/2`,

```text
[t^N] det E(t)=Delta(x) Delta(y)/F_n.               (2.2)
```

Equation (2.2) is the required same-object statement: `C_F(n)` compares the
ordinary and divided-power bases of the very sequence space used in (2.1),
and its top exterior section supplies exactly the denominator of the
`K_0` Pluecker coordinate.

At chain level, orient the comparison on one side of the kernel.  If
`X_ord=(x_i^k)` and `X_dp=(x_i^k/k!)`, then after rational base change the
based evaluation square is

```text
       M_n  --iota_n-->  Gamma_n
        |                  |
     X_ord               X_dp
        |                  |
       O_x  -----id----->  O_x,

X_dp iota_n = X_ord.                                (2.3)
```

The least cell of the kernel factors as

```text
X_ord diag(1/0!,...,1/(n-1)!) Y_ord^t
       =X_dp Y_ord^t.                               (2.4)
```

Taking top wedges of (2.3)--(2.4) gives (2.2).  This is the precise based
map supplied by `C_F(n)`: the inverse of its determinant section occurs
once in the middle sequence lattice.  Placing independent copies on both
the `x` and `y` sides would incorrectly produce `F_n^2`.

Indexing `k_a=lambda_(n+1-a)+a-1` rewrites the remaining summands as the
usual Schur cells.  Thus the natural target of `C_F(n)` is not an unrelated
Hasse determinant but the lambda-zero associated-graded line of the global
exponential-kernel determinant.

## 3. Rees interface and the missing full-GESD map

Filter (2.1) by `sum k_a-N`, or equivalently retain the scaling parameter
`t`.  After extracting the leading term one obtains over `Q[[t]]`

```text
det E(t)
 =t^N Delta(x)Delta(y)/F_n * I_(x,y)(t),
I_(x,y)(0)=1.                                       (3.1)
```

Therefore there is a canonical determinant-line map

```text
C_F(n) --> gr_0(det E),                             (3.2)
```

after adjoining the two Vandermonde determinant lines.  This is a statement
about the lambda-zero line of the exponential-kernel Rees object.  It is
not yet a chain map to the actual GESD complex.  Collision to ordinary or
Hasse jets commutes with taking this associated graded, provided the
corresponding collision factors are recorded once.

What is missing is an integral filtered trivialization of the tail
`I_(x,y)(t)` which survives the HCIZ collision and the specialization
`U=log 2`.  A rational formal unit is insufficient.  Already the first
nonconstant normalized Schur coefficient can contain a prime denominator;
for `n=2` it is `(sum x_i)(sum y_j)/2`.  Consequently (3.2) cannot be
promoted prime by prime merely because `I(0)=1` over `Q`.

There is also a direct finite obstruction to the simplest promotion.  For
the actual GESD observation rectangle `(A,B)=(1,1)`, so `n=4`,

```text
D_(1,1)(U)=1-2U^2,
content_Z[U](D_(1,1))=1,
F_4=12.                                             (3.3)
```

Hence no based integral factorization of the form

```text
wedge^4 J_(2,1)=F_4 * sigma,  sigma integral,        (3.4)
```

exists.  More generally, a chain map to the full GESD must include an
explicit tail object whose determinant cancels the apparent local
denominators and whose specialization is the actual HCIZ Schur sum.  A map
only to `gr_0`, or a scalar equality after tensoring with `R`, does not meet
this requirement.

There are two coefficient rings here and they must not be conflated.  The
formal observation determinant satisfies

```text
D_(A,B)(U) in Z[U],                                  (3.5)
```

but its variable `U` occurs in the additive translation while the
multiplicative orbit is fixed at `2`.  It is identified with the
exponential kernel `exp(xy)` only at the archimedean specialization
`U=log 2`.  Formula (3.3) shows that `D_(A,B)(U)` itself has no universal
`F_n` content.  On the other hand `log 2` is transcendental, so this
specialization does not place the section in a number field with canonical
`p`-adic valuations.  One cannot transfer the divisor of `C_F(n)` into a
product formula by writing `v_p(log 2)` or by independently choosing a
`p`-adic logarithm of `2`.  Such choices are not the same specialization of
one algebraic section.

This is the minimal categorical boundary:

```text
available category: based perfect Z-complexes plus Rees filtration;
proved target:      gr_0 of the exponential-kernel determinant line;
missing target:     the filtered/full GESD line with integral tail map;
required interface: a based filtered quasi-isomorphism over one global
                    coefficient object, commuting with collision and the
                    actual U=log 2 archimedean specialization.          (3.6)
```

## 4. The signed shuffle complex

Let `n=rs=RH`.  In the determinant Picard group define

```text
C_sh(r,s;R,H)
 = C_F(n)
   direct_sum C_F(H)[1]^R
   direct_sum C_F(r)[1]^s
   direct_sum C_F(R)[1]^(H^2)
   direct_sum C_F(s)[1]^(r^2).                     (4.1)
```

Here `[1]` inverts the determinant line.  Its canonical rational section is

```text
tau_sh
 =F_n/[F_H^R F_r^s F_R^(H^2) F_s^(r^2)],           (4.2)
```

and therefore

```text
v_p(tau_sh)=sh_p(r,s;R,H).                          (4.3)
```

This constructs the previously unattached *abstract signed divisor* as an
honest virtual perfect complex.  It deliberately does not claim that (4.1)
is concentrated in one cohomological degree.  For example,

```text
(r,s;R,H)=(2,3;3,2): tau_sh=135,
```

but the shifted denominator summands and the numerator summand both have
nonzero torsion cohomology.  The integer `135` is their Euler order ratio,
not the order of the displayed complex's sole cokernel.  Conversely
`(9,3;3,9)` has `sh_2=-9`, which is perfectly meaningful for a fractional
determinant line and impossible as the length of a finite cokernel.

## 5. No Hasse double counting

The construction has three separate lines:

```text
global sequence comparison:          C_F(n),
x- and y-collision determinants:     confluent Hasse/ordinary complexes,
full exponential-kernel evaluation:  filtered Schur completion.         (5.1)
```

Only the first contributes `F_n`.  The collision lines contribute
`F_r^(2s) F_s^(2r^2)` in ordinary normalization, or the consistently
reduced factors in Hasse normalization.  Formula (4.1) subtracts local
factorial lines only in a virtual comparison; it does not add their Smith
lengths to the HCIZ numerator a second time.

Thus this endpoint resolves the ownership question for the lambda-zero
cell but not the cancellation question for the full determinant.  Closing
the latter requires the filtered tail map in (3.6), not another valuation
identity.

## 6. Exact status

The new tool is useful because it replaces the phrase "the HCIZ denominator
comes from a factorial" by a literal based complex, its Smith factors, its
exterior map, and its exact associated-graded consumer.  It also explains
why the signed shuffle divisor naturally has signs.

It does not lower the established `18/5` inverse exponent.  Such a lowering
would be valid only after constructing the full filtered attachment and
showing that the resulting integral exterior class is the one consumed by
GESD and by the final marked endpoint.
