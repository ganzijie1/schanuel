# The general endpoint symbol has a canonical Laurent rank

Status: an all-page function-field rank theorem for the actual shallow
endpoint families, and intrinsic `Q[[t]]` Smith certificates for pages
`s=1,2,3`.  This note does **not** prove the boundary jump for `s>=2`.

## 1. All actual shallow families

On page

```text
q=2L+1+s
```

the positive depths are `2,...,2s+1`.  Put `a=L-e`.  Exactly the triples

```text
(a,r,v),   0<=r<=a,   a+r+2v<=2s+1                 (1.1)
```

can meet this band.  Their normalized generators from Note 1050 are

```text
g_(a,r,v)=t^r w^(a+r)(2+tw)^r(1+tw)^(-a)
           (exp(tw^2)-1)^v.                       (1.2)
```

These are actual source families, before any unconstrained
Hermite--Pade enlargement.  Elementary summation gives

```text
N_s=#{(a,r,v) in (1.1)}=2 binom(s+3,3).            (1.3)
```

Thus `N_1,N_2,N_3=8,20,40`.

## 2. Canonical Laurent span over the function field

Set `z=tw`, `p=1+z`, and `E=exp(tw^2)-1`.  Apart from the scalar `t^(-a)`,
the factor at fixed `v` is

```text
f_(a,r)(p)=p^(-a)(p-1)^(a+r)(p+1)^r.              (2.1)
```

Write `n=2(s-v)+1`.  The conditions are `0<=r<=a` and `a+r<=n`.
After triangular expansion at `p=0` and `p=infinity`, these functions span
exactly

```text
span_Q(t){p^j : -n<=j<=n-1},                      (2.2)
```

which has dimension `2n`.  One way to see both triangular ends is to order
first by pole order `a`, then by the top degree `2r`; the extreme
coefficients are `1`, and successive differences remove the already
created extremes.  This proves spanning and independence without selecting
a numerical minor.

The powers `E^v`, `0<=v<=s`, are independent over `Q(t,p)`: after writing
`E=X-1`, they have distinct degree in the transcendental `X=exp(tw^2)`.
Therefore the full function-field rank is

```text
R_s=sum_(v=0)^s 2(2(s-v)+1)=2(s+1)^2.             (2.3)
```

The compatibility-relation dimension is consequently

```text
N_s-R_s=2 binom(s+3,3)-2(s+1)^2,                  (2.4)
```

equal to `0,2,8` for `s=1,2,3`.  These relations are precisely why an
unconstrained logarithmic Hermite--Pade table is too large.

## 3. The intrinsic local lattice is rectangular

Equation (2.2) is a statement over `Q(t)`, not over `Q[[t]]`.  The factors
`t^(-a)` show that a Laurent change of basis need not be unimodular at
`t=0`.  Hence it cannot be used to read off the endpoint Smith exponents.

The intrinsic construction retains all `N_s` actual families and maps them
to the first `R_s` `w`-jets.  If `G_k` is its coefficient of `t^k`, truncate
the convolution map as

```text
Toeplitz_B(G): (Q[t]/t^B)^(N_s) ->
               (Q[t]/t^B)^(R_s).                 (3.1)
```

For Smith valuations `sigma_i`, its cokernel dimension is

```text
c_B=sum_i min(B,sigma_i),                          (3.2)
```

and `c_B-c_(B-1)=#{i:sigma_i>=B}`.  Thus exact rational ranks of (3.1)
recover the intrinsic rectangular Smith profile without choosing a chart.

The results are

```text
s=1: 0^4, 2^2, 3, 5                              sum=12,  max=5
s=2: 0^6, 2^2, 3, 4, 5^2, 6, 7^2, 9^2, 11       sum=70,  max=11
s=3: 0^8, 2^2, 3, 4, 5^2, 6, 7^2, 8, 9^2,
     10^2, 11, 12^2, 13, 14, 15^2, 17^2, 19      sum=232, max=19. (3.3)
```

In particular the finite-state depth grows rapidly but remains finite on
each page.  The maxima `5,11,19` suggest

```text
max sigma_i = s^2+3s+1,                           (3.4)
```

but (3.4) is only a conjecture at present.

## 4. Why an arbitrary square chart is unsafe

Selecting `R_s` columns which are independent over `Q(t)` does not
necessarily select a saturated `Q[[t]]` sublattice.  For one natural
row-reduced selection the totals/maxima are

```text
s=2: 74/12 instead of 70/11,
s=3: 248/21 instead of 232/19.                    (4.1)
```

Thus a nonzero square minor can insert artificial powers of `t`.  Any
general boundary proof must either use the full rectangular symbol or
exhibit a genuinely unimodular Pluecker chart.  This is the integral form
of the compatibility projection missing in Note 1051.

## 5. What remains

For `s=1`, Note 1050 computes the boundary map on the resulting five-jet
state and proves the jump.  For general `s`, (2.3) and (3.1) reduce the
problem to a finite state of conjectural depth `s^2+3s+1`, but one must
still impose every old boundary coefficient from the preceding pages and
prove that the current `2s` positive endpoint rows have rank `2s` on the
resulting state, and then couple the reflected endpoint.  The number of old
boundary equations is not `2s`: it depends on the truncated Smith state and
contains equations from several preceding degrees.  The Smith profile alone
does not prove this boundary rank.

## 6. Verification

Run

```text
python tools/check-general-endpoint-symbol.py
```

The checker enumerates all actual families, reconstructs (1.2)
coefficient-by-coefficient, forms the full rectangular Toeplitz maps, and
recovers (3.3) by exact rational rank.  No independent-column chart is used.
