# A Fermat--radial auxiliary section on a fixed complex neighborhood

## 1. Off-unit-circle orientation

Assume one multiplicative coordinate is not on the unit circle. Replacing
`(c_i,y_i)` by `(-c_i,y_i^(-1))` if necessary, write it as `y` with

```text
|y(p)|<1.
```

On the complex analytic Zariski locus `W(C)`, choose a fixed neighborhood
`U` of `p` and a constant `rho<1` such that

```text
|y(z)|<=rho  for z in U.
```

This neighborhood has a fixed positive analytic capacity; it does not shrink
with any interpolation parameter.

## 2. The two-term auxiliary section

At a good prime, let `q=p^f`, choose `s>=1`, and put

```text
N=p^s(q-1).
```

Define

```text
F_N=y^N(y^N-1).
```

It is a Laurent-polynomial section with two coefficients `1,-1`, hence zero
coefficient height.

### THEOREM 2.1 (simultaneous finite jets and complex contraction)

The section `F_N` has the following properties.

1. At every `F_q`-rational point `xi` of the good special fiber where `y` is
   a unit,

   ```text
   F_N belongs to m_xi^(p^s).
   ```

2. On the fixed complex neighborhood `U`,

   ```text
   sup_U |F_N| <= rho^N(1+rho^N),
   ```

   and therefore

   ```text
   log sup_U |F_N| <= N log rho+log 2.
   ```

3. If `y` is nonconstant on `W`, then `F_N` is a nonzero rational section.
   If it is constant, its value is still nonzero unless that constant is
   zero or a root of unity; both are excluded in the present torus stratum.

### Proof

Modulo `p`, every finite-field value satisfies `y^(q-1)=1`. Moreover

```text
y^N-1=(y^(q-1)-1)^(p^s)
```

in characteristic `p`. Since `y` is a unit, this proves the first assertion.
The second is the triangle inequality. The final assertion follows because
`T^N(T^N-1)` is a nonzero Laurent polynomial and a nonconstant dominant
coordinate cannot map `W` into its finite zero set. QED.

## 3. Why this breaks the Taylor capacity equality

In `22-taylor-capacity-cancellation.md`, an approximation error `epsilon`
forced the useful neighborhood radius to be `O(epsilon)`, consuming the
entire small-value gain.

Here the neighborhood `U` is fixed while

```text
-log sup_U |F_N| >= N |log rho|-O(1)
```

grows linearly in `N`. The finite jet order is `p^s`, so the archimedean
gain per jet order is

```text
(q-1)|log rho|.
```

It can be enlarged by increasing the residue degree `f`, without increasing
the number of coefficients of `F_N`.

This is a genuine two-place auxiliary section, not a comparison between two
different rank notions.

## 4. Several contracting coordinates

If `J` is a set of coordinates oriented with `|y_i(p)|<1`, then

```text
F_(N,J)=product_(i in J) y_i^N(y_i^N-1)
```

has coefficient height at most `|J|log 2`, vanishes to order at least
`|J|p^s` at every finite-field point where the coordinates are units, and
has complex logarithmic norm

```text
<= N sum_(i in J) log rho_i+O(|J|).
```

The construction tensorizes without factorials or Witt-coordinate heights.

## 5. The remaining global costs

The function `F_N` has boundary zeros and poles of order proportional to
`N` on a projective compactification of `W`. A principal-divisor or slope
formula also integrates its complex norm outside `U`, where `|y|` may exceed
one. Those terms can balance the local contraction exactly.

Therefore Theorem 2.1 does not yet give a contradiction. It supplies the
previously missing positive-capacity archimedean input. The remaining
question is a global capacity comparison between:

```text
finite-field jet divisor
  + contraction on U
  versus
boundary pole height
  + norm on W(C) outside U.
```

### BARRIER RADIAL-SCALAR

For `W=P^1` and `y=t`, the divisor is exactly

```text
div(t^N(t^N-1))
 = N[0]+sum_(zeta^N=1)[zeta]-2N[infinity].
```

Thus the finite-field roots and their multiplicities consume the full pole
degree. A scalar principal-divisor argument is globally critical. To expose
the Schanuel defect one must retain the simultaneous system of `m` radial
sections on the `r`-fold `W`, rather than multiply them into one function.

## 6. TARGET FERMAT-RADIAL-CAPACITY

Choose an adelic metric or a family of Chebyshev-type Laurent sections with
the same finite-field jet vanishing such that:

1. the fixed-neighborhood contraction contributes
   `N |log rho|` with its exact leading constant;
2. the boundary pole and complementary complex norms are expressed through
   the sectional capacity of `(W,U,y)`;
3. the finite closed-point jets from `30` contribute their full arithmetic
   slope rather than merely pointwise congruences;
4. the resulting normalized Arakelov degree is strictly negative for every
   `r<m`;
5. the construction remains valid after tensoring all off-unit coordinates
   and treating the unit-circle coordinates separately.

Theorem 2.1 completes the simultaneous local finite/complex construction for
the off-unit stratum. The unresolved part is now a global boundary-capacity
inequality.
