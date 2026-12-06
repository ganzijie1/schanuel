# Note 2207. Complete digit blocks reduce to a small beta pencil

## 1. The carry pencil

Fix an odd prime (p), a power (q=p^e), and the digit sequence

\[
 f_{aq+b}=A_bB_a,\qquad 0\le b<q.                  \tag{1.1}
\]

For residues (0\le r,s<q), put

\[
 L_{rs}=\begin{cases}A_{1+r+s},&1+r+s<q,\\0,&1+r+s\ge q,
 \end{cases}
\]

and

\[
 U_{rs}=\begin{cases}0,&1+r+s<q,\\A_{1+r+s-q},&1+r+s\ge q.
 \end{cases}                                       \tag{1.2}
\]

The matrix (U) is anti-triangular with anti-diagonal (A_0=1), so it
is invertible over every (mathbf F_p).  If rows and columns are grouped
in complete blocks of (q) consecutive indices, the block with quotient
index (a) is exactly

\[
 K_a=B_aL+B_{a+1}U
    =U(B_aT+B_{a+1}I),\qquad T=U^{-1}L.             \tag{1.3}
\]

Thus every large (q\times q) carry block is obtained by substituting
one matrix (T) into the scalar beta pencil

\[
 b_a(t)=B_at+B_{a+1}.                               \tag{1.4}
\]

This substitution is legitimate because all entries are polynomials in
the same matrix (T) and hence commute.

## 2. Full block rows

For (h\ge1), form the (h\times2h) polynomial matrix

\[
 \mathcal B_h(t)=
 (B_{u+v}t+B_{u+v+1})_{
  0\le u<h,\ 0\le v<2h}.                           \tag{2.1}

If its maximal minors generate the unit ideal in (mathbf F_p[t]), it
has a polynomial right inverse.  Substitution (t=T), followed by the
invertible (U)-factors in (1.3), proves full row rank for the original
(hq\times2hq) digit Hankel matrix.

For (h=1), the first entry is (B_1=-2).  For (h=2,3), exact
resultant certificates over the primitive integral maximal minors give

\[
 \gcd_{F\ne G}|\operatorname{Res}(F,G)|=
 \begin{cases}
 2,&h=2,\\
 1,&h=3.
 \end{cases}                                       \tag{2.2}

Consequently no odd prime can make all maximal minors have a common
root.  The beta denominators occurring for (h=2) involve only primes
at most (5), while a stable (m=2q) layer has (p\ge7).  For (h=3)
the denominators involve only primes at most (7), while stability has
(p\ge11).  Hence denominator reduction is legal in every application.

We obtain the unconditional all-order statement

\[
 \boxed{
 \operatorname{rank}_{\mathbf F_p}
 (f_{1+i+j})_{0\le i<hq,\ 0\le j<2hq}=hq
 \quad(h=1,2,3).}                                  \tag{2.3}
\]

## 3. Effect on the ODBS remainder

Note 2206 reduced stable layers to
(lfloor m/q\rfloor\le3).  Equation (2.3) closes the three complete
endpoints

\[
 m=q,\qquad m=2q,\qquad m=3q.                      \tag{3.1}

The remaining stable cases are therefore only the partial boundary
blocks

\[
 hq<m<(h+1)q,\qquad h=1,2,3.                       \tag{3.2}

They cannot be inferred merely by deleting rows from (2.3), because the
available column endpoint also moves with (m).  Finite scans show that
one redundant column already suffices throughout (3.2) in the tested
range, but an all-order boundary-block Schur-complement lemma is still
needed.  The other remainder is unchanged: the (p=5,7) crossing states
from Note 2206.

Thus (1.3) removes the unbounded complete-block part of the low-quotient
problem and identifies the exact finite matrix pencil that the boundary
proof must extend.

## 4. Verification

Run

```text
python tools/check-note2207-complete-beta-block-pencil.py
```

The checker verifies the carry factorization for several prime powers,
computes every maximal minor for (h=2,3), proves the resultant gcds in
(2.2), and audits (2.3) independently in finite fields.

