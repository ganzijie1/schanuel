# T4 post-sieve Bezout height audit

Date: 2026-11-27

## 1. Verdict

Let

```text
q_1,...,q_m in Z[V],       deg q_i <= A,
H=max(2,max_i ||q_i||_infinity),
(q_1,...,q_m)=Z[V].                                      (1.1)
```

A completely explicit Sylvester--local-lifting--Smith construction gives

```text
log(1+sum_i ||b_i||_1)
 <= O(A(log H+log(mA)))                                  (1.2)
```

for an integral identity

```text
sum_i b_i q_i=1.                                         (1.3)
```

The implicit constant in (1.2) is absolute.  Section 2 gives a literal
formula with no asymptotic constant.  The multiplier degree produced by this
construction is much larger,

```text
O(m A log |R|)=O(m A^2(log H+log(mA))),                  (1.4)
```

where `R` is one nonzero seed resultant.  Thus even a height-acceptable
certificate would need a separate moving-window/degree compatibility proof.

The leading product `A log H` is sharp for data described only by (1.1).  For
every `m>=3`, `A>=1`, and `H>=2`, the unit-ideal tuple

```text
V^A, HV-1, HV-1,...,HV-1                                (1.5)
```

contains a monic output and has a pair with resultant `+/-1`, yet every
Bezout identity has

```text
sum_i ||b_i||_1 >= 1+H+...+H^(A-1),                     (1.6)
```

while an identity of `l1` size at most twice this scale is explicit.  Hence

```text
inf_b log(1+sum_i ||b_i||_1)=Theta(A log H).             (1.7)
```

Consequently neither extra outputs, a monic member, one unit resultant, nor a
balanced resultant tree gives a generic maximum-like height bound.

At the current scaling

```text
A=N^(6/5+o(1)),       u=27/20,
h_N=log H_N=N^(eta+o(1)),                                (1.8)
```

the generic certificate has exponent `6/5+eta` and is subcritical exactly
when

```text
eta < u-6/5=3/20.                                       (1.9)
```

The assumption `log H_N=o(N^u)` alone is therefore insufficient.  For the
current Roy-small output estimate `log H_out=N^(1+o(1))`, the Sylvester/Smith
cost has exponent

```text
6/5+1=11/5 > 27/20,                                     (1.10)
```

so it is decisively supercritical.  A post-sieve proof must return not merely
a unit ideal, but a structurally well-conditioned unimodular row or its
Bezout row directly.

```text
GENERIC_UNIT_IDEAL_BEZOUT_LOG_L1: O(A(log H+log(mA)))
GENERIC_BOUND_EXPONENT: 6/5+eta
GENERIC_SUBCRITICAL_HEIGHT_THRESHOLD: eta<3/20
LOG_H_ONLY_o(N^u)_SUFFICIENT: FALSE
CURRENT_LOG_H_EXPONENT: 1
CURRENT_GENERIC_BEZOUT_EXPONENT: 11/5
CURRENT_GENERIC_BEZOUT_SUBCRITICAL: FALSE
A_LOG_H_LOWER_BOUND_WITH_m_GE_3: PROVED
MONIC_OUTPUT_REMOVES_A_FACTOR: FALSE
UNIT_RESULTANT_PAIR_REMOVES_A_FACTOR: FALSE
MORE_OUTPUTS_ALONE_REMOVE_A_FACTOR: FALSE
BALANCED_RESULTANT_TREE_GENERIC_SAVING: FALSE
POST_SIEVE_CONSTANT_CERTIFICATE_EXTRACTION: OPEN
GATE_I / SCHANUEL: OPEN
```

## 2. Explicit universal construction

Put `h=log H`.  If all `q_i` are constant, ordinary integer Bezout already
solves the problem.  Otherwise relabel so that `f=q_1` is nonconstant, with
degree `a<=A`.  Since the tuple has rational gcd one, for every distinct root
`alpha` of `f`, at least one of `q_2(alpha),...,q_m(alpha)` is nonzero.

