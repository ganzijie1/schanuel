# T4 small-prime Hasse residue: the saturated Smith-layer target

Date: 2026-11-27

## 0. Verdict

The Hasse residual problem admits an exact prime-power layer formulation, but
the relevant layers are layers of a **saturated row lattice**, not merely
zero-polynomials in `(Z/p^e Z)[X]`.  This distinction retains all arbitrary
derivative-order minors and explains why a capacity-only residue tree cannot
prove the desired estimate.

For every endpoint set `E`, the characteristic exponent is exactly the depth
of the newest Hasse row in a rank-one quotient of saturated lattices.  Hence
the endpoint gain is the number of prime-power layers lost when the node `B`
is imposed.  The desired logarithmic estimate is equivalent to one explicit
saturated-layer exchange inequality stated below.  Neither Smith interlacing,
the initial-load model, nor the available integer-valued-polynomial literature
proves that inequality.  No counterexample to it was found in the certified
instances, but this is evidence only.

```text
HASSE_CHARACTERISTIC_AS_SATURATED_LAYER_DEPTH:       PROVED
HASSE_ENDPOINT_GAIN_AS_LOST_LAYER_COUNT:             PROVED
NAIVE_INTEGRAL_ZERO_POLYNOMIAL_LAYER_MODEL:           FALSE
ARBITRARY_DERIVATIVE_MINORS_RETAINED_BY_SATURATION:   PROVED
HASSE_SATURATED_LAYER_EXCHANGE_LOG_BOUND:             OPEN
HASSE_RESIDUAL_LOG_DEPTH_BOUND:                       OPEN
HASSE_RESIDUAL_FACTORIAL_BOUND:                       OPEN
HASSE_RESIDUAL_SUBCRITICAL:                           OPEN
SCHANUEL_PROVED:                                      FALSE
```

## 1. Hasse row lattices and determinantal length

Fix a prime `p`, `q=A+1`, a finite node set `E`, and write

```text
v_n(E)=(binom(n,i) j^(n-i))_(j in E, 0<=i<q).        (1.1)
```

For `k<=q|E|`, let

```text
L_E(k)=sum_(0<=n<k) Z_p v_n(E),
W_E(k)=span_(Q_p){v_0(E),...,v_(k-1)(E)},
Lambda_E(k)=W_E(k) intersect Z_p^(q|E|).              (1.2)
```

The Hasse evaluation matrix has full row rank in this range.  If `Delta_E(k)`
is its rank-`k` determinantal divisor and

```text
D_E(k)=v_p(Delta_E(k)),                               (1.3)
```

then Smith normal form gives the exact length identity

```text
D_E(k)=length_Zp(Lambda_E(k)/L_E(k)).                 (1.4)
```

This is also the sum over all `p^e` Smith layers:

```text
D_E(k)=sum_(e>=1) #{Smith exponents a_i(k)>=e}.       (1.5)
```

Thus the prime-power formulation is exact and finite, with no choice of a
minor and no initial-derivative assumption.

## 2. The adjacent degree is one saturated layer column

Set

```text
alpha_E(T)=D_E(T+1)-D_E(T).                           (2.1)
```

Because `v_T(E)` is independent of `W_E(T)`, one has

```text
L_E(T+1) intersect W_E(T)=L_E(T).                     (2.2)
```

Applying the index formula to

```text
L_E(T) subset Lambda_E(T) subset Lambda_E(T)+Z_p v_T(E)
                                      subset Lambda_E(T+1)
```

and cancelling `[Lambda_E(T):L_E(T)]` yields

```text
p^alpha_E(T)
 = [Lambda_E(T+1): Lambda_E(T)+Z_p v_T(E)].           (2.3)
```

The quotient `Lambda_E(T+1)/Lambda_E(T)` is free of rank one.  If `u_E` is a
primitive generator, then (2.3) says

```text
v_T(E) = unit * p^alpha_E(T) u_E  mod Lambda_E(T).    (2.4)
```

Equivalently,

```text
alpha_E(T)=max {e>=0 :
  v_T(E)+x belongs to p^e Lambda_E(T+1)
  for some x in Lambda_E(T)}.                         (2.5)
```

This is the correct `mod p^e` zero-jet statement.  The correction `x` lies in
the saturation `Lambda_E(T)`, not necessarily in the polynomial row lattice
`L_E(T)`.  Consequently (2.5) includes the Schur/partition improvements from
arbitrary derivative-order minors which invalidate the initial-load formula.

## 3. Endpoint gain is an exact lost-layer count

Put

```text
E_-={0,...,B-1},  E_+={0,...,B},
a_-=alpha_(E_-)(T), a_+=alpha_(E_+)(T).               (3.1)
```

