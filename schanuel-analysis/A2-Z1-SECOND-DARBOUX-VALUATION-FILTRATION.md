# A=2, z=1: valuation filtration for the second Darboux factor

Date: 2026-11-26

## 0. Outcome

Let

```text
E_n=[J,T+C T C^(-1)]
```

be the remaining factor in the leading exponential-Vandermonde
determinant.  This note transfers the balanced primitive-divisor method to
`E_n` and determines its first nonzero filtration layers exactly.

The transfer does not yet prove `det E_n!=0` in every order.  It exposes a
strict obstruction: every residue class of size two cancels identically in
the polar layer.  In even order the next layer has the forced form

```text
[ A_d  A_d ]
[ B_d  B_d ],                                           (0.1)
```

and therefore has a `d`-dimensional kernel.  A second effective map from
that kernel to the cokernel is indispensable.  Thus a one-level
primitive-divisor argument cannot prove the second Darboux factor.  The
subsequent report `A2-Z1-MULTILEVEL-DARBOUX-LIFT.md` further proves that
this second map is itself singular at `(d,p)=(8,17)`, so its proposed
all-order invertibility is false and a genuine multilevel lift is needed.

## 1. Toeplitz coordinates

Use the diagonal `Z` from the first-factor reduction and put

```text
D=Z^(-1) C Z,       H=Z^(-1) T Z.
```

Since `D=[J,H]`, Lagrange differentiation gives the exact formulas

```text
D_(i,j)=(i-j)/(2^(i-j)-1),                    i!=j,
D_(i,i)=0,

H_(i,j)=1/(2^(i-j)-1),                        i!=j,
H_(i,i)=sum_(k!=i) 1/(1-2^(k-i)).                       (1.1)
```

Consequently

```text
Z^(-1) E_n Z=[J,H+D H D^(-1)].                          (1.2)
```

These identities avoid expanding the interpolation matrices `V^(-1)` and
are valid over the rationals in every order for which `D` is invertible.
The latter is now an all-order theorem.

## 2. Polar blocks

Let `p` be an odd prime with `ord_p(2)=d`, put

```text
pi=2^d-1,
```

and assume `2d<=n<=3d`.  Group indices by their residue modulo `d`.  A
class has size `s=2` or `s=3`; write its indices as `r+dt`,
`0<=t<s`.  Reducing the polar coefficients modulo `p` gives

```text
pi D -> d P_s,
pi H -> G_s,                                            (2.1)

P_s=J_s-I_s,
(G_s)_(t,u)=1/(t-u)                         (t!=u),
(G_s)_(t,t)=sum_(u!=t) 1/(t-u).
```

Here `J_s` is the all-ones matrix.  Both `P_2` and `P_3` are invertible in
the relevant residue fields.  Laurent inversion in (1.2) therefore gives
the polar block of `pi E_n`:

```text
F_s=d [N_s, G_s+P_s G_s P_s^(-1)],
N_s=diag(0,...,s-1).                                   (2.2)
```

This calculation is blockwise and all-order.  Direct `2x2` and `3x3`
algebra now gives

```text
F_2=0,
det(F_3)=-2 d^3 !=0 (mod p).                            (2.3)
```

Thus every size-three residue class contributes rank three at the polar
level, whereas every size-two class contributes rank zero.  For the normal
balanced choices this says

```text
n=2d:     rank(pi E_n mod p)=0;
n=2d+1:   rank(pi E_n mod p)=3.                         (2.4)
```

For a general `2d<=n<=3d`, the rank is three times the number of
size-three residue classes.  This proves, rather than merely observes, the
failure of a one-level transfer from the first Darboux factor.

## 3. Exact next layer in even order

Take `n=2d` and write every index as `r+dt`, `0<=r<d`, `t in {0,1}`.
Since all polar blocks have size two, (2.3) shows that `E_n` itself is
`p`-integral.  Put `zeta=2 (mod p)`.  In the order with all `t=0` indices
first and all `t=1` indices second, exact Laurent expansion yields (0.1),
where the diagonal entries vanish and, for `r!=s`, `h=r-s`,

```text
(A_d)_(r,s)=2 h(d-h)/(d(zeta^h-1)),
(B_d)_(r,s)=2 h(d+h)/(d(zeta^h-1)).                     (3.1)
```

The calculation uses

```text
D_(-1)=d I_d tensor P_2,
H_(-1)=I_d tensor G_2
```

and the constant Laurent coefficient

```text
K_0=H_0+P H_0 P
    +d^(-1)(D_0 G P+G D_0 P).                           (3.2)
```

For a cross-residue block, (3.2) simplifies to

```text
(K_0)_(r,s)=
  2/[d(zeta^h-1)] [[d-h,-h],[h,d+h]],                  (3.3)
```

and commuting with `diag(r,r+d)` produces two identical columns, exactly
as in (0.1).

It follows rigorously that

```text
ker(E_n mod p) contains {(x,-x): x in F_p^d}.           (3.4)
```

When `A_d` is invertible, the first-layer rank is exactly `d`.  With

```text
R=[I;-I],
L^t=[-B_d A_d^(-1), I],                                (3.5)
```

the next required certificate is the effective map

```text
Phi_d = p^(-1) L^t E_n R (mod p).                       (3.6)
```

If both `A_d` and `Phi_d` are invertible, elementary block elimination
proves `det E_n!=0` (and, when the displayed division is exact, gives its
first valuation).  Proving those two invertibilities for every balanced
primitive divisor was the initial even-order target.  It is now refuted:
`A_8` is invertible but `rank(Phi_8 mod 17)=7`.  The next effective scalar
is nonzero, so `E_16!=0`; see the multilevel report.  Finite checks still
find both displayed layers invertible at
`(d,p)=(3,7),(4,5),(5,31),(7,127)`, but those checks are not an all-order
proof.

## 4. Odd-order filtration

For `n=2d+1`, first pivot on the unique invertible `F_3` block in (2.3).
The remaining `2(d-1)` coordinates come from size-two residue classes and
start at the constant Laurent layer.  Cross terms through the size-three
block enter one layer later because the inverse of its polar block is
divisible by `pi`.  Hence the next exact target is the constant-layer
Schur complement on those size-two classes, followed, if it is singular,
by its own kernel-to-cokernel map.

For the `d=6` Zsigmondy workaround used by the first factor (`d=5` at
`n=12,13`), there are respectively two and three size-three blocks.  The
same filtration starts with ranks six and nine.  This explains why their
valuations differ from the normal `n=2d` and `n=2d+1` patterns; it is not a
counterexample to nonvanishing.

## 5. Status

```text
Toeplitz-coordinate formula (1.1)--(1.2)      PROVED;
polar residue blocks (2.1)--(2.3)             PROVED;
one-level balanced transfer to E_n             REFUTED;
even constant layer (0.1), (3.1)--(3.4)       PROVED;
all-order invertibility of A_d                  OPEN;
all-order invertibility of Phi_d                REFUTED (d=8,p=17);
odd constant-layer Schur complement           OPEN;
det E_n != 0 for every n>=3                   OPEN;
PBH controllability/observability              NOT CLAIMED;
Schanuel                                       NOT CLAIMED.
```

Run

```powershell
python computations/check_a2_z1_second_darboux_valuation_filtration.py
```

for exact rational checks of (1.1)--(1.2), symbolic checks of (2.2)--(2.3)
and (3.2)--(3.3), and bounded finite-field regressions.  The bounded checks
are not used as an all-order theorem.