There are at most `a` forbidden rational hyperplanes in the coefficient
space of linear combinations of `q_2,...,q_m`.  The grid
`{0,...,a}^{m-1}` is not covered by those hyperplanes: a proper hyperplane
contains at most `(a+1)^(m-2)` grid points.  Hence there are integers

```text
0<=lambda_i<=a
```

such that

```text
g=sum_(i=2)^m lambda_i q_i,       gcd_Q[V](f,g)=1.       (2.1)
```

Set

```text
K=max(2,(m-1) A H),       n=deg f+deg g<=2A.            (2.2)
```

The Sylvester adjugate gives

```text
u f+v g=R=Res(f,g) !=0.                                  (2.3)
```

Hadamard's inequality, applied directly to the Sylvester matrix and its
cofactors, gives the safe explicit bounds

```text
|R| <= (sqrt(n) K)^n,                                   (2.4)
||u||_1+||v||_1 <= n (sqrt(n) K)^(n-1).                 (2.5)
```

After expanding `g`, (2.3) is

```text
sum_i w_i q_i=R,
W:=sum_i ||w_i||_1
 <= (1+(m-1)A)n(sqrt(n)K)^(n-1).                        (2.6)
```

The remaining step uses the *integral* unit-ideal hypothesis.  Factor
`|R|=product_p p^(e_p)`.  Modulo each `p`, sequential Euclidean gcd gives

```text
sum_i a_(p,i)q_i=1 mod p,
max_i deg a_(p,i) <= (m-1)A.                            (2.7)
```

Lift the coefficients to `Z/p^(e_p)Z` and write the left side as `1+pE`.
Multiplication by

```text
1-pE+(pE)^2-...+(-pE)^(e_p-1)                           (2.8)
```

gives an identity modulo `p^(e_p)`.  It has multiplier degree at most
`e_p mA`.  Chinese remaindering the coefficients over all `p|R` produces

```text
sum_i c_iq_i=1 mod R,
D:=max_i deg c_i <= mA floor(log_2|R|),
sum_i ||c_i||_1 <= m(D+1)|R|/2.                         (2.9)
```

Define

```text
T=(sum_i c_iq_i-1)/R in Z[V].                           (2.10)
```

Then

```text
||T||_1 <= m(D+1)(A+1)H/2+1.                           (2.11)
```

Combining (2.6) and (2.10),

```text
b_i=c_i-Tw_i,
sum_i b_iq_i=1,                                         (2.12)
```

and the fully explicit bound is

```text
sum_i ||b_i||_1
 <= m(D+1)|R|/2
    +(m(D+1)(A+1)H/2+1)
      (1+(m-1)A)n(sqrt(n)K)^(n-1).                     (2.13)
```

Equations (2.2), (2.4), and (2.13) imply (1.2).  This proof uses only
Sylvester cofactors, Euclidean subresultants over residue fields, geometric
lifting through prime powers, CRT, and the same integral generators.  It
does not invoke a nonconstructive change of certificate owner.

