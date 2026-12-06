# The staircase-restricted ray block is a Hilbert moment map

Status: an exact definition and factorization of the Note 1037 Schur block
after restriction to the explicit staircase, plus characteristic-zero and
two-prime finite ranks through `L=5`.  The restriction is dramatically
smaller than the generic boundary, but the data already refute both the
quadratic and cubic low-degree rank extrapolations.  This note does **not**
prove an all-`L` rank formula or the central minor.

## 1. The restriction that is actually being computed

Fix a `Z` ray `k=q-n`.  Let its central radial interval be

```text
J_k={a_k,...,a_k+m_k-1}.
```

Write `P_k` for restriction of an **unmultiplied source coefficient array**
to the exterior prefix `(q,q-k)`, `0<=q<a_k`.  With the Schur block of Note
1037, define

```text
R_Z^Lambda = (direct sum_k S_(m_k,a_k)) P_Z | <Lambda_L>,
P_Z         = direct sum_k P_k.                         (1.1)
```

This definition is important.  Formula (1.1) is not the central restriction
of the whole source column, and it is not obtained by first multiplying the
whole column by `exp(tz)` and then retaining the central band.  The prefix is
extracted first; `S=T^(-1)B` records exactly the part of the central output
caused by that exterior prefix.  The reflected map `R_W^Lambda` uses the rays
`q+n`.

The closed Schur entry is

```text
S_(r,q)=(-1)^r/[r! (a-q-1)! (a-q+r)],
0<=q<a, 0<=r<m.                                      (1.2)
```

It follows either from binomial cancellation in `T^(-1)B` or directly from
the reciprocal-factorial formulas of Note 1037.  The first `min(a,m)` rows
form a row basis, so the checker uses exactly those rows.  This removes
generic redundancy without changing the restricted image.

## 2. Ray decomposition of one staircase column

For a column `c=(i,j,u,v)` put

```text
e=i-j,       s=i+j.
```

In

```text
y^e (1+t)^s exp(tuy) exp(tv/y),                       (2.1)
```

choose powers `h,p,w` from the last three factors.  Then

```text
q=h+p+w,       n=e+p-w,       k=q-n=h+2w-e.           (2.2)
```

Thus on a fixed `Z` ray, `w=(k+e-h)/2` is determined by `h`, while `p`
remains the index of a shifted exponential sequence.  If

```text
b=h+w,        A=a-b>0,
```

then the contribution of this summand to Schur row `r` is

```text
binom(s,h) v^w/w! H_(a,r,b)(u),                       (2.3)

H_(a,r,b)(u)
 = sum_(p=0)^(A-1) S_(r,b+p) u^p/p!.
```

Only `h` for which `w` is a nonnegative integer and `A>0` occur.  Equations
(2.2)--(2.3) avoid forming the entire coefficient array and make the source
restriction unambiguous.

## 3. Exact Hilbert--Vandermonde factorization

The finite sum in (2.3) has the integral form

```text
H_(a,r,b)(u)
 = (-1)^r/[r!(A-1)!] integral_0^1 x^r(x+u)^(A-1) dx. (3.1)
```

Indeed, expanding `(x+u)^(A-1)` and integrating gives

```text
H_(a,r,b)(u)
 = (-1)^r/[r!(A-1)!]
   sum_(d=0)^(A-1) binom(A-1,d)u^(A-1-d)/(r+d+1),     (3.2)
```

which equals (2.3) after putting `d=A-p-1` and using (1.2).

For each ray and source column define the polynomial

```text
P_(k,c)(x)
 = sum_h binom(s,h) v^w/w!
         (x+u)^(a-h-w-1)/(a-h-w-1)!,                 (3.3)
```

with the same admissibility conditions as above.  Then

```text
[R_Z^Lambda]_(k,r;c)
 = (-1)^r/r! integral_0^1 x^r P_(k,c)(x) dx.         (3.4)
```

Consequently every restricted ray block factors exactly as

```text
source columns
  -- shifted-binomial coefficient map --> polynomials in x
  -- Hilbert moment matrix --> Schur rows.             (3.5)
```

The second factor has entries `1/(r+d+1)`, hence is a Cauchy/Hilbert matrix.
The first factor consists of binomial translates in the node `u`, multiplied
by the node powers `v^w`; it is a finite sum of Vandermonde/Khatri--Rao
pieces.  This is the useful small-boundary interface absent from the generic
coefficient model.  A uniform right inverse would follow from identifying a
uniform polynomial subspace in (3.3) on which the Hilbert minors and the
transverse `Z/W` gluing are simultaneously controlled.  That identification
is still open.

## 4. Finite rank data

The exact staircase of Note 1027 gives the following one-sided ranks.

| `L` | generic `Z` rank | `rank R_Z^Lambda` | uncompressed prefix rank | Schur kernel on prefix image | sum of individual ray ranks |
|---:|---:|---:|---:|---:|---:|
| 1 | 8    | 2   | 2  | 0 | 2 |
| 2 | 84   | 11  | 11 | 0 | 17 |
| 3 | 325  | 32  | 33 | 1 | 52 |
| 4 | 890  | 69  | 70 | 1 | 120 |
| 5 | 1904 | 127 | not computed | not computed | not computed |

The ranks for `L=1,2` were computed over `QQ`; all displayed restricted
ranks through `L=5` agree modulo `1000003` and `1000033`.  Reflection under
`(i,j,u,v,n)<->(j,i,v,u,-n)` proves equality of the `Z` and `W` ranks because
`Lambda_L` is invariant under that swap; the checker also audits it directly
through `L=4`.

The last column in the table is **not** supposed to equal the global rank.
Every ray block has the same source domain `<Lambda_L>`.  Its row functionals
may be independent inside that ray and still satisfy relations with row
functionals on other rays.  Therefore

```text
rank(stack_k R_k) <= sum_k rank(R_k),                 (4.1)
```

and the strict inequalities `11<17`, `32<52`, `69<120` measure genuine
cross-ray dependencies, not a bookkeeping error.

Further finite decompositions show:

* fixing `u=0` already gives the full global rank for `L=1,2,3,4`;
* fixing any nonzero `v` gives ranks `2,4,10,14` for `L=1,2,3,4`;
* cumulative total-degree shells first reach full rank at degrees
  `2,6,9,13`, respectively.

These are clues about a smaller chart for (3.5), but no uniform conclusion is
drawn from them.  In particular, `2,11,32` falsely predicts `65` from the
quadratic interpolant, while the actual `L=4` rank is `69`; the cubic through
`2,11,32,69` predicts `126`, while the actual `L=5` rank is `127`.  There is
currently no justified closed rank formula.

## 5. Verification

Run the detailed audit through `L=4`:

```text
python tools/check-restricted-raywise-schur-staircase.py 1 2 3 4
```

and the larger two-prime rank audit:

```text
python tools/check-restricted-raywise-schur-staircase.py 5 --light
```

The checker verifies the convolution formula against the Hilbert-moment
formula on a finite grid, checks characteristic-zero ranks in the first two
degrees, compares two unrelated primes, audits reflection, and reports the
node, total-degree, and ray decompositions.  The algebraic identities
(1.2), (2.2)--(2.3), and (3.1)--(3.5) are uniform proofs; the rank table is
explicitly finite evidence.
