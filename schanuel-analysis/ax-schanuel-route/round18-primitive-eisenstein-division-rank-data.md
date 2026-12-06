# Primitive Eisenstein division-algebra rank data

## Status

`EXACT CHECK` for `Q=3,5`.  This note records finite-level evidence, not a
uniform nonvanishing theorem.

## 1. Target curve and the even-weight recurrence

For `lambda=-1/2`, translating the Legendre coordinate by
`x_L=X+1/6` gives

\[
 y^2=X^3-\frac7{12}X-\frac5{54}.
\]

Thus, with `X=wp(z)` and `wp'(z)=2y`,

\[
 (\wp')^2=4X^3-g_2X-g_3,
 \qquad g_2=\frac73,\quad g_3=\frac{10}{27}.
\]

For even `k`, apart from its fixed nonzero factorial normalization, the
weight-`k` Eisenstein--Kronecker value is the polynomial

\[
 P_k(X)=\frac{\wp^{(k-2)}(z)}{(k-1)!}.
\]

Starting with `P_2=X`, these polynomials satisfy

\[
 P_{k+2}=\frac1{k(k+1)}\left(
 (4X^3-g_2X-g_3)P_k''+(6X^2-g_2/2)P_k'
 \right).                                                \tag{1.1}
\]

The checker drops the nonzero factorials and iterates the operator in
parentheses.  Weights `K+6i` then correspond to every third iterate.

## 2. The two parity packets as division algebras

The rational two-torsion `X`-coordinates are

\[
 T\in\{-1/6,5/6,-2/3\}.
\]

For odd `Q`, let `phi_Q/psi_Q^2` be the `X`-coordinate of `[Q]P`.
The exact factorization is

\[
 \phi_Q(X)-T\psi_Q(X)^2
 =c_{Q,T}(X-T)F_{Q,T}(X)^2,
 \qquad \deg F_{Q,T}=\frac{Q^2-1}{2}.                  \tag{2.1}
\]

The roots of `F_{Q,T}` are the nontrivial points in the fibre `[Q]P=T`,
modulo `P -> -P`.  A union of two parity sheets is therefore represented by

\[
 A_{Q,T_1,T_2}=\mathbb Q[X]/(F_{Q,T_1}F_{Q,T_2}),
 \qquad \dim A_{Q,T_1,T_2}=Q^2-1.                      \tag{2.2}
\]

Let `n=Q^2-1`.  Reducing the `n` polynomials

\[
 P_K,P_{K+6},\ldots,P_{K+6(n-1)}
\]

modulo `F=F_{Q,T_1}F_{Q,T_2}` gives an `n` by `n` rational coefficient
matrix `C`.  The primitive-component evaluation determinant is nonzero if
and only if

\[
 \det C\ne0.                                             \tag{2.3}
\]

Equivalently, these residues form a basis of `A`.  The trace Gram
determinant is `disc(F) det(C)^2`, up to the explicit leading-coefficient
normalization.

## 3. Exact checks

For `Q=3`, each packet has degree `4`.  All three choices of two packets
were checked over `QQ` for `K=6` and `K=18`.  The six determinants are
nonzero; their decimal lengths are respectively

\[
 236,372,234,371,236,375.
\]

For `Q=5`, each packet has degree `12`.  Exact reduction modulo `101` gives

| sheets | `K=6` | `K=48` |
|---|---:|---:|
| `01` | 27 | 17 |
| `02` | 86 | 21 |
| `12` | 89 | 3 |

All entries are nonzero, so the corresponding rational determinants are
nonzero.  The unnormalized derivative determinants vanish modulo `103` and
`109`; they are nonzero again modulo `107` and `113`.  These modular zeros do
not prove nonunit Smith content: the checker drops the divided-power
factorials, so primes below the largest weight can divide row normalization
scalars.  The zero residues are retained only as raw checker output; the
saturated Hasse/divided-power Fitting lattice has not been computed.

## 4. Reproduction and remaining gap

Run:

```powershell
python ax-schanuel-route\check-primitive-eisenstein-division-rank.py
```

The script constructs the division polynomials and packet factors rather
than using stored coefficient lists.

The open problem is uniformity in `Q`.  In particular, the differential
operator in (1.1) does not preserve the ideal `(F)`, so the sparse sequence
cannot yet be treated as powers of a single endomorphism of the quotient
algebra.  The checks above prove only the stated finite levels and do not
control the Smith content at primes dividing the determinants.
