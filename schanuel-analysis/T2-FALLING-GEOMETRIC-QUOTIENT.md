# Falling endpoint coordinates and translated geometric Vandermonde blocks

Date: 2026-11-25

## 1. Scope and status

This note proves the metric and sign properties of the two coefficient
blocks which occur when spectral color vectors are expanded in the falling
endpoint basis.  It also states precisely what is still required before
these blocks can be used as a proof of the full signed boundary Schur
estimate.

The coefficient-block theorems below are exact for every `B>=2`.  The last
quotient-intertwining lemma in Section 7 is not yet proved uniformly.  Thus
this note supplies the missing stable local tool, but does not by itself
prove the full endpoint minor or the Schanuel conjecture.

## 2. Exact coefficient blocks

For `x=2^m` and colors `0<=j<=B`, Newton's identity gives

```text
 x^j = sum_(d=0)^B (j)_d (x-1)^d/d!.                 (1)
```

Equivalently, if

```text
 E_B[j,d]=(j)_d,
 V_B[j,m]=2^(jm),
 P_B[m,d]=(2^m-1)^d/d!,
```

then the complete matrices satisfy

```text
 V_B=E_B P_B^T.                                      (2)
```

The two selected coefficient blocks from the four endpoint channels are

```text
 F_B[i,d]=(2^(i+1)-1)^d/d!,
      0<=i<=B-2, 1<=d<=B-1,                          (3)

 G_B[i,d]=(2^(B+1+i)-1)^d/d!,
      0<=i,d<=B-1.                                   (4)
```

The four-layer coefficient presentation is therefore

```text
 P_B^(4)=diag(F_B,F_B,G_B,G_B),                       (5)
```

before imposing the six quotient relations.  The two copies correspond to
the two multiplier degrees `a=0,1`.

## 3. Classification and determinant

Both blocks are consecutive-degree generalized Vandermonde collocation
matrices at positive increasing nodes.  More specifically, their nodes are

```text
 t_i=A 2^i-1.                                        (6)
```

After the translation `u=t+1`, they become exact geometric (`q=2`)
Vandermonde matrices.  The translation in the divided-power monomial basis
is the upper-triangular exponential Pascal matrix

```text
 T[r,d]=(-1)^(d-r)/(d-r)!,  r<=d,                    (7)
```

so these blocks are best described as **translated geometric Vandermonde
collocation matrices**, or equivalently a geometric Vandermonde followed
by an exponential Pascal factor.  They are not ordinary beta or Bernstein
collocation matrices.

For nodes `t_0<...<t_(n-1)`, consecutive degrees `0,...,n-1` give

```text
 det(t_i^d/d!)=
   prod_(r<s)(t_s-t_r) / prod_(d=0)^(n-1)d!.         (8)
```

For degrees `1,...,n`, multiply (8) by
`prod_i t_i / prod_(d=1)^n d!` with the evident cancellation.  Hence both
`F_B` and `G_B` are nonsingular over the rationals.

## 4. Closed Neville pivots and signs

Index rows and Neville columns from zero.  For degrees `0,...,n-1`, the
solid-minor formula gives the Neville pivot

```text
 p_(i,j)=prod_(k=i-j)^(i-1)(t_i-t_k)/j!,
        0<=j<=i<n.                                   (9)
```

For degrees `1,...,n`, it gives

```text
 p^+_(i,j)=t_i prod_(k=i-j)^(i-1)(t_i-t_k)/(j+1)!.
                                                            (10)
```

Indeed, each pivot is the ratio of the solid minor on rows
`i-j,...,i` and columns `0,...,j` to the preceding solid minor.  The
Vandermonde determinant formula cancels all other factors and yields
(9)--(10).  Consequently every pivot and every Neville multiplier is
positive.  Applying the same argument to the transpose proves strict total
positivity.  The inverse matrices therefore have the strict checkerboard
sign rule

```text
 (-1)^(i+j)(F_B^(-1))[i,j]>0,
 (-1)^(i+j)(G_B^(-1))[i,j]>0.                        (11)
```

This explains all signs observed by the exact scan; they are not a
finite-size coincidence.

## 5. Uniform inverse estimate

Let `u_i=A2^i` and let `L_i(u)` be the Lagrange cardinal polynomial at
these nodes.  Its constant term has magnitude

