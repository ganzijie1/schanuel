# Finite-height CRT companion for the half-quadratic endpoint theorem

Date: 2026-11-28

## 0. Verdict

The local nonuniform-residue certificates can be combined explicitly into
one global integer ordinary-jet certificate at

```text
N_0=floor(s^2/2),                                   (0.1)
```

with endpoint multiplier exactly one.  If `H_s` is the maximum absolute
value of its old-jet coefficients, the construction proves

```text
log H_s=O(s^2).                                     (0.2)
```

This significantly improves the generic HNF estimate
`O(s^4 log s)`.  It does not prove `log H_s=o(s^2)`; a subquadratic
compression of the explicit certificate remains open.

```text
LOCAL_RESIDUE_COMMON_DENOMINATOR_DIVIDES_LCM_POWER: PROVED
INTERVAL_LEVEL_DENOMINATOR_LOG_O_S2:                PROVED
LOCAL_CLEARED_ENDPOINT_MULTIPLIER_D_P:              PROVED
GCD_OF_LOCAL_ENDPOINT_MULTIPLIERS_IS_ONE:           PROVED
BOUNDED_BEZOUT_GLOBAL_ENDPOINT_MULTIPLIER_ONE:       PROVED
EXPLICIT_GLOBAL_INTEGER_ORDINARY_JET_CERTIFICATE:   PROVED
GLOBAL_CERTIFICATE_LOG_HEIGHT_O_S2:                 PROVED
GLOBAL_CERTIFICATE_LOG_HEIGHT_O_S4_LOG_S:           SUPERSEDED
GLOBAL_CERTIFICATE_LOG_HEIGHT_LITTLE_O_S2:          OPEN
SCHANUEL_PROVED:                                      FALSE
```

## 1. Local relations recalled

For each prime `p<s`, put

```text
q=p^floor(log_p s), r=s mod q,
n_(p,j)=1 if j<r, and n_(p,j)=s if j>=r.             (1.1)
```

The nonuniform residue construction gives

```text
e^(sz)+sum_(j<s) A_(p,j)(z)e^(jz)=O(z^(N_p)),
N_p=sum_j n_(p,j)>s^2/2,                            (1.2)
```

where `deg A_(p,j)<n_(p,j)<=s`, the endpoint coefficient is exactly one,
and every coefficient of every `A_(p,j)` belongs to `Z_(p)`.  Truncate
(1.2) to the common order `N_0` in (0.1).

## 2. One common denominator per prime

Let

```text
L_s=lcm(1,2,...,s).                                 (2.1)
```

The coefficient at node `k` and degree `m<n_(p,k)` is

```text
A_(p,k,m)=C_p/m! [y^ell]
  1/((y+k-s) product_(j!=k)(y+k-j)^n_(p,j)),
ell=n_(p,k)-1-m,                                    (2.2)
```

with integral `C_p=product_j(s-j)^n_(p,j)`.

Expand every inverse factor binomially.  In a term of total degree `ell`,
the sum of all distance exponents in the denominator is

```text
1+sum_(j!=k)n_(p,j)+ell=N_p-m.                      (2.3)
```

Also `m!` divides `L_s^m`, while every nonzero distance in (2.2) divides
`L_s`.  Thus every coefficient denominator divides `L_s^N_p`.  If `D_p`
is the least common denominator of the coefficients in the truncated
relation, then

```text
D_p | L_s^N_p.                                      (2.4)
```

The local valuation theorem gives `p`-integrality, so

```text
p does not divide D_p.                              (2.5)
```

All prime factors of `D_p` are strictly below `s` by (2.4).

## 3. Cleared local certificates and their gcd

Multiply the old coefficients in (1.2) by `D_p`.  In ordinary-jet matrix
notation this gives an integer vector `u_p` satisfying

```text
J_s(N_0)u_p=-D_p e_s.                               (3.1)
```

For every prime `ell<s`, choose the local certificate indexed by
`p=ell`.  Equation (2.5) says `ell` does not divide `D_ell`.  No prime
`ell>=s` divides any `D_p` by (2.4).  Consequently

```text
gcd_(p<s) D_p=1.                                    (3.2)
```

For `s=2`, the order-two identity
`e^(2z)-e^z-ze^z=O(z^2)` supplies the certificate directly.

## 4. Bounded Bezout combination

