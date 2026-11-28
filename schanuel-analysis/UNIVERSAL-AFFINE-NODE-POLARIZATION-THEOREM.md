# Universal affine-node polarization theorem

## 1. Master family

Use the output basis `U^k V^epsilon`, with `0<=k<n` and `epsilon=0,1`.
For every one of these `2n` slots introduce independent parameters

```text
Z_s=a_s U+t_s V,       W_s=w_s.                       (1)
```

Write

```text
P(Z,W)=sum_h (p_h+r_h W)Z^h,
D=partial_Z+W partial_W.
```

## 2. Hall matching and color isolation

For a target flag monomial, its nested-tail inequalities are precisely the
Hall conditions for matching every colored additive level `h_s` to a slot
`(k_s,epsilon_s)` with `h_s>=k_s`. Put `d_s=h_s-k_s`.

For a `p` factor, use `D^d` and extract the coefficient of `w^0`. For an
`r` factor, use the source-column combination

```text
(D-1)^d=sum_(j=0)^d binom(d,j)(-1)^(d-j)D^j          (2)
```

and extract `w^1`. Both choices become exactly `partial_Z^d` on the selected
spectral coefficient.

The coefficient of `a_s^k t_s^0 w_s^color` is therefore zero for every
additive level other than `h_s`, while at `h_s` it is

```text
(h_s!/k_s!) U^k V^epsilon.                            (3)
```

Indeed, `partial_Z^d Z^h=(h)_d(aU+tV)^(h-d)`, and the simultaneous powers
`a^k t^0` force `h-d=k`.

## 3. Diagonal determinant

Taking (3) in all slots produces the output basis itself. The coefficient
of the chosen flag monomial and parameter monomial in the maximal
determinant is

```text
plus_or_minus product_s h_s!/k_s!,                    (4)
```

which is nonzero in characteristic zero. Combined with the output-degree
flag inclusion, this proves:

> The maximal-minor coefficient map of the universal affine multi-orbit
> family has image exactly the full principal-Borel module over `Q`, for
> every `n`.

Its integral cokernel can only involve the factorials in (4) and the
Vandermonde factors used below.

## 4. Finite actual chart cover

Every determinant has bounded degree in each `a_s,t_s,w_s`. Multivariate
interpolation on finite integer grids expresses the parameter-coefficient
functional above as a rational linear combination of determinants at actual
parameter values. Nonzero values such as `1,2,...` suffice for `w`, so no
spectral evaluation at zero is needed.

This establishes algebraic strictness for a finite multi-orbit chart cover.
It does **not** yet show that one fixed exponential orbit, or a grid with
acceptable height and cardinality for Roy's criterion, realizes the same
cover. That compression and its adelic cost are now the active bottleneck.

## 5. Interpretation of the finite experiments

- fixed three-node strictness fails at `n=4` because the parameters in (1)
  were frozen and shared;
- `n` varying nodes recover the principal root by the Vandermonde theorem;
- two transverse quadratic curves recover the full 55-dimensional p-only
  target at `n=4` because they begin to interpolate the missing `t`
  direction;
- the theorem explains why both node and curve variation are necessary.