```text
 |L_i(0)| =
 [prod_(k=1)^i (2^k-1)^(-1)]
 [prod_(k=1)^(n-1-i) (1-2^(-k))^(-1)].              (12)
```

Define the finite universal constant

```text
 C_2=prod_(k>=1)(1-2^(-k))^(-1),
 S_2=sum_(i>=0) [prod_(k=1)^i(2^k-1)]^(-1),
 W_2=C_2 S_2 < 8.26.                                 (13)
```

The decimal bound is certified without assuming numerical convergence.
After truncation at `N`, use

```text
 sum_(k>N)-log(1-2^(-k))
 <=2^(-N)/(1-2^(-(N+1)))
```

for the product tail, and bound the series tail geometrically by ratio
`1/(2^(N+1)-1)`.  Already `N=10` gives `W_2<8.255991`.

The coefficient of `u^r` in `L_i` is `L_i(0)` times, up to sign, the
`r`-th elementary symmetric polynomial in the reciprocal nodes other than
`u_i`.  Since

```text
 r! e_r(u_0^(-1),...,u_(n-1)^(-1))
 <= (sum_i u_i^(-1))^r
 <= [A(1-2^(-1))]^(-r) <=1                           (14)
```

whenever `A>=2`, (12)--(14) prove that the inverse of the geometric
divided-power collocation matrix has infinity norm at most `W_2`.

In (7), both `T` and `T^(-1)` have infinity norm at most
`sum_(k>=0)1/k!=e`.  Hence a translated block with degrees
`0,...,n-1` satisfies

```text
 ||G_B^(-1)||_infinity <= e W_2 < 22.45.              (15)
```

For the positive-degree block, let `P` denote the translated block with
degrees `0,...,B-2`.  Then

```text
 F_B=diag(t_i) P diag(1,1/2,...,1/(B-1)).             (16)
```

Here `min_i t_i=1`, so

```text
 ||F_B^(-1)||_infinity <= (B-1)eW_2.                 (17)
```

The estimate is intentionally coarse; exact values through `B=12` suggest
a uniform bound below four.  The proved linear estimate is already enough:

```text
 log ||(P_B^(4))^(-1)|| = O(log(B+1)).                (18)
```

## 6. Falling-basis cost and the correct metric

The falling evaluation matrix is a factorially scaled Pascal matrix:

```text
 E_B[j,d]=d! binom(j,d).                              (19)
```

Its inverse is explicit:

```text
 E_B^(-1)[d,j]=(-1)^(d-j) binom(d,j)/d!,  j<=d.      (20)
```

Therefore

```text
 ||E_B^(-1)||_infinity=max_(0<=d<=B) 2^d/d! <=2.     (21)
```

Equation (21) is the one-way cost for extracting falling quotient
coordinates from color values.  More precisely, the column sums of (20)
are at most `e`, so

```text
 ||E_B^(-1)||_2 <= sqrt(2e).                          (22)
```

In the reverse direction the raw Euclidean synthesis is not uniformly
cheap.  Its maximum row sum satisfies

```text
 ||E_B||_infinity
 <=sum_(d=0)^B B!/(B-d)! < e B!,                    (23)
```

and therefore has logarithmic cost `O(B log(B+1))`.  This includes both the
factorial and binomial growth; merely replacing `(j)_d` by `binom(j,d)`
does not make the unweighted change of basis cheap.

The T2-compatible formulation uses the weighted quotient norm in which the
falling synthesis columns carry their actual Euclidean column weights.
Equivalently, those weights are included in the permitted column
normalization before the endpoint Schur inverse is measured.  In this
metric extraction costs (21)--(22), the exponential Pascal translation
costs at most `e`, and (15)--(17) cost at most a polynomial in `B`.  The
endpoint inverse interface therefore contributes `O(log(B+1))`; comparison
back to the completely unweighted source metric costs the explicit
`O(B log(B+1))` from (23), which is still absorbed by the global
`B^2 log B` allowance.  No bidirectional `O(log B)` Euclidean basis-change
claim is made.

## 7. Assembly into the signed boundary Schur problem

Let `C_w` be the endpoint map of window `w`, followed by the quotient by
the bulk image and by deletion of the fixed six Ferrers rows.  From (2),
the *complete* source spaces obey the exact intertwining identity

