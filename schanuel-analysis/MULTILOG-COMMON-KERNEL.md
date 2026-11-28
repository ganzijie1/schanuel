# A common-kernel construction for many logarithms

## 1. A triangular endpoint basis

Let

```text
p_1=2,p_2=3,p_3=5,...
```

be distinct primes.  Choose rational endpoints

```text
q_1=1/2,
q_j=1-p_(j-1)/p_j  for j>=2.
```

Then

```text
log(1-q_1)=-log(p_1),
log(1-q_j)=log(p_(j-1))-log(p_j).
```

The resulting connection constants form a triangular integral basis for
`log(p_1),...,log(p_m)`.  This is better analytically than using the direct
endpoints `1-1/p_j`: every chain endpoint stays at most `1/2`, while the
direct endpoints converge to one.

Put

```text
r=m+1,
phi(t)=t product_(j=1)^m (t-q_j).
```

After a rational exponential scaling `C^n`, consider the common kernel

```text
K_n(t)=C^n phi(t)^(2n)/(t-1)^(rn).
```

Every integral

```text
E_j,n=integral_0^(q_j) K_n(t) dt
```

has the same logarithmic coefficient, namely the residue `a_n` of `K_n` at
`t=1`.  Thus

```text
E_j,n=a_n log(1-q_j)-b_j,n
```

with rational `a_n,b_j,n`.  Applying the triangular inverse produces
companions `h_i,n` satisfying

```text
h_i,n/a_n -> log(p_i)
```

with one common main sequence.

## 2. Turning any polynomial relation into overconvergence

Suppose a nonzero polynomial relation

```text
P(log(p_1),...,log(p_m))=0
```

has total degree `d`.  Homogenize `P` to `P^h(X_0,...,X_m)` and replace
ordinary multiplication by coefficientwise Hadamard multiplication.  Define

```text
G_P(z)=P^h_star(A,H_1,...,H_m),
```

where `A=sum a_n z^n` and `H_i=sum h_i,n z^n`.

The coefficient of the dominant mode is

```text
a_n^d P^h(1,log(p_1),...,log(p_m))=0.
```

Every surviving term contains at least one remainder `E_j,n`; hence its
growth is at most `lambda_A^(d-1) lambda_E`.  If the coefficients of `P` are
rational, `G_P` has rational coefficients.  Perez--Marco's local Hadamard
monodromy formula interprets this coefficient cancellation as cancellation of
the diagonal local monodromy convolution.

This gives a uniform mechanism for converting any hypothetical algebraic
relation among prime logarithms into a rational overconvergent G-function.
It generalizes the two-log construction in
`SIMULTANEOUS-LOG-PADE-HADAMARD.md`.

## 3. Analytic gap

The exponential rates are the critical values of

```text
Phi(t)=phi(t)^2/(t-1)^r.
```

The positive critical point beyond one supplies `lambda_A`; the largest
absolute critical value on the endpoint interval supplies `lambda_E`.
Rational rescaling of the kernel changes both by the same factor and does not
change their ratio.

For the first prime chain, exact endpoint data and numerical critical roots
give

```text
m   r=m+1   log(lambda_A/lambda_E)   gap/r
1      2            7.05099          3.52549
2      3           11.91965          3.97322
3      4           15.29930          3.82483
4      5           19.60369          3.92074
5      6           22.96085          3.82681
6      7           28.79992          4.11427
7      8           33.17286          4.14661
8      9           36.51590          4.05732
9     10           39.41348          3.94135
```

Thus the analytic gap remains approximately linear in the number of
logarithms.  The deterioration seen with the direct endpoints is avoided.

## 4. Arithmetic work still required

For fixed rational endpoints, expansion around `t=1` gives a Laurent
polynomial with rational coefficients.  Let `L` clear the coefficients of
`phi`, and use the integral Laurent kernel

```text
L^(r-2) (L phi(1+u))^2/u^r.
```

Termwise integration shows that the moving denominator comes from exponents
between `-rn+1` and `rn+1`.  Exact arithmetic through `n=60` gives

```text
m   L       types of the recovered log companions
1     2     1.9733
2     6     3.0226, 3.1141
3    30     3.9043, 3.9959, 4.1032
4   210     4.7619, 4.8717, 4.9790, 5.0763
5  2310     5.6754, 5.7669, 5.8742, 6.0040, 6.1238
```

