# The cubic `1/j` descent test for `log 2 log 3`

## 1. Purpose

This note turns `TARGET S3-DESCENT` into a finite local-monodromy test. It is
not a proof of irrationality. It records exactly what must hold before the
full arithmetic-holonomy inequality is recomputed.

## 2. The quotient map

The Calegari--Dimitrov--Tang construction first symmetrizes under

```text
x -> x/(x-1)
```

and uses

```text
y=x^2/(x-1).
```

The full anharmonic invariant then factors through `y`:

```text
u=1/j(x)
 =x^2(1-x)^2/(256(1-x+x^2)^3)
 =y/(256(y-1)^3).
```

Thus the remaining map `P^1_y -> P^1_u` has degree three, not six. Its
derivative is

```text
du/dy=-(2y+1)/(256(y-1)^4),
```

and its branch values are `0`, `1/1728`, and infinity. The fibre over
`1/1728` consists of `y=4` and the double point `y=-1/2`.

## 3. Target singular fibres

For `a=3`, `b=2`, the four extra singularities of the published order-four
operator are approximately

```text
22.8001743163540,   4.34196130737692,
-1.13992027850963, -0.00221534522131228.
```

Their `u`-values occur in two pairs:

```text
u_1=8.59643340673079e-6,
u_2=4.54403566593270e-4.
```

Since the sum of the three roots of

```text
256u(y-1)^3-y=0
```

is three, the missing third points in these fibres are

```text
-19.7979589711327,  -0.202041028867291.
```

They are not among the stated singularities of the published operator.

## 4. Local descent criterion

Let `L` be the rank-four differential module over `C(y)` attached to the
homogeneous equation. Rank-preserving descent to a rank-four module over
`C(u)` requires the local monodromies above every unramified point of one
`u`-fibre to be conjugate. Ramification changes the condition by raising
the downstairs monodromy to the ramification index.

This yields two concrete tests.

1. At `u=1/1728`, the known order-two monodromy at `y=4` is compatible with
   ordinary behaviour at the double point `y=-1/2`, because its square is
   trivial.
2. At each of `u_1,u_2`, all three points are unramified. If either listed
   target singularity has nontrivial local monodromy while the missing third
   point is ordinary, rank-preserving descent is impossible.


## 5. RESULT: rank-preserving descent fails

The four target singularities are not apparent. Write

```text
A(a,x)=1/sqrt(1-2ax+x^2),
P_A(x)=A(a,x) star A(b,x).
```

At each root `r` of `1-2ax+x^2`, the first function has a nonzero
local term `c(1-x/r)^(-1/2)`. Its coefficient contribution is
`c r^(-n)/(sqrt(pi n))`. Multiplying coefficients in the Hadamard
product shows that each product `rs` of a root for `a` and a root for
`b` contributes

```text
-(cd/pi) log(1-x/(rs))
```

with nonzero coefficient. Hence `P_A` has nontrivial unipotent local
monodromy at all four product points.

For `a=3,b=2`, none of these product points is `0` or `2`, so the map
`x -> y=x^2/(x-1)` is unramified there. Also `x/(x-1)` does not send
any of the four product points to another one. Consequently, in
This last assertion is exact: the four products are the roots of

```text
F(X)=X^4-24X^3+50X^2-24X+1,
```

whereas applying `X -> X/(X-1)` gives, after clearing denominators,
`4X^4-8X^3-16X^2+20X+1`; the two polynomials have gcd one.

```text
G_A(y)=P_A(x)+P_A(x/(x-1)),
```

only one summand contributes the logarithmic branch at each target
point; cancellation is impossible. The missing third point in each
`u`-fibre is outside the singular set in Proposition 14.1.11 and is
ordinary.

Thus the local monodromies over an unramified `u`-fibre are not
conjugate. The published rank-four module cannot descend, with rank
four, through `u=y/(256(y-1)^3)`.

## 6. Rank and arithmetic ledger

The surviving route is direct image or a proper trace subquotient. The
published operator has order four, so direct image through the cubic map
has generic rank twelve. The full 17-function independence package is not
automatically multiplied by three; it must be rebuilt from the direct-image
module and its primitives.

There is a separate arithmetic penalty at the target. The paper assumes odd
`a,b`; here `b=2`. Its own coefficient formulas place the relevant series in
`Z[1/2][[y]]`, adding an exponential power-of-two denominator cost. Any
claimed proof must include this term in the denominator-type array before
comparing it with the analytic capacity gain from moving the singularities.

## 7. Acceptance conditions

The route survives only if at least one of the following is proved:

- `COLLISION`: conjugate jets in the rank-twelve direct image yield a
  determinant saving larger than the rank and denominator penalties;
- `TRACE-SUBQUOTIENT`: an invariant trace or proper subquotient retains the
  unlikely period relation with lower rank and controlled denominators;
- `DIRECT-IMAGE`: the full rebuilt independence package still satisfies the
  arithmetic-holonomy inequality after the power-of-two penalty.

The small numerical `u`-values remain useful analytic evidence, but the
rank-four descent interpretation is now ruled out.
