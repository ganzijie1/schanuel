# The top spill has a genuine half residue

Status: the proposed shell-restricted closure

\[
 \operatorname {row}(S_xZ)\subset
 \operatorname {row}(E_TZ)
\]

is false.  The first nontrivial counterexample is the audited shell
`s=n=3`: its half relation contains `(J,6)`, although the triangular top
window ends at `n+2=5`.  This is not unwanted backflow; it is the genuine
half endpoint which must remain after quotienting the triangle.  Actual
matrix calculations through `s=3` show that the smaller correct finite
condition is full relative rank of the half image modulo the triangle.
That condition is verified on these pages but is exactly the finite form
of `WI`; the calculation does not prove it for all shells.

## 1. Actual shell splitting

At level `m=s-n`, let `K_n` be the residual boundary-relation shell after
the lower rectangle has been eliminated.  In the Ferrers chart of Note
1091 its coordinates are ordered as

\[
 T_{n,j}=(J-j,n+2-j),\quad0\le j<n,            \tag{1}
\]

followed by

\[
 H_{n,b}=(J-(n-1)-b,2+b),
 \quad0\le b<\lceil n/2\rceil.                \tag{2}
\]

Whenever this Ferrers coordinate minor is invertible, normalize it to the
identity and lift every boundary relation from level `m` to level `m+1`.
Write the resulting actual source-coordinate image as

\[
 \mathcal I_n=egin{pmatrix}E_T\\E_H\end{pmatrix},            \tag{3}
\]

where `E_T` consists of the first `n` rows and `E_H` of the last
`h_n=ceil(n/2)` rows.  This construction includes the old-lower correction;
it is not a test of labels alone.

The auditable small rank condition is

\[
 \boxed{
 \operatorname {rank}\begin{pmatrix}E_T\\E_H\end{pmatrix}
 -\operatorname {rank}(E_T)=h_n.}              \tag{4}
\]

It is strictly weaker and more appropriate than demanding that the top
spill lie in `row(E_T)`: (4) requires every half direction to survive
modulo the triangle.

## 2. The `n=3` counterexample to top-face absorption

For `s=n=3`, the second half relation is exactly

\[
 e_{J-3,3}-3e_{J-1,5}-2e_{J,6}.               \tag{5}
\]

The triangular current pivot is

\[
 T_{3,0}=(J,5).                                \tag{6}
\]

Thus the half relation has current deficit

\[
 6=n+3>n+2,                                    \tag{7}
\]

and cannot be absorbed by the triangular top coordinate `(J,5)`.  In the
endpoint kernel, the term `(J-1,5)` contributes through the `x` band to
`(J,6)`.  Hence (7) directly contradicts the proposed assertion that the
shell-`n` top spill is supported only at `d<=n+2`.

The point `(J,6)` is the endpoint of the `a=0,b=1` quadratic component of
Note 1091.  Removing it would remove a half generator, so a zero-residue
closure lemma cannot lead to the desired factorial half determinant.

## 3. Exact finite results

The actual normalized calculations give:

\[
\begin{array}{c|c|c|c|c}
s&n&\operatorname {rank}E_T&
\operatorname {rank}(E_T,E_H)-\operatorname {rank}E_T&
\text{half current deficits}\\ \hline
2&2&2&1&\varnothing\\
2&1&1&1&\{2\}\\
3&3&3&2&\{6\}\\
3&2&2&1&\varnothing\\
3&1&1&1&\{2\}.
\end{array}                                                       \tag{8}
\]

Thus (4) holds in every nonexceptional audited shell through `s=3`.
For `n=3`, one of the two half rows is supported entirely on old boundary
labels before lifting, while the other reaches the new top coordinate six.
Top-face rank alone therefore does not see the whole half block.

## 4. The smaller condition and its limitation

Let `P` be the actual old-lower matrix and `Z` a basis of its right kernel.
If triangle and half rows are constructed before the lower correction, the
basis-independent form of (4) is

\[
 \boxed{
 \operatorname {rank}\begin{pmatrix}E_TZ\\E_HZ\end{pmatrix}
 -\operatorname {rank}(E_TZ)=h_n.}             \tag{9}
\]

This is the smallest useful rank target found here.  It does not ask that
all Pascal `x` spill vanish.  It asks that, after triangle elimination, the
remaining spill has exactly the required half-staircase rank.

Condition (9) is still only a rank statement.  To invoke Note 1106 one
must identify the quotient matrix in (9), after ordered row and column
operations, with

\[
 \left({1\over(r_i+c_j)!}\right)_{0\le i,j<h_n}.               \tag{10}
\]

The strict sign-regularity theorem then proves its determinant nonzero.
The small computations verify (9), but deriving (10) for all `n` remains
the noncircular content of `WI/AWT`.

## 5. Why the calculation is not an all-shell proof

The Ferrers chart is normalized only after computing the genuine residual
kernel.  Its invertibility in a finite page already certifies the desired
shell separation on that page.  Reusing this normalization as a symbolic
all-`n` argument would assume the conclusion.

In particular:

* label support proves neither (4) nor (9);
* the top-face support bound is false by (5)--(7);
* finite full rank of the normalized image verifies `WI(s,n)` for that
  page, but gives no recurrence proving the next page;
* the missing step is an explicit all-shell reduction of the quotient in
  (9) to the factorial kernel (10).

## 6. Verification

Run

```text
python tools/check-shell-restricted-top-face.py 2 3
```

The checker rebuilds the actual page matrices, eliminates the lower
rectangle, normalizes the Ferrers shell coordinates, lifts the relations
to the next level, and verifies (4).  It also reports the actual current
deficit support and requires the `n=3` counterexample to the `d<=n+2`
claim.  Page four is substantially more expensive and is not used as an
all-parameter surrogate.
