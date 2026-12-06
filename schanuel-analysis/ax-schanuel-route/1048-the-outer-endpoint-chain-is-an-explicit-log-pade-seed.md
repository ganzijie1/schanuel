# The outer endpoint chain is an explicit log-Pade seed

Status: an all-`L`, all-clean-page closed seed for the upper outer endpoint
chain.  It solves the depth-two top-edge equations exactly.  It is not yet
an old-boundary circuit, because the inner central rows still require
higher-depth corrections.

## 1. The outer row has one logarithmic symbol

Let `x` be any source vector whose positive outer `Z`-edge coefficients
`x_(L,0,u,0)` vanish, as they do for every old boundary state.  Put

```text
a_u=x_(L,0,u,1),       b_u=x_(L-1,0,u,0),
c_u=x_(L-2,0,u,0),     d_u=x_(L,1,u,0),
h_u=a_u+(L-1)b_u+2d_u.
```

For every degree `k` in the first shifted block

```text
2L+1 <= k <= 4L+1,                              (1.1)
```

the upper central edge is `(k,k+L-2)`.  The same support calculation as in
Note 1042, now with arbitrary `k`, gives

```text
A_(k,k+L-2)(x)=M_k(c)+k M_(k-1)(h),              (1.2)
M_j(s)=sum_u s_u u! {j\brace u}.
```

Define ordinary source polynomials

```text
C(z)=sum_u c_u z^u,       H(z)=sum_u h_u z^u.
```

Since

```text
sum_j M_j(s)t^j/j! = S(exp(t)-1),
```

equation (1.2) is equivalently

```text
A_(k,k+L-2)(x)
 = k! [t^k] {C(exp(t)-1)+t H(exp(t)-1)}.          (1.3)
```

Putting `z=exp(t)-1`, hence `t=log(1+z)`, identifies the exact symbol

```text
C(z)+log(1+z)H(z).                               (1.4)
```

## 2. A closed Pade pair for every clean page

Fix a clean page `q`, so

```text
2L+2 <= q <= 4L-1,
m=2L,                 n=q-2L-1,                 (2.1)
```

and therefore `1<=n<=2L-2`.  Set

```text
H_(m,n)(z)=sum_(j=0)^n
  binom(n,j) binom(m,j)/binom(m+n,j) z^j.        (2.2)
```

Let `C_(m,n)` be minus the degree-`m` Taylor truncation of
`H_(m,n)(z)log(1+z)`.  Then

```text
C_(m,n)(z)+H_(m,n)(z)log(1+z)
 = epsilon_(m,n) z^(m+n+1)+O(z^(m+n+2)),        (2.3)

epsilon_(m,n)=(-1)^(m+n+2)
 (m! n!)^2/((m+n)!(m+n+1)!) != 0.               (2.4)
```

Since `m+n+1=q` and `exp(t)-1=t+O(t^2)`, the same pair in (1.3) kills
every top-edge coefficient below degree `q` and has current value

```text
q! epsilon_(m,n) != 0.                           (2.5)
```

Both polynomials fit the available source box: `deg C<=2L` and
`deg H=n<=2L-2`.  They may be realized using only the two actual families

```text
c_u [L-2,0,u,0]       and       h_u [L,0,u,1].  (2.6)
```

Their valuations are at most `2L` and `2L-1`, respectively, so they are
old columns on every page (2.1); their total degrees are far below the
omitted top of `Lambda_L`.

## 3. Proof of the denominator formula

Write `H=sum q_j z^j` and put `r_j=(-1)^j q_j`.  For a Taylor coefficient
of order `k>m`, the cancellation condition is, up to a common sign,

```text
sum_(j=0)^n r_j/(k-j)=0.                          (3.1)
```

The rational function on the left of (3.1) is exactly

```text
sum_j r_j/(X-j)
 = (m!n!/(m+n)!)
   prod_(a=1)^n (X-m-a) / prod_(j=0)^n (X-j).    (3.2)
```

Its residues at `X=j` give (2.2).  Its numerator vanishes at
`m+1,...,m+n`, proving all cancellations.  Evaluation at
`X=m+n+1` gives the nonzero magnitude in (2.4); the alternating Taylor
sign supplies its sign.  Thus (2.2)--(2.4) are identities, not inferred
from finite data.

## 4. Exact remaining lifting problem

The pair (2.6) is a top-edge seed, not a vector in `B_(q-1)`: it can still
have nonzero values on inner rows.  However, the endpoint depth identity
of Note 1044 is triangular: corrections of source depth greater than two
do not change the outer functional (1.4).  The remaining theorem can
therefore be phrased as a lifting statement:

> lift the log-Pade seed through successive inner depth rows using columns
> of strictly increasing boundary depth, without changing (2.5).

For the adjacent endpoint the next symbol contains the depth-three layer;
continuing this lift across the endpoint band is the natural candidate for
the sought all-page right inverse.  This separates the first nonzero pivot
from the still-open transverse compatibility problem.

Run

```text
python tools/check-outer-endpoint-log-pade.py
```

The checker verifies the rational identity, exact error coefficient, and
the original Newton-matrix row formula for all clean pages through `L=12`.
