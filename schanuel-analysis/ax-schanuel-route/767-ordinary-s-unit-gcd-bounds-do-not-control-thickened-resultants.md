# 767. Ordinary S-unit gcd bounds do not control thickened resultants

The common-prime obstruction of Note 764 naturally suggests theorems on
`gcd(2^u-1,3^v-1)`.  Known Subspace-Theorem estimates do control the
unweighted gcd for independently varying exponents.  They do not, however,
control the multiplicity-weighted local length occurring in general binomial
resultants.

## 1. What the literature gives

Bugeaud--Corvaja--Zannier prove, for multiplicatively independent fixed
integers `a,b`,

```text
log gcd(a^n-1,b^n-1)=o(n).                                   (1.1)
```

This is a same-exponent theorem.  For independent exponents one may instead
apply Levin's multivariable `S`-unit gcd theorem to

```text
Gamma=<(2,1),(1,3)> in G_m^2,
f=X-1, g=Y-1.                                                 (1.2)
```

For every fixed `eta>0`, outside finitely many translates of proper subtori,

```text
log gcd(2^u-1,3^v-1)
 < eta max(u log 2,v log 3).                                  (1.3)
```

On the positive exponent grid, a translate `X^aY^b=lambda` with `ab!=0`
contains at most one point: subtracting two solutions would give a nontrivial
relation between `2` and `3`.  The cases `a=0` or `b=0` give finitely many
fixed rows or columns.  Hence (1.3) is uniform once both `u,v` exceed a
threshold depending on `eta`.  The threshold is ineffective.

## 2. The resultant multiplicities

For two rational times, put

```text
g=gcd(n,n'), h=gcd(m,m'), Delta=|mn'-m'n|,
u=Delta/g, v=Delta/h.                                        (2.1)
```

After removing the pure base powers, the two resultants contain

```text
(2^u-1)^g, (3^v-1)^h.                                        (2.2)
```

Their common local length is

```text
W(g,h;u,v)
 =sum_p min(g v_p(2^u-1),h v_p(3^v-1)) log p.                (2.3)
```

The elementary consequence of (1.3) is only

```text
W <= max(g,h) log gcd(2^u-1,3^v-1)
  <= eta max(g,h)max(u log2,v log3).                          (2.4)
```

When `g/h` is unbalanced, (2.4) may lose the same factor that the desired
degree-scale estimate is trying to save.  The ordinary gcd controls
`min(v_p(A),v_p(B))`; it does not control the weighted truncation
`min(gv_p(A),hv_p(B))` uniformly in growing `g,h`.

The exceptional fixed rows and columns are not the main obstruction.  The
relations `u=ht`, `v=gt`, `gcd(g,h)=1` imply that fixing `u` fixes `h,t`.
For each prime dividing `2^u-1`, LTE bounds the remaining valuations by
`O(1+v_p(g))`, giving only logarithmic growth along such a row; similarly for
a fixed `v` column.

## 3. Why pointwise little-o does not aggregate automatically

The target for a packet is a weighted estimate of the form

```text
sum_pairs W(g,h;u,v)=o(epsilon^2 H^4)                         (3.1)
```

for the specified edge/pair family.  Existing theorems do not imply (3.1):

- their `eta` is fixed and the threshold is ineffective, so one cannot set
  `eta=eta(H)` inside a growing packet;
- the polynomials in (2.2) have growing multiplicities `g,h`;
- summing a pointwise `o(max(u,v))` bound over a family whose total height is
  larger than the target scale need not give a target-scale little-o;
- (2.4) is nonuniform under a large ratio `g/h`.

The missing input is a weighted/truncated `S`-unit gcd theorem or a direct
average valuation bound for (2.3), tailored to the chosen rational-time
graph.

## 4. Farey neighbours remain closed

For Farey neighbours, `g=h=1` and `Delta=1`.  Hence `u=v=1`, the non-base
factors in (2.2) are `1` and `2`, and Note 764 computes the entire simultaneous
CRT cokernel exactly.  Its chain logarithm is `O(epsilon H^3)`, which is
`o(epsilon^2H^4)` when `epsilon H` tends to infinity.  No `S`-unit theorem is
needed for that special case.

## Status

- `THEOREM (imported)`: unweighted independent-exponent gcds satisfy (1.3)
  away from the standard exceptional subtori.
- `REDUCTION`: general-pair common resultant content is governed by the
  weighted local sum (2.3).
- `BARRIER`: ordinary BCZ/Levin gcd bounds do not imply the packet estimate
  (3.1) with growing `g,h`.
- `TARGET`: prove a weighted average form of (3.1), or remain with the exact
  Farey-neighbour no-go and the saturated two-channel target of Note 765.

