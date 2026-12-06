# Naive Taylor thickening is capacity-critical

## 1. Local transverse geometry

Let `W` be the `r`-dimensional Zariski locus of a hypothetical minimal
counterexample and let `p` be the distinguished complex point. In local
coordinates `u` on `W(C)` centered at `p`, set

```text
g(u)=y(u)-exp(x(u)).
```

The isolated transverse intersection means that the differential of `g`
has rank `r`. After shrinking the neighborhood and choosing norms, there
are positive constants `a,b` such that

```text
a ||u|| <= ||g(u)|| <= b ||u||.
```

Thus the exponential graph separates from `W` to first order. This is
excellent for isolation, but it makes a naive capacitary thickening critical.

## 2. Exact radius obstruction

### LEMMA 2.1 (first-order capacity cancellation)

Suppose an algebraic approximant gives an analytic vector `h_D` on the local
chart with

```text
||h_D(u)-g(u)|| <= epsilon_D
```

on a fixed neighborhood. If

```text
sup_(||u||<=rho_D) ||h_D(u)|| <= C epsilon_D,
```

then

```text
rho_D <= (C+1) epsilon_D/a.
```

### Proof

Choose a point on the sphere of radius `rho_D`. The lower transverse bound
and the approximation inequality give

```text
||h_D(u)|| >= a rho_D-epsilon_D.
```

The assumed upper bound yields the result. QED.

Consequently

```text
-log rho_D >= -log epsilon_D-O(1).
```

The logarithmic small-value gain and the logarithmic capacity cost have the
same leading constant. Raising `h_D` to a power multiplies both by that same
power and does not create strictness.

## 3. Taylor approximation exhibits the equality

On a fixed disk `|z|<=R`, the degree-`D` Taylor polynomial for the exponential
has remainder

```text
epsilon_D <= exp(R) R^(D+1)/(D+1)!.
```

Stirling's formula gives

```text
-log epsilon_D
 = D log(D/R)-D+O(log D).
```

Lemma 2.1 forces a transverse ball of comparable smallness to have

```text
-log rho_D
 >= D log(D/R)-D+O(log D).
```

Hence the factorial Taylor gain is consumed by the capacity of the
first-order transverse neighborhood. This is the capacitary counterpart of
the critical determinant balances already found in the affine-logarithm and
conic Pade tests.

### BARRIER TAYLOR-CAP

Ordinary Taylor truncation of `exp`, combined only with the transverse
simple-zero estimate, cannot provide the strict archimedean surplus required
by `CAPACITARY-FITTING`.

## 4. Mechanisms that could break the equality

Only a mechanism changing the order or the available analytic radius can
improve the leading constant.

### High-order contact

If an integral approximant has contact order `q>1` with the exponential germ
after restriction to `W`, so that the transverse residual begins with
`O(||u||^q)`, then a smallness scale `epsilon` permits radius roughly
`epsilon^(1/q)`. The capacity cost is divided by `q`. The difficulty is that
the coefficients defining the center are transcendental, so ordinary jet
interpolation at `p` is not arithmetically available.

### Two-radius analytic continuation

Arithmetic-holonomy arguments obtain strictness by constructing a section on
a larger analytic domain and measuring it on a smaller one. A Schwarz or
capacity factor involving the ratio of the two domains can give a surplus
not present in the one-radius Taylor estimate.

### Multicenter dilation packets

The coordinatewise points `[k]p` give many exact centers on the exponential
graph. A determinant may have high total vanishing distributed among these
centers while its analytic continuation is controlled on one connected
domain. Collision estimates can then convert the number and separation of
centers into a capacity gain, as in sharp interpolation arguments.

### Modular quotient

A modular or anharmonic quotient can enlarge the singularity-free domain by
identifying several branch orbits. This is the precise possible role of the
modular constructions in `03`--`07`: they must improve a two-radius capacity
constant, not merely reparametrize the same local germ.

## 5. TARGET TWO-RADIUS-FITTING

Construct integral auxiliary sections on the arithmetic model of `W` such
that:

1. their restrictions to the exponential graph extend to a common analytic
   domain containing a large coordinatewise dilation packet;
2. their zero/jet multiplicity at the packet centers is large enough for a
   Schwarz--capacity upper bound with a strict surplus over local Taylor
   contact;
3. divided-power jets keep the finite lattice primitive;
4. a rectangular Cartier evaluation map supplies the normalized finite gain
   without identifying p-rank with dilation Vandermonde rank, in accordance
   with `23` and `24`;
5. the analytic continuation, collision, horizontal-divisor, and line-bundle
   costs leave a strictly negative total Arakelov slope.

The local simple-zero germ alone fails clause 2 by Lemma 2.1. The next proof
attempt must therefore be genuinely multicenter or use a larger analytic
continuation domain.