```text
 C_w V_w=C_w E_B P_w^T.                              (24)
```

The symbolic chain is

```text
 full spectral colors  --P_w^T-->  full falling colors
          | C_w                         | C_w E_B
          v                             v
 coker(M_bulk) after the six-row Ferrers deletion.

 selected spectral modes --?--> selected degrees (3)--(4)
          |                           |
          +----------- coker --------+
```

The upper square commutes by the binomial theorem.  The question mark in
the lower square is exactly the descent through the omitted `d=0,B`
directions; it is not supplied by the upper square.

To turn (5), (15)--(18) into a proof for the signed boundary Schur matrix,
one still needs the following uniform statement.

**Quotient-intertwining lemma.**  The six omitted falling directions have
relations in `coker(M_bulk)` which make (24) descend to the selected
degrees in (3)--(4), and in these selected coordinates the two multiplier
layers remain a direct sum.  Moreover the two fixed signed local boundary
states `(20,-10)` act through bounded matrices before and after
`P_B^(4)`, with bounded inverses in the weighted quotient metric.

If this lemma holds, the signed boundary Schur presentation has the form

```text
 S_B = L_B [bounded fixed signed local map]
             P_B^(4) R_B,                            (25)
```

or the corresponding Schur complement of this product, where
`L_B^(+-1),R_B^(+-1)` have polynomial norm.  Equations (15)--(21) then give

```text
 log ||S_B^(-1)||=O(log(B+1)).                        (26)
```

Combined with the already established finite-jet, bulk, and spectral
budgets, (24) yields the targeted global form

```text
 O(A log A + A log B + B^2 log B + L^2).             (27)
```

The bounded-grid rank identities `B-1,B-1,B,B` verify the dimension part of
the quotient-intertwining lemma for `B<=12`, but do not prove its uniform
matrix identity or its metric bounds.  This is now the unique endpoint
assembly gap.  In particular, strict total positivity of the coefficient
submatrices alone must not be substituted for (25).

This gap is logically equivalent to the earlier fixed-six-row determinant
gate, not an independent lemma already supplied by the bulk formula.  If
the quotient-intertwining lemma holds, the selected falling classes are a
basis of the required bulk cokernel image; adjoining their representatives
to the bulk and deleting the six Ferrers rows gives the nonsingular square
minor of `T2-A3-ENDPOINT-COMPATIBILITY.md`.  Conversely, nonsingularity of
that minor supplies the quotient coordinates and the direct-sum assertion
(though a separate balanced elimination is still needed for metric bounds).
Thus an attempted proof which chooses these quotient coordinates by
inverting that same minor is circular.

The local signed part itself has no growing metric cost.  With

```text
 H_0=[1 3 3; 2 7 8; 1 4 6],
 H_0^(-1)=[10 -6 3; -4 3 -2; 1 -1 1],
 J=diag(20,-10),                                     (28)
```

one has

```text
 ||H_0||_2 <=sqrt(189),
 ||H_0^(-1)||_2 <=sqrt(177),
 ||J||_2=20,  ||J^(-1)||_2=1/10.                    (29)
```

The fourth-column coordinate vector `(20,-10,4)` has Euclidean norm
`sqrt(516)`, and the actual-minus-reference signed input `(20,-10,0)` has
norm `sqrt(500)`.  Direct sums of these fixed maps over modes retain the
same operator norms in the weighted Hilbert sum.  Hence the signed states
cannot be the source of a `B`-dependent loss; the only unresolved issue is
their coherent placement around the global quotient map.

## 8. Reproducible audit

`computations/t2_falling_quotient_kernel.py` checks over exact rationals:

1. determinant formulas (8);
2. every Neville pivot formula (9)--(10);
3. checkerboard inverse signs (11);
4. the falling inverse formula (20) and bound (21);
5. the affine recurrence for the second window;
6. exact inverse norms and balanced numerical condition diagnostics.

For the second window, increasing `B` sends an old node `t` to `2t+1`.
Consequently its leading block satisfies the exact recurrence

```text
 G_(B+1)[leading]=G_B T_B,
 T_B[r,d]=2^r/(d-r)!,  r<=d.                         (30)
```

This is the stable bordering law which was invisible in the raw CUR basis.
