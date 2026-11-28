# Endpoint-one affine-coset height barrier audit

Date: 2026-11-28

## 0. Verdict

The true minimum height at half-quadratic order is not determined, but the
gap is now rigorous.  Let

```text
N=floor(s^2/2)
```

and let `H_min(s)` be the least infinity norm of an integer ordinary-jet
vector `c` satisfying

```text
e^(sz)+sum_(0<=j,r<s)c_(j,r) z^r e^(jz)=O(z^N).     (0.1)
```

Then

```text
log H_min(s) >=(1-o(1))s^(3/2),                    (0.2)
log H_min(s) <=O(s^2).                              (0.3)
```

The lower bound applies to every real, hence every integer, endpoint-one
certificate in the affine coset.  The upper bound is the explicit global
CRT/Bezout construction from the companion audit.

Thus a very low-height certificate is impossible, but an `o(s^2)` height
remains possible.  No `Omega(s^2)` lower bound has been proved.  In fact
the exact small cases `s=2,3` have `H_min=1`, showing that the critical
height of the CRT construction is not automatically the true affine-coset
minimum.

```text
EXACT_H_MIN_S2_EQUALS_ONE:                          PROVED
EXACT_H_MIN_S3_EQUALS_ONE:                          PROVED
ALL_CERTIFICATES_CHEBYSHEV_LOG_HEIGHT_OMEGA_S3_2:   PROVED
EXPLICIT_GLOBAL_LOG_HEIGHT_O_S2:                   PROVED
CRT_CONSTRUCTION_HEIGHT_IS_TRUE_MINIMUM:            UNKNOWN
ALL_CERTIFICATES_LOG_HEIGHT_OMEGA_S2:               OPEN
ALL_CERTIFICATES_LOG_HEIGHT_LITTLE_O_S2:            OPEN
SCHANUEL_PROVED:                                     FALSE
```

## 1. The affine-coset formulation

After multiplying the coefficient of `z^h` by `h!`, (0.1) is equivalent
to

```text
s^h+sum_(j,r)c_(j,r)(h)_r j^(h-r)=0, 0<=h<N.       (1.1)
```

By linearity, every polynomial `f` of degree below `N` therefore satisfies

```text
f(s)+sum_(j,r)c_(j,r)f^(r)(j)=0.                   (1.2)
```

This dual identity is valid over the reals.  It is the correct object for
a height lower bound: a polynomial with a large value at `s` and controlled
old-node jets forces some coefficient of every certificate to be large.

## 2. Chebyshev test polynomial

Assume `s>=3`, put `n=N-1`, and define

```text
f_s(x)=T_n((2x-(s-1))/(s-1)),                       (2.1)
```

where `T_n` is the Chebyshev polynomial.  On the whole interval
`[0,s-1]`, `|f_s(x)|<=1`.  The Markov brothers inequality, in its sharp
higher-derivative form, gives

```text
max_(0<=x<=s-1)|f_s^(r)(x)|
 <=(2/(s-1))^r T_n^(r)(1)
 <=(2n^2/(s-1))^r.                                  (2.2)
```

Here

```text
T_n^(r)(1)
 =n^2(n^2-1^2)...(n^2-(r-1)^2)/(1*3*...*(2r-1)),   (2.3)
```

so the last inequality is immediate.  Since `0<=r<s`, all old-node jets
in (1.2) are bounded by

```text
M_s=(2n^2/(s-1))^(s-1).                             (2.4)
```

At the endpoint,

```text
f_s(s)=T_n(1+2/(s-1))
      =cosh(n arcosh(1+2/(s-1)))
      >=exp(n arcosh(1+2/(s-1)))/2.                 (2.5)
```

There are `s^2` old jets.  Applying (1.2) and writing
`H=max|c_(j,r)|` yields the explicit bound

```text
log H >= n arcosh(1+2/(s-1))
         -log(2s^2)
         -(s-1)log(2n^2/(s-1)).                    (2.6)
```

Now

```text
arcosh(1+2/(s-1))=(2+o(1))/sqrt(s),
n=(1/2+o(1))s^2.                                   (2.7)
```

The first term in (2.6) is `(1+o(1))s^(3/2)`, while the derivative loss is
only `O(s log s)`.  This proves (0.2).  The explicit right side becomes
positive at `s=252`; asymptotic positivity, not that numerical threshold,
is the theorem.

## 3. Exact small minima

At `s=2`, `N=2`, the coefficient rows indexed by node and derivative are

```text
[[0,0],[-1,-1]].                                    (3.1)
```

This is the identity

```text
e^(2z)-e^z-z e^z=O(z^2).                            (3.2)
```

At `s=3`, `N=4`, one certificate is

```text
[[ 1, 1, 1],
 [-1, 0,-1],
 [-1,-1, 0]].                                       (3.3)
```

Direct differentiation verifies (0.1).  Both certificates have height
one.  Height zero is impossible because the constant equation in (1.1)
would read `1=0`.  Hence `H_min(2)=H_min(3)=1` exactly.

These two cases do not disprove an asymptotic quadratic lower bound, but
they do disprove the inference that the `O(s^2)` CRT estimate is already
an intrinsic lower bound.

## 4. Why the two alternatives remain separated

The CRT construction has critical height because it first builds different
prime-adapted residue vectors, clears their denominators, and then takes a
Bezout combination.  The estimate `O(s^2)` controls that particular
construction.  It supplies no lower bound for a vector found directly in
the affine coset.

Conversely, the Chebyshev argument treats every vector in the coset and is
therefore a genuine universal lower bound, but the endpoint lies only one
unit outside an interval of length `s`.  Polynomial extrapolation across
that geometry naturally supplies the scale `N/sqrt(s)=Theta(s^(3/2))`,
not `s^2`.

A simultaneous-prime Newton basis would have to construct a vector in the
remaining window

```text
exp(Omega(s^(3/2))) <=H_min(s)<=exp(O(s^2)).         (4.1)
```

Prime-by-prime `p`-orderings do not yet give such a basis: their transition
matrices are different at different primes, and clearing the transitions
recreates the critical denominator cost.  Bombieri--Vaaler or Bost slope
bounds applied only to the ambient homogeneous kernel likewise do not
control the required last coordinate `1` in this affine coset.

Therefore neither requested conclusion is justified at present:

- there is no construction proving `log H=o(s^2)`;
- there is no universal `Omega(s^2)` obstruction.

The rigorous advance is the universal `Omega(s^(3/2))` barrier and the
clear separation between the CRT height and the true minimum.

## 5. Reproduction

Run

```powershell
python computations/check_t4_h3_endpoint_height_barrier.py
```

The checker verifies the two literal optimal certificates, the exact
Chebyshev derivative formula in fixed small cases, and the explicit lower
bound (2.6) on a scalar range.  It performs no HNF, Smith, MILP, or lattice
enumeration.