Adding a node imposes more jet conditions, so `a_- >= a_+`.  The Hasse
endpoint gain is therefore

```text
g_p^H(T)=a_- - a_+
        =sum_(e>=1)(1_(e<=a_-)-1_(e<=a_+))
        =#{e : a_+<e<=a_-}.                           (3.2)
```

Let

```text
r=floor(T/B), s=floor(T/(B+1)),
b_p=v_p(r!/s!), eta_p=max(0,g_p^H(T)-b_p).            (3.3)
```

The desired pointwise logarithmic bound is now exactly the following lattice
statement:

```text
SaturatedLayerExchange(A,B,T,p):
 alpha_(E_-)(T)-alpha_(E_+)(T)
 <= v_p(floor(T/B)!/floor(T/(B+1))!)
      +ceil(log_p(max(2,T))).                         (3.4)
```

It is enough to establish (3.4) under

```text
q=A+1 >= 2 ceil(T/B),  p<=B.                          (3.5)
```

Summing its excess gives

```text
sum_(p<=B) eta_p log p <= pi(B)log T+theta(B)=o(T)    (3.6)
```

at the active scales.  The alternative factorial target replaces the last
term in (3.4) by `v_p(A!)`.

## 4. Why ordinary polynomial functions modulo `p^e` are not enough

It is tempting to replace (2.5) by the existence of coefficients
`c_0,...,c_(T-1)` in `Z_p` such that

```text
v_T(E)+sum c_n v_n(E) = 0 mod p^e.                   (4.1)
```

That replacement is false for a general integral row lattice.  The smallest
two-dimensional model is

```text
L_1=<2e_1>,  v=e_1+2e_2 in Z_2^2.                    (4.2)
```

Its determinantal valuations are `D(1)=1`, `D(2)=2`, so the adjacent
characteristic exponent is one.  But `v+c(2e_1)` has odd first coordinate for
every `c in Z_2`, and hence is never divisible by `2`.  Saturating the old
line adds `e_1`; with `x=-e_1` one obtains `v+x=2e_2`, exactly recovering the
one Smith layer.

The same issue occurs in the Hasse problem: lower-degree rational corrections
whose jet vectors are integral belong to `Lambda_E(T)` even when they do not
belong to `L_E(T)`.  Bhargava `p`-orderings describe ordinary value lattices,
and results on `Int^(r)(E,D)` describe the derivative-integral ring and its
generation properties; neither source supplies a uniform comparison of the
two saturated affine depths in (3.4).

There is an independent warning from the exact Hasse matrix.  At

```text
(A,B,k,p)=(5,5,13,2),
```

the actual determinantal valuation is `2`, while minimizing the confluent
Vandermonde valuation over initial derivative loads gives `6`.  The four-unit
improvement comes from non-initial derivative minors.  Formula (1.4) retains
them; a residue tree indexed only by node capacities does not.

## 5. Exact remaining lemma

A proof must therefore refine the residue tree by the saturated flags

```text
Lambda_E(0) subset Lambda_E(1) subset ...             (5.1)
```

and compare the primitive rank-one classes of `v_T` before and after adding
the endpoint.  The precise missing lemma is (3.4).  A sufficient proof may be
given by a filtration whose exceptional levels are charged either

```text
v_p(r!/s!)                                           (baseline levels)
```

or to at most one level for each scale

```text
B mod p, B mod p^2, ..., B mod p^ceil(log_p T).       (5.2)
```

But it must prove that all Schur/partition exchanges inside a residue class
are absorbed by saturation.  Merely counting node collisions at each depth
does not establish this.

Certified positive-residue cases remain

```text
(A,B,T,p,eta_p)=(11,8,47,3,1),
                (13,8,56,3,1),
                (14,8,56,3,1),
                (14,9,63,3,2).                       (5.3)
```

They satisfy both proposed bounds.  They do not prove either bound.

## 6. Reproduction and references

Run:

```powershell
python computations/check_t4_smallprime_hasse_saturated_layers.py
```

The checker verifies the Smith-layer identities, the saturation counterexample,
the known failure of the initial-load model, and the four exact residual
certificates.  It does not assert the open exchange inequality.

Relevant background:

- M. Bhargava, *On P-orderings, rings of integer-valued polynomials, and
  ultrametric analysis*, JAMS 22 (2009), 963--993,
  https://doi.org/10.1090/S0894-0347-09-00638-9.
- L. Klingler and Y. Villanueva, *Rings of integer-valued polynomials and
  derivatives on finite sets*, Arch. Math. 100 (2013), 245--254,
  https://doi.org/10.1007/s00013-013-0495-2.