The apparent types converge to `r=m+1`.  More strongly, after division by
`lcm(1,...,rn+1)`, the remaining denominator factors observed through
`n=80` are bounded constants:

```text
m=2: 2,6
m=3: 1,3,15
m=4: 2,6,30,210
m=5: 1,3,15,105,1155.
```

This pattern has an all-`m,n` proof.  Write `p_0=1` and

```text
L=product_(j=1)^m p_j.
```

Then the scaled endpoint polynomial factors exactly as

```text
P(u)=L phi(1+u)=(1+u) product_(j=1)^m (p_j u+p_(j-1)).
```

Let

```text
F(u)=L^(r-2)P(u)^2/u^r.
```

Fix the endpoint `u=-a/b=-p_(j-1)/p_j`.  For a positive Laurent exponent
`k`, the coefficient `[u^k]F` is divisible by `b^k`.  Indeed this is automatic
from the factor `L^(r-2)` for `k<=r-2`; for `k=r-1,r`, the top two
coefficients of `P^2` contribute respectively one and two additional factors
of `b`.  Symmetrically, for negative `k`, `[u^k]F` is divisible by `a^(-k)`:
the only extra cases use the bottom two coefficients of `P^2`, and

```text
P(0)=product_(j=1)^m p_(j-1)=L/p_m
```

contains every possible numerator prime `a`.

The divisibility persists in `F(u)^n`: in a product contributing net exponent
`k`, the sum of positive exponents is at least `k`, and similarly on the
negative side.  In the termwise antiderivative, evaluation at `-a/b` therefore
leaves at most one factor `b`; the integration exponent divides
`lcm(1,...,rn+1)`.  Hence

```text
den(b_j,n) | p_j lcm(1,...,rn+1),
den(h_i,n) | L   lcm(1,...,rn+1).
```

The prime number theorem now proves denominator type at most `r=m+1` for
every recovered logarithm companion.  There is no exponential fixed-prime
cost.  The script asserts this exact divisibility on every generated term.

## 5. The algebraic-degree barrier

The construction scales well with the number `m` of logarithms but not with
the degree `d` of a hypothetical relation:

- the one-remainder analytic gain is `log(lambda_A/lambda_E)`, independent
  of `d`;
- the naive denominator type of the degree-`d` Hadamard polynomial grows
  like `d*r`.

Numerically the available gap is only about `4r`.  Therefore a single-layer
common-kernel construction cannot treat relations of unbounded degree by a
holonomy condition whose arithmetic threshold is linear in denominator type.
Algebraic independence requires excluding every `d`, so this is a structural
barrier, not just an optimization problem for `log(2)log(3)`.

Taking powers of the hypothetical relation does not repair the budget.  If
`Q=P^k`, then `Q` has degree `kd` and vanishes to order at least `k` at the
logarithm vector.  Writing the simultaneous approximants as

```text
h_n=a_n ell+e_n,
```

gives

```text
Q^h(a_n,h_n)=O(a_n^(kd-k) ||e_n||^k).
```

Thus the analytic log-gap is multiplied by `k`, but the naive Hadamard
denominator type is also multiplied from `dr` to `kdr`.  Their ratio remains

```text
log(lambda_A/lambda_E)/(d r).
```

This power-amplification neutrality rules out obtaining an all-degree result
merely by increasing the multiplicity of the same relation.  A useful higher
filtration must supply independent cancellations or charge the symmetric
tensor arithmetic more economically.

For the two-log kernel, the possibility of an accidental cancellation of the
one-remainder term is also excluded.  The two endpoint errors have leading
ratio one, so the recovered `(log(2),log(3))` error direction is `(1,2)`.
Tangency of an irreducible relation to that direction would force it to depend
only on `2X-Y`, making `log(4/3)` algebraic, contrary to
Hermite--Lindemann.  The full argument and the more general symbolic-power
barrier are in `SYMBOLIC-POWER-MULTIPLICITY-BARRIER.md`.

To reach the logarithmic special case of Schanuel one needs at least one of:

1. a hierarchy in which a degree-`d` relation cancels `d` successive modes,
   making the analytic gain grow with `d`;
2. a shared-denominator construction whose degree-`d` Hadamard tensor has
   sublinear arithmetic type;
3. a high-dimensional holonomy filtration that uses the full symmetric
   tensor module and charges much less than its worst coefficient type.

The companion script `computations/multi_log_common_kernel.py` reproduces the
endpoint and critical-value table.