The arithmetic Nullstellensatz of
[Krick--Pardo--Sombra](https://arxiv.org/abs/math/9911094) has the same
leading `A log H` scale in one variable for a nonzero integer certificate.
The argument above additionally explains how the stronger assumption
`(q_i)=Z[V]` converts that integer to `1`, and records the price of doing so.

## 3. Sharp lower bound

For (1.5), write a general identity as

```text
b_1 V^A+c(HV-1)=1,       c=b_2+...+b_m.                 (3.1)
```

Reduction modulo `V^A` uniquely fixes the first `A` coefficients of `c`:

```text
c =-(1+HV+...+H^(A-1)V^(A-1)) mod V^A.                 (3.2)
```

Therefore

```text
sum_i ||b_i||_1 >= ||c||_1
                    >=sum_(k=0)^(A-1)H^k.              (3.3)
```

Conversely,

```text
H^A V^A
 -(1+HV+...+H^(A-1)V^(A-1))(HV-1)=1,                  (3.4)
```

so the lower scale is attained.  This example already has:

```text
m>=3;
q_1=V^A monic;
Res(V^A,HV-1)=(-1)^A;
coefficient height H.
```

It follows that every theorem whose hypotheses are only degree, coefficient
height, generator count, monicity, and unit-ideal/resultant status must pay
`Omega(A log H)` in the worst case.  Duplicating `HV-1` also proves that a
balanced tree over more outputs cannot improve the generic lower bound.

This is a coefficient-height obstruction, not merely the previously known
degree-cutoff obstruction.  The family `(1+pV^A,p^e)` shows the complementary
phenomenon: multiplier degree can be `Theta(eA)` while logarithmic coefficient
height is only `Theta(e log p)`.  Hence degree and coefficient height must be
audited separately.

## 4. Exponent audit

Write

```text
log H_N=N^(eta+o(1)),       log m=O(log N).              (4.1)
```

Then (1.2) has power exponent

```text
t_Bezout=6/5+eta.                                       (4.2)
```

The exact margins are

```text
u-6/5=27/20-24/20=3/20;
11/5-u=44/20-27/20=17/20.                               (4.3)
```

Thus:

| Available coefficient-height information | Consequence |
|---|---|
| only `log H_N=o(N^(27/20))` | no conclusion; multiplication by `A=N^(6/5)` can be supercritical |
| `log H_N=N^(eta+o(1))`, `eta<3/20` | generic Bezout height is subcritical |
| `log H_N=N^(3/20)/omega(N)` | still not enough in general: multiplying by `A` gives `N^u/omega(N)`, which is subcritical only because the explicit `omega(N)->infinity` is retained |
| current `log H_out=N^(1+o(1))` | cost `N^(11/5+o(1))`, supercritical by exponent `17/20` |

The statement `log H=o(N^u)` cannot be substituted into
`A log H=o(N^u)`; it only gives `A log H=o(N^(u+6/5))`.

## 5. What additional structure would suffice

The following conditions genuinely bypass the generic lower bound; none
follows from the sieve's unit-ideal conclusion.

1. **Direct short unimodular row.**  The sieve or selection theorem emits
   `b_i` together with `q_i`, with `log sum||b_i||_1=o(N^u)`.
2. **Short triangular pivot.**  Some low-height combinations satisfy
   `g-rf=+/-1` directly.  A monic `f` or `Res(f,g)=+/-1` alone is not enough;
   the quotient/remainder coefficients must themselves be short.
3. **Short Smith right inverse.**  A degree-truncated Macaulay map is
   integrally surjective and has a right inverse whose relevant row has
   subcritical `l1` norm.  Primitivity of its maximal minors alone gives no
   such norm bound.
4. **Structured resultant tree.**  A tree can help only if it proves an
   actual path bound

   ```text
   sum_nodes degree(node)*incremental_height(node)=o(N^u),
   ```

   for the selected Roy outputs.  Balancing the tree without this estimate
   changes only combinatorics and is defeated by (1.5).
5. **Adelic cancellation on the same quotient.**  Finite Smith growth and
   archimedean cofactor growth may cancel in a metrized determinant line, but
   then the output must be a bound for the actual `CommonRoyCertificate`, not
   a separately chosen polynomial Bezout row.

The sharp post-sieve interface is therefore:

```text
RoySmallUnitIdealWithShortCompletion(N):
  all fields of RoySmallEkedahlEquidistribution;
  an actual selected unit-ideal tuple q_N;
  an explicit based Bezout row b_N on the same moving flag;
  prefix/adjacent-window compatibility;
  log(1+sum_i||b_(N,i)||_1)=o(N^(27/20));
  multiplier-degree support inside the actual returned endpoint;
  identification of 1 with the fixed CommonRoy constant class.
```

The current sieve target supplies only the second line conditionally.  The
remaining five fields are open.

## 6. Reproduction

Run:

```powershell
python computations/check_t4_post_sieve_bezout_height.py
```

The checker verifies the sharp family (1.5)--(3.4), the explicit bound's
elementary inequalities on sample parameters, and all exponent comparisons.
