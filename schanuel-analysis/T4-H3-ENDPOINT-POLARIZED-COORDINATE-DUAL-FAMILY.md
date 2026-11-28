# Explicit endpoint-polarized coordinate dual family

Date: 2026-11-28

## 0. Verdict

The strongest single-coordinate projection found for every `5<=s<=10` is
not an opaque LLL vector.  It is the explicit family

```text
z_s^R=e_(s-1,s-1),             xi_s^R=P_s z_s^R,
P_s=I-A_s^t(A_s A_s^t)^(-1)A_s.
```

A slightly stronger and equally explicit two-coordinate family on most of
the tested range is the parity-polarized endpoint jet

```text
z_s^pm=e_(s-1,s-1)+(-1)^s e_(0,s-1),
xi_s^pm=P_s z_s^pm.                              (0.1)
```

Both lie in `K_s^*` for a structural reason: if `k` is an integral vector in
`K_s=ker_Z A_s`, then

```text
<P_s z,k>=<z,k> in Z.                            (0.2)
```

Thus no lattice reduction is needed to define or certify these vectors.
Their norm and endpoint phase reduce exactly to one Schur determinant and
one Cramer numerator.  This gives a concrete asymptotic target, but does not
yet prove that the Cramer numerator stays far enough from multiples of the
Gram determinant.

```text
EXPLICIT_UNIT_COORDINATE_FAMILY:                     EXACT
PARITY_POLARIZED_ENDPOINT_FAMILY:                   EXACT
SCHUR_CRAMER_RATIO_FORMULA:                         EXACT
SMALL_S_STRUCTURE_CHECK_S4_TO_S7:                   PASS
ASYMPTOTIC_MODULAR_NONCANCELLATION:                 OPEN
ASYMPTOTIC_QUADRATIC_HEIGHT_BOUND:                  NOT_PROVED
SCHANUEL_PROVED:                                    FALSE
```

## 1. Closed columns and the explicit family

Put `m=floor(s^2/2)` and

```text
A_s(h;(j,r))=(h)_r j^(h-r),   0<=h<m,
b_s(h)=s^h.
```

Write `a_R=A_s e_(s-1,s-1)` and `a_L=A_s e_(0,s-1)`.  Their entries are

```text
a_R(h)=0                                      (h<s-1),
a_R(h)=(h)_(s-1)(s-1)^(h-s+1)                (h>=s-1),

a_L(h)=(s-1)!                                 (h=s-1),
a_L(h)=0                                      (h!=s-1).       (1.1)
```

Consequently the two families use only

```text
u_s^R=A_s z_s^R=a_R,
u_s^pm=A_s z_s^pm=a_R+(-1)^s a_L.             (1.2)
```

The alternating sign is forced by reflection, rather than merely fitted to
the data.  If `R f(x)=f(s-1-x)`, then

```text
L_s(Rf)=-L_s(f),
L_s f=f^(s-1)(s-1)+(-1)^s f^(s-1)(0).          (1.3)
```

Thus the polarized functional is always reflection-odd, independently of
the parity of `s`.  The opposite sign is reflection-even.  This explains why
a fixed left/right sign fails to remain the stronger choice when `s` changes
parity.

## 2. Exact Schur-Cramer certificate

Let

```text
G_s=A_s A_s^t,       D_s=det G_s,
u=A_s z,             kappa=||z||_2^2.
```

For the unit family `kappa=1`; for (0.1), `kappa=2`.  Direct orthogonal
projection gives

```text
||P_s z||_2^2=kappa-u^t G_s^(-1)u=E_s/D_s,    (2.1)

E_s=det [ G_s  u ] .                          (2.2)
          [ u^t kappa ]
```

If `A_s c=-b_s`, then the integer term `<z,c>` disappears modulo one and

```text
<P_s z,c> = <z,c>+u^t G_s^(-1)b_s,
N_s=D_s u^t G_s^(-1)b_s=u^t adj(G_s)b_s in Z. (2.3)
```

Set

```text
p_s=min(N_s mod D_s, D_s-(N_s mod D_s)).       (2.4)
```

The phase-to-norm ratio and the resulting sup-height bound are therefore

```text
dist(<P_s z,c>,Z)/||P_s z||_2 = p_s/sqrt(D_s E_s),
H(c) >= p_s/(s sqrt(D_s E_s)).                 (2.5)
```

This is the useful separation.  `E_s/D_s` is an analytic Christoffel-type
quantity; `p_s` is an arithmetic modular non-cancellation quantity.  A
quadratic asymptotic lower bound would follow from

```text
log p_s - (log D_s+log E_s)/2 >= delta*s^2      (2.6)
```

for some fixed `delta>0` and all sufficiently large `s` (the extra `log s`
for height is negligible on the `s^2` scale).

