# An S-unit reparametrization of Kawashima's product criterion

Kawashima's distinct-point product theorem need not be applied at the obvious
points `1/2` and `2/3`.  A potentially stronger representation is

```text
u_i=2^(a_i)3^(b_i),       z_i=1-u_i,
Li_1(z_i)=-(a_i*log(2)+b_i*log(3)).
```

If the two exponent vectors have nonzero determinant, their logarithms span
`log(2),log(3)`.  For `m=r=2`, linear independence of the products supplied by
Corollary 2.3 would then imply the degree-two part of algebraic independence,
in particular the irrationality of `log(2)log(3)`.

## 1. Exact rational height budget

Take `0<u_i<1`, write `z_i` over a common positive integer denominator
`beta`, and put `alpha_i=beta*z_i` with coprime affine coordinates.  At the
real place, when `alpha_1,alpha_2` are positive integers smaller than `beta`,
Kawashima's quantity specializes exactly to

```text
V_infinity
 = log(beta)-9*log(A)-4*log(alpha_1)-4*log(alpha_2)-C,

A=max(alpha_1,alpha_2),
C=8*log(2)+3*log(3)+18=26.8410143104...
```

The convergence condition is automatic because `0<z_i<1`.  The formula
shows the severity of the simultaneous approximation required.  Since the two
nonzero, distinct integers `alpha_i` have `A>=2` and
`alpha_1*alpha_2>=2`, positivity already forces

```text
beta > exp(C)*2^13 = 3.717871261099858e15.
```

More generally it forces

```text
A^9*(alpha_1*alpha_2)^4 < beta*exp(-C).
```

Thus two independent `{2,3}`-units must lie in an exceptionally short common
interval near 1.

## 2. Exact exponent-lattice search

`computations/kawashima_sunit_search.py` enumerates

```text
u=2^a*3^b in (0,1)
```

and evaluates the displayed budget after passage to the least common integer
denominator.  For `|a|,|b|<=250`, 125,500 units were generated.  The best
independent pair was the small pair

```text
(a_1,b_1)=(-2,1),  z_1=1/4,
(a_2,b_2)=(-1,0),  z_2=1/2,
```

with a best observed value `V=-34.465633297`.  Restricting to cross-sign
continued-fraction approximants, the best pair was `z=(1/9,1/3)` with
`V=-38.925749486`.  A separate piecewise `p`-adic coordinate search over
rational rescalings did not improve these values.  The rescaling search is a
diagnostic, not a proof of global optimality.

## 3. Asymptotic obstruction from linear forms in logarithms

This reparametrization cannot produce an infinite successful family.  Indeed,
for a cross-sign exponent pair, closeness of `u=2^a3^b` to 1 is governed by

```text
Lambda=a*log(2)+b*log(3).
```

An effective Baker lower bound gives, for `B=max(|a|,|b|)>=2`,

```text
0<|Lambda| >= B^(-K)
```

for an effective absolute constant `K`.  If `u=p/q` is close to 1, then
`|q-p|/q` is comparable with `|Lambda|`; while `log q` is comparable with
`B`.  Consequently

```text
log|q-p| = log q-O(log B) = (1-o(1))*log q.
```

After passage to any common integer denominator, the numerators `alpha_i`
therefore have height `(1-o(1))*log(beta)` unless the other scaling factor
already contributes that height.  Substitution in the exact expression for
`V_infinity` gives

```text
V_infinity <= -16*log(beta)+O(log log(beta))-C
```

along every unbounded nondegenerate family (and an at least equally negative
leading term when the two denominators require additional common scaling).
Thus `V_infinity` is eventually negative.  Baker's theorem makes the remaining
search finite and effective in principle, although its raw explicit bound is
far too large for the finite computation above to close every sporadic case.

## 4. Status

The S-unit change of variables is conceptually valid and would prove the
quadratic test if the height inequality were positive.  It fails on every
computed candidate and is asymptotically impossible for an unbounded family.
What remains logically open is a finite set below the enormous effective
Baker cutoff, together with exotic algebraic-number-field scalings not covered
by the rational common-denominator calculation.
