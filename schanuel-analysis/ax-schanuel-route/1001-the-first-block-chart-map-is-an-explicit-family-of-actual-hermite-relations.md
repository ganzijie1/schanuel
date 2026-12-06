# The first-block chart map is an explicit family of actual Hermite relations

## 1. The row-label conversion

Let

```text
B=2L+1,
P_(B,a)(X)=product_(v=0)^(B-1)(X-av)=sum_(m=0)^B d_m(a)X^m.
```

Write `ell_(r,n)` for the actual centered Hermite row extracting the
coefficient of `w^r s^n`.  The lower blow-up is

```text
H_-(s,z)=s^L F(sz,s)=sum_(h>=0) s^h H_h(z).
```

Since

```text
H_-=sum_r s^(L+r) f_r(s)z^r,
```

there is an exact, and previously implicit, conversion

```text
H_h[z^r] = ell_(r,h-L-r).                              (1.1)
```

This formula places the abstract chart recurrences of Note 56 inside the
actual Stirling--Hermite row lattice.

## 2. Every shifted first-block fibre

For `q>=0`, put

```text
w_(q,m)=d_m(a)(q+m)!/q!,       r=q+m.
```

The two lower-chart relation vectors are

```text
kappa_(-,0,q)
 =sum_(m=0)^B w_(q,m) ell_(r,-L-r),                    (2.1)

kappa_(-,1,q)
 =sum_(m=0)^B w_(q,m)
    {ell_(r,1-L-r)-L ell_(r-1,1-L-r)}.                 (2.2)
```

The second summand in (2.2) is read as zero for `r=0`.  In fact `d_0=0`,
so it never occurs.  Formula (2.2) is important: the conormal generator is
not supported in one radial order.  Its `-LzH_0` correction lies in radial
order `r-1` with the same angular exponent.

### Theorem 2.1

Every vector in (2.1)--(2.2) annihilates every centered source column.

### Proof

By (1.1), (2.1) is coefficient `z^q` of `P_(B,a)(partial_z)H_0`.
Similarly, (2.2) is coefficient `z^q` of

```text
P_(B,a)(partial_z)(H_1-LzH_0).
```

Both functions inside the operator belong to the frequency space `E_B`,
so Note 56 gives zero identically.  This proves the assertion directly in
the actual row lattice, without an associated-graded replacement.

## 3. The upper chart and its missing diagonal factor

The coordinate interchange is `s -> a/s`.  If `tau` denotes the matching
column permutation, coefficient comparison gives

```text
ell_(r,-n) tau = a^n ell_(r,n).                       (3.1)
```

Consequently the correct row reflection is

```text
rho_a ell_(r,n)=a^(-n)ell_(r,-n),                     (3.2)
```

and

```text
kappa_(+,epsilon,q)=rho_a kappa_(-,epsilon,q).         (3.3)
```

The bare sign reversal `n -> -n` is correct only after the standard
normalization `a=1`.  Formula (3.2) records the diagonal factor needed
before that normalization.

## 4. Independence

For any finite interval `0<=q<=Q`, the `4(Q+1)` vectors (2.1)--(3.3) are
linearly independent.  Order a putative relation by decreasing `q`.
Because `d_B=1`, its four largest-order rows have order `q+B` and angular
exponents

```text
-L-(q+B),  1-L-(q+B),  L+(q+B),  L+(q+B)-1.
```

They are distinct for `L>=1`; none occurs in a smaller shifted fibre.
Their four coefficients are nonzero, so descending induction kills every
coefficient.

Thus the first block is naturally a rank-four recurrence module, not just
four accidental relations at `q=0`.

## 5. Exact verification

The checker

```text
python tools/check-first-chart-chain-map.py
```

rebuilds the centered Stirling--Hermite matrix over `Q`, constructs all
four families, and multiplies them by every actual source column.  It
verifies:

```text
a=1: L=1,2,3,4,
a=2: L=1,2,3,
q=0,...,B,
every residue=0,
rank=4(B+1).
```

No finite-field reduction or numerical tolerance is used.

## 6. Integral normalization and height

In ordinary coefficient rows the entries contain

```text
(q+m)!/q!.
```

Hence, for the normalized center `a=1`, a primitive shifted fibre has the
safe bound

```text
log ||kappa_(epsilon,q)||_infinity
 =O(B log(B+q))=O(L log(L+q)).                       (6.1)
```

In derivative rows `R_(r,n)=r!ell_(r,n)`, the first family has the
`q`-independent coefficients `d_m`; the second family becomes

```text
sum_m d_m {R_(q+m,1-L-q-m)
           -L(q+m)R_(q+m-1,1-L-q-m)}.               (6.2)
```

Thus its only new shift cost is logarithmic in `q`.  In the endpoint regime
`q<=T=L(log L)^2`, (6.1) is still `O(L log L)`.  The factorial change of
lattice must nevertheless remain visible in the adelic ledger; it cannot
be discarded as a unimodular basis change.

## 7. What this closes, and what it does not

Equations (2.1)--(3.3) construct the full first-block row-relation part of
the desired map.  The remaining definition of the genuine

```text
kappa_L:K_chart -> C_endpoint
```

has two additional obligations:

1. identify the four recurrence generators with four explicit states of
   the integral A3/Koszul SDR, including its exterior-incidence signs;
2. extend the map to the higher `D_B^h T_h` states and the Notes 57--58
   inter-layer differentials, and verify `d kappa_L=kappa_L d` there.

The first-block analytic relations are therefore no longer missing.  The
remaining gap is a finite homological assembly problem, not another
boundary-annihilator guess.