Let `t=pi(s-1)` and `D=max_p D_p`.  There are integers `a_p` such that

```text
sum_(p<s) a_p D_p=1,
max_p |a_p|<=tD.                                    (4.1)
```

For completeness, start from any Bezout representation.  Fix one index
`p_0` and reduce every other coefficient modulo `D_(p_0)` into
`[0,D_(p_0)-1]`; then define `a_(p_0)` from the exact equality.  The
congruence is unchanged, and the triangle inequality gives (4.1).  If
`D_(p_0)=1`, take its coefficient to be one and all others zero.

Now set

```text
u=sum_(p<s) a_p u_p.                                (4.2)
```

Equations (3.1) and (4.1) give

```text
J_s(N_0)u=-e_s.                                     (4.3)
```

Therefore `e^(sz)+sum u_(j,m)z^m e^(jz)` vanishes through order `N_0`.
This is one global integer certificate in the original ordinary-derivative
lattice, and its endpoint multiplier is exactly one, not a cleared
multiple.

## 5. Denominator height

The divisibility (2.4) is convenient but too crude for height.  Fix any
prime `ell<s`, put `d=ell^h`, and split the node interval into the light
interval `[0,r)` and heavy interval `[r,s)`.  In either interval, the
numbers of elements in two residue classes modulo `d` differ by at most
one.  At level `d`, the valuation of the constant scalar in (2.2) is

```text
(light endpoint count-light k count)
 +s(heavy endpoint count-heavy k count)
 +n_(p,k)-1_(d|s-k),                                (5.1)
```

and is therefore at least `-(s+1)`.  If
`b_ell=floor(log_ell s)`, the normalized degree-`ell` series costs at most
`b_ell(n_(p,k)-1-m)<=b_ell s`, and division by `m!` costs at most
`v_ell((s-1)!)`.  Hence the exponent of `ell` in `D_p` is bounded by

```text
(2s+1)b_ell+v_ell((s-1)!).                          (5.2)
```

Summing over primes gives

```text
log D_p
 <=(2s+1) psi(s)+log((s-1)!)
 =O(s^2).                                           (5.3)
```

This uses only the elementary Chebyshev estimate `psi(s)=O(s)`.

## 6. Coefficient height

First consider an uncleared local coefficient.  The scale in (2.2) is at
first divided by all constant distance factors.  Write `L=s-r`.

For a heavy node `k=r+u`, the absolute constant ratio is

```text
 s!u!/(L!(r+u)!)
 * (L!/(u!(L-1-u)!))^s/(L-u),                      (6.1)
```

which is at most `2^s(s2^s)^s=exp(O(s^2))`.  For a light node, put
`a=r-1-k`; the ratio is

```text
s!/(L!(L+a+1)k!a!) * (L!a!/(L+a)!)^s,              (6.2)
```

and is at most `s!=exp(O(s log s))`.  After constants are extracted, the
absolute degree-`ell` coefficient is bounded by that of `(1-y)^(-N_p)`,
hence by `2^(N_p+ell)=exp(O(s^2))`.  Therefore

```text
log max |A_(p,k,m)|=O(s^2).                         (6.3)
```

Combining (5.3) and (6.3), clearing a local relation gives
`log ||u_p||_infinity=O(s^2)`.  Finally (4.1)--(4.2), with `t<=s`, adds
only `O(log t+log D)=O(s^2)`.  This proves (0.2).

The construction is effective: compute each finite residue coefficient,
take its exact denominator lcm, use extended gcd followed by the bounded
coefficient reduction in Section 4, and form (4.2).

The bound is critical rather than subcritical relative to `N_0`.  A proof
of `o(s^2)` would require a new global compression mechanism, such as
simultaneous prime-adapted Newton bases whose common denominators and
constant ratios both have logarithm `o(s^2)`.  Neither
Bombieri--Vaaler alone nor the generic Bost slope bound removes the
critical-size terms (5.3) and (6.1) for this affine endpoint-one coset.

## 7. Reproduction

Run

```powershell
python computations/check_t4_h3_finite_height_crt_companion.py
```

The checker constructs the local rational residue relations, their exact
`D_p`, a bounded Bezout combination, and the resulting global integer
ordinary-jet certificate for fixed small widths.  It verifies (4.3)
coefficient by coefficient and checks the denominator divisibility in
(2.4).  No Smith matrix is constructed.
