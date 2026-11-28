# Audit of Kawashima's 2026 polylogarithm criterion

Makoto Kawashima's 2026 preprint gives a new linear-independence criterion for
products of polylogarithms at distinct algebraic points. Since

```text
Li_1(1/2)=log(2),       Li_1(2/3)=log(3),
```

its Corollary 2.3 is a natural candidate for proving the irrationality of
`log(2)log(3)`. This note checks the criterion exactly.

## 1. The criterion

For `m,r>=1`, put `M=(m+1)^r-1`. Given pairwise distinct
`alpha=(alpha_1,...,alpha_m)` and a place `v`, the paper defines

```text
V_v(alpha,beta)
 = (M+1)h_v(beta)-h_v(alpha)
   -M*(h(beta)+(1/m)sum_i h(alpha_i)+h(alpha))
   -C(m,r),

C(m,r)=M*log(2)+r(r+1)/2*log(m+1)+r+r*M.
```

If `|beta|_v>H_v(alpha)` and `V_v(alpha,beta)>0`, Corollary 2.3 gives linear
independence over the ground number field of `1` and all products

```text
Li_{s_1}(alpha_{i_1}/beta)*...*Li_{s_k}(alpha_{i_k}/beta)
```

of total weight at most `r`.

For the target product one must take at least `m=2,r=2`, so `M=8`, and set

```text
z_1=alpha_1/beta=1/2,
z_2=alpha_2/beta=2/3.
```

## 2. Scaling-independent obstruction

The standard height inequality gives

```text
h(alpha_i)=h(beta*z_i) >= h(beta)-h(z_i).
```

Also `h_v(beta)<=h(beta)`, while `h_v(alpha),h(alpha)>=0`. Therefore, for
arbitrary algebraic `alpha_i,beta` with the two prescribed ratios,

```text
V_v(alpha,beta)
 <= (1-M)h(beta)+(M/m)sum_i h(z_i)-C(m,r)
 <= (M/m)sum_i h(z_i)-C(m,r).
```

For `z_1=1/2,z_2=2/3`, their heights are `log(2),log(3)`. Substitution gives

```text
V_v(alpha,beta)
 <= 4*(log(2)+log(3))
    -(8*log(2)+3*log(3)+18)
 = -4*log(2)+log(3)-18
 < 0.
```

This contradicts the required positivity for every common scaling and over
every number field or place. Consequently Corollary 2.3 does not directly
prove the irrationality of `log(2)log(3)`.

## 3. What remains useful

The paper supplies two ingredients absent from the original CDT route:

1. a formal Rodrigues-ideal mechanism for constructing Padé systems for
   products of polylogarithms at distinct points;
2. explicit Padé-type approximants for powers of a logarithm in its appendix.

The obstruction above concerns the published arithmetic size criterion, not
the functional construction or determinant nonvanishing. A possible next step
is to combine those Padé systems with arithmetic holonomy bounds whose
analytic continuation term is sharper than Kawashima's direct Siegel estimate.
That hybrid theorem is not presently available and must be proved rather than
assumed.

Alternative logarithmic identities could replace `(1/2,2/3)` by other points,
but they must be audited together with the height cost of the multiplicative
relations. Merely scaling `alpha` and `beta` cannot change the conclusion
above.

