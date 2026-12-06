# Note 1834. Affine Bockstein is a valuated factorial-jet matroid problem

## 1. Exact reformulation

Keep the notation of Note 1833.  Index the (D^2) mixed columns by
(s=(i,j)), and write

\[
 A=CW,\qquad W_{ss}=w_s=i!j!,                     \tag{1.1}
\]

where (A) is the raw (T\times D^2) jet matrix and (C) is the
factorially normalized integer matrix.  For a (T)-element column set
(S),

\[
 v_p(\det A_S)
 =v_p(\det C_S)+\sum_{s\in S}v_p(w_s).             \tag{1.2}
\]

Let (Delta_T(A)) denote the gcd of the full-row minors.  Since the
(p)-adic valuation of a gcd is the minimum valuation of its nonzero
terms, (1.2) gives

\[
 v_p(\Delta_T(A))
 =\min_{|S|=T}
 \left(v_p(\det C_S)+\sum_{s\in S}v_p(i_s!j_s!)\right).
\tag{1.3}
\]

Thus the determinantal divisor is the minimum basis weight of a valuated
matroid: the factorial diagonal supplies an explicit additive weight,
while the normalized Stirling minor supplies the residual valuation.

## 2. Adding the inverse target

Let (b=j_T((1-U)^{-1})).  The order of its class in the cokernel of
(A) is

\[
 c(d,T)={\Delta_T(A)\over\Delta_T([A\mid b])}.      \tag{2.1}
\]

Consequently

\[
 v_p(c(d,T))=
 v_p(\Delta_T(A))-v_p(\Delta_T([A\mid b])).        \tag{2.2}
\]

The second term is the minimum basis weight after adjoining one target
element.  Therefore (p)-primary affine saturation is exactly the
assertion that the target does not lower the minimum valuated-basis
weight.  A Bockstein failure is a strict improvement obtained by a basis
exchange with the target.

This formulation is equivalent to Smith theory but better adapted to the
existing determinant work: it identifies the precise strengthened
statement that a Ferrers argument would have to prove.

## 3. What rational nonvanishing does and does not prove

If a Ferrers column set (S) satisfies (det C_S\ne0), it is a basis of
the rational jet matroid.  That establishes rank and is the input needed
for Hermite interpolation.  It does **not** determine
(v_p(det C_S)), and hence does not show that (S) realizes the minimum
in (1.3).

A sufficient local theorem would have two parts.

1. Construct a Ferrers set (S_p) whose factorial weight is minimal, or
   within a controlled boundary correction, among rational bases.
2. Prove that the normalized determinant (det C_{S_p}) is a (p)-adic
   unit, and that replacing a column by (b) cannot lower the resulting
   total weight.

The first part is combinatorial optimization on the Ferrers shape.  The
second is a genuinely integral strengthening of sign/nonvanishing.  This
is where a multi-level theta lift can enter: successive lifts should
certify the unit pivot after every repeated-weight block instead of only
showing a nonzero determinant over (mathbf Q).

## 4. Relation with the factorial-depth criterion

Note 1833 proves

\[
 b-j_T(1+U+\cdots+U^d)\in(d+1)!\mathbf Z^T.        \tag{4.1}
\]

In the valuated-matroid language, (4.1) supplies an explicit target
exchange whose error starts at factorial depth.  The largest-Smith-
exponent criterion of Note 1833 is obtained by bounding the whole
cokernel.  Equations (1.3) and (2.2) are sharper: they ask only whether
the particular target element lowers the minimum basis weight.  This
explains why the coarse largest-exponent test can fail at (p=2) while
the target remains saturated.

## 5. Exact small audit

For (d=2), all (T\le9), and

\[
 p\in\{2,3,5,73,5807\},
\]

the checker enumerates every full-row minor.  It verifies (1.2)--(1.3)
from the raw and normalized matrices independently.  For (T<9), adding
the target never lowers the minimum.  At (T=9), it lowers it by one
exactly for (p=73,5807), reproducing

\[
 c(2,9)=73\cdot5807=423911.                         \tag{5.1}
\]

Run

```text
python tools/check-valuated-factorial-jet-matroid.py
```

The finite enumeration audits the exact reformulation; the identities
(1.2), (1.3), and (2.2) hold in every degree.

## 6. New proof target

The saturation problem in the mesoscopic window is now the following
integral Ferrers statement:

> For every relevant prime (p), find a minimum-weight normalized
> Ferrers basis of the mixed jet matroid and prove that adjoining the
> inverse target does not improve its (p)-adic basis valuation.

This target is narrower than a full Smith decomposition and stronger than
rational determinant nonvanishing.  It connects the all-depth Ferrers
sign theorem to the exact Bockstein obstruction without identifying the
two claims.