## 3. Discrete Sobolev reproducing-kernel form

Let

```text
v_m(x)=(1,x,...,x^(m-1))^t,
K_s(x,y)=v_m(x)^t G_s^(-1)v_m(y).
```

The Gram matrix has the exact discrete Sobolev decomposition

```text
G_s=sum_(j=0)^(s-1) sum_(r=0)^(s-1)
       v_m^(r)(j) v_m^(r)(j)^t.                (3.1)
```

For the unit family, (2.1)-(2.3) become

```text
||xi_s^R||^2
 =1-[partial_x^(s-1) partial_y^(s-1) K_s(x,y)]_(x=y=s-1),

phase raw
 =[partial_x^(s-1) K_s(x,s)]_(x=s-1) mod Z.    (3.2)
```

For the polarized family define

```text
L_s f=f^(s-1)(s-1)+(-1)^s f^(s-1)(0).
```

Then

```text
||xi_s^pm||^2=2-L_(s,x)L_(s,y)K_s(x,y),
phase raw=L_(s,x)K_s(x,s) mod Z.               (3.3)
```

This identifies the relevant analytic object as an endpoint derivative
Christoffel function for a finite discrete Sobolev polynomial space.  It is
a more direct target for asymptotics than the coordinates of an LLL basis.

There is also an exact symmetry reduction.  The inner product behind (3.1)
is invariant under `R f(x)=f(s-1-x)`, because each derivative acquires the
same sign in both factors and the nodes are permuted.  Therefore its even
and odd reflection eigenspaces are orthogonal.  By (1.3), `L_s` and its
Riesz representer live entirely in the odd block.  In particular,

```text
L_(s,x)K_s(x,s)
 =1/2 L_(s,x)(K_s(x,s)-K_s(x,-1)),             (3.4)
```

and both terms in (3.3) can be computed from the odd block alone.  An
even/odd basis consequently block-diagonalizes the Gram problem over `Q`,
halving the effective determinant dimension.  Keeping track of the powers
of two introduced by an integral even/odd basis is necessary before turning
this rational factorization into a prime-adic statement about `p_s`.

## 4. Finite exact data and family comparison

The entries below are `s^(-2) log(phase/||xi||)`; the height exponent is
obtained by subtracting `log(s)/s^2`.  The values arise from exact integers
`p_s,D_s,E_s` and are rounded only for display.

| `s` | unit ratio | unit height | parity ratio | parity height |
|---:|---:|---:|---:|---:|
| 4 | 0.062967 | -0.023676 | 0.086096 | -0.000547 |
| 5 | 0.066962 | 0.002584 | 0.064904 | 0.000527 |
| 6 | 0.102017 | 0.052246 | 0.103157 | 0.053385 |
| 7 | 0.089444 | 0.049731 | 0.098725 | 0.059013 |
| 8 | 0.107582 | 0.075091 | 0.117051 | 0.084560 |
| 9 | 0.108509 | 0.081383 | 0.110194 | 0.083068 |
| 10 | 0.117250 | 0.094224 | 0.116070 | 0.093044 |

The unit family is the strongest tested single-coordinate projection for
every `5<=s<=10`.  The parity family is the strongest tested support-at-most
two family at `s=4,6,7,8,9`, and remains close at `s=5,10`.  These are finite
observations, not an optimality theorem.

The same low-support scan also rules out several overly simple guesses on
this range:

1. A fixed-sign left/right endpoint pair is not stable; the preferred sign
   alternates with parity.
2. Contiguous higher node finite differences do not enter the five strongest
   tested candidates.
3. Derivative-order finite differences are not stable leaders; only at
   `s=10` does one first difference become near-leading.
4. Generic coordinate pairs are usually weaker than the endpoint
   highest-derivative pair.

None of these finite exclusions rules out a different asymptotic family.

## 5. Reproduction and next proof target

Run

```powershell
python computations/check_t4_h3_endpoint_polarized_coordinate_dual_family.py
```

The checker does not invoke LLL.  It processes `s=4,...,7` one at a time and
verifies (1.1), the exact projection identity, (2.1)-(2.5), nonzero phase,
and the displayed small-`s` regression values.  The formulas themselves are
valid for every `s` for which `A_s` has full row rank.

The next proof problem is now sharply split:

1. derive uniform endpoint derivative Christoffel asymptotics for `E_s/D_s`;
2. prove a lower bound on the least residue `p_s`, likely through a prime or
   Smith-normal-form analysis of `G_s` and the Cramer numerator `N_s`;
3. test whether reflection symmetry block-diagonalizes `G_s` enough to make
   the parity family's integer determinants factor with controlled powers of
   two; the rational even/odd block diagonalization is already exact.
