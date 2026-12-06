# The half Ferrers set is not successor closed and needs odd residues

Status: the three-channel tail does **not** satisfy Toeplitz successor
closure on the half indices alone.  Half diagonals are separated by two
filtration grades, whereas the unit factor `A(y)^(2b-1)` has a nonzero
coefficient in every positive depth, beginning with `(2b-1)y/2`.  The
first failure is `n=5,b=1`; its missing depth-one residue is the actual
shell direction `(q,d)=(42,5)` found in Note 1112.  Adding all intervening
odd depths gives the minimal successor closure, a complete depth prefix.

Note 1116 proves the resulting odd-residue injection in the unrestricted
triangle/radial packet in every order.  The residuals for different half
strings share one nested corrected-`Q` jet flag; they must not be counted as
separate independent families.  Passage to the actual finite-wall quotient
remains conditional on JNB/no-backflow and radial transport.

## 1. The actual half-grade index set

At page level `m=s-n`, the half component indexed by `b` lies on

\[
 \delta_b=d-q=1+2b-B-m.                       \tag{1}
\]

There are

\[
 h_n=\left\lceil{n\over2}\right\rceil,
 \qquad 0\le b<h_n                            \tag{2}
\]

half diagonals.  Fix `b` and put `N=2b`.  A Hermite lift of depth `r`
raises `d-q` by `r`.  It reaches a later half diagonal `b+j` exactly when

\[
 \delta_b+r=\delta_{b+j},
 \qquad r=2j.                                 \tag{3}
\]

Consequently the actual half-to-half Ferrers depth set is

\[
 \boxed{
 E_{n,b}=\{0,2,4,\ldots,2H\},
 \qquad H=h_n-1-b.}                           \tag{4}
\]

This definition comes from the actual shell diagonal formula (1), not
from a choice of RREF pivots.

## 2. Failure of Toeplitz successor closure

For `b>=1`, Note 1114 identifies the common unit Toeplitz factor on the
two positive-depth channels as

\[
 C_b(y)=A(y)^{N-1}=A(y)^{2b-1},
 \qquad A(y)={e^y-1\over y}.                  \tag{5}
\]

Its first terms are

\[
 C_b(y)=1+{2b-1\over2}y+O(y^2).               \tag{6}
\]

If `H>=1`, the depth-zero vector belongs to (4), but its successor at
depth one does not.  Since the coefficient in (6) is nonzero,

\[
 \boxed{C_b\,k[y^{E_{n,b}}]
 \not\subset k[y^{E_{n,b}}]\pmod {y^{2H+1}}.} \tag{7}
\]

The failure conditions are

\[
 b\ge1,qquad h_n-1-b\ge1.                    \tag{8}
\]

The smallest solution is

\[
 \boxed{n=5,qquad b=1,qquad E_{5,1}=\{0,2\}.}               \tag{9}
\]

This rules out removing `A^(N-1)` by operations internal to the naive
half Ferrers minor.

## 3. The exact boundary residual

Let a vector on the half indices be

\[
 U(y)=\sum_{j=0}^{H}u_jy^{2j}.                 \tag{10}
\]

Write

\[
 c_{r,k}=[y^k]A(y)^r={r!S(r+k,r)\over(r+k)!}. \tag{11}
\]

The part of `C_bU` missing from the half Ferrers set is the odd residual

\[
 \boxed{
 R_{n,b}(U;y)=
 \sum_{k=0}^{H-1}
 \left(\sum_{j=0}^{k}c_{2b-1,2(k-j)+1}u_j\right)y^{2k+1}.}  \tag{12}
\]

For the depth-zero anchor this reduces to the truncated odd part

\[
 R_{n,b}(1;y)=
 {C_b(y)-C_b(-y)\over2}pmod {y^{2H+1}},       \tag{13}
\]

whose first term is

\[
 {2b-1\over2}y.                               \tag{14}
\]

At the first failure `(n,b)=(5,1)`, equation (12) is simply

\[
 R_{5,1}(u_0+u_1y^2;y)={u_0\over2}y.          \tag{15}
\]

## 4. The first actual shell

For `s=n=5`, one has `B=41,m=0`.  The three proposed half grades are

\[
 \delta_0=-40,\qquad\delta_1=-38,
 \qquad\delta_2=-36.                          \tag{16}
\]

The actual eight-dimensional shell quotient has intrinsic filtered-grade
dimensions

\[
 \boxed{
 -40:1,\qquad -39:3,\qquad -38:3,\qquad -37:1.}               \tag{17}
\]

In particular the final direction occurs at the intervening odd grade
`-37`, not at the proposed next half grade `-36`.  A grade-compatible RREF
may choose it as

\[
 (q,d)=(42,5),\qquad d-q=-37.                 \tag{18}
\]

This is exactly the depth-one boundary residue predicted by (15), up to
the harmless normalization of its one-dimensional graded line.  It is
also the radial/cutoff direction independently found in Note 1112.

## 5. Minimal closure and the remaining lemma

The minimal successor closure of (4) through its finite top is

\[
 \boxed{
 \widehat E_{n,b}=\{0,1,2,\ldots,2H\}.}       \tag{19}
\]

On this complete prefix, multiplication by `C_b`, truncated modulo
`y^(2H+1)`, is upper unitriangular.  It therefore has determinant one and
can be removed.  The two-channel tail then becomes `1,A(y)`, whose
coefficient kernel is reciprocal factorial as in Notes 1105--1106.

What remains is not a determinant identity but an actual-shell statement:

> **Actual odd-residue completion `ORC(s,n)`.**  For every selected half
> string, the odd residual lines (12) map into the single shared nested
> corrected-`Q` flag in the retained triangle/radial packet, with the
> required prefix filtration, and survive modulo the old image.

The formal part of this statement is now proved in Note 1116 by the
coordinate `Qhat=Q-Q(x,0)`: each component is unitriangularly equivalent to
an appropriate prefix of `Qhat,Qhat^3,...`.  Actual survival is precisely
the outstanding JNB/no-backflow issue.  Once it holds, (19) permits the unit
Toeplitz removal and Note 1106 proves strict sign regularity.  Ignoring the
odd completion would repeat the deficient-chart error at distance five;
adding the dimensions separately would create a different error, first
forced by dimension at distance thirteen.

## 6. Verification

The exact combinatorial and rational audit is

```text
python tools/check-three-channel-successor-closure.py --max-n 20
```

To reconstruct the first actual modular shell and verify (17)--(18), run

```text
python tools/check-three-channel-successor-closure.py --max-n 8 --actual
```

The optional actual calculation uses the complete coefficient matrices
and takes substantially longer than the closed-form audit.
