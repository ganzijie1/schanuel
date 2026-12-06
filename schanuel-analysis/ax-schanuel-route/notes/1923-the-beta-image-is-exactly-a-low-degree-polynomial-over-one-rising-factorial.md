# Note 1923. The beta image is exactly a low-degree polynomial over one rising factorial

## 1. The divisibility condition is only a degree condition

Retain the notation of Note 1921 and put

\[
 \alpha=b+1=7N+1,\qquad M=n+q=52N,
 \qquad D(R)=(R+\alpha)_M.                            \tag{1.1}
\]

The partial-fraction form is

\[
 {P(R)\over D(R)}
 =\sum_{m=0}^{M-1}{y_m\over R+\alpha+m},             \tag{1.2}
\]

with

\[
 y_m={P(-\alpha-m)\over\prod_{j\ne m}(j-m)}.         \tag{1.3}
\]

The polynomial \(Y(s)=\sum y_ms^m\) is divisible by
\((1-s)^q\) if and only if

\[
 \sum_{m=0}^{M-1}y_m m^j=0,
 \qquad0\le j<q.                                     \tag{1.4}
\]

On the other hand, expanding (1.2) at infinity shows that (1.4) is
equivalent to

\[
 {P(R)\over D(R)}=O(R^{-q-1}).                       \tag{1.5}
\]

Since \(\deg D=M=n+q\), condition (1.5) is precisely

\[
 \boxed{\deg P<n=48N.}                               \tag{1.6}
\]

Thus the residue divisibility in Note 1921 is not an additional
constraint after passage to \(P\): it is exactly the degree cutoff.

## 2. Complete scalar parametrization of the Jacobi image

The beta matrix image is therefore

\[
 \boxed{
 \operatorname {im}H
 =\left\{
 c=(c_0,\ldots,c_L):
 c_r={P(r)\over(r+7N+1)_{52N}},\quad\deg P<48N
 \right\}.}                                          \tag{2.1}
\]

Both sides have dimension \(48N\), and the residue construction (1.3)
recovers \(Y=(1-s)^{4N}X\) and hence \(X\) uniquely.

Combining (2.1) with Note 1920, the leading determinant vanishes if and
only if a nonzero polynomial \(P\), \(\deg P<48N\), makes

\[
 Q_P(t)=\sum_{r=0}^{59N}{P(r)t^r\over(r+7N+1)_{52N}} \tag{2.2}
\]

satisfy the two endpoint-orthogonality packets of Note 1921.

## 3. The universal recurrence has order \(48N\)

Equation (2.1) gives the exact recurrence

\[
 \boxed{
 \Delta^{48N}\bigl(D(r)c_r\bigr)=0.}                 \tag{3.1}
\]

This order cannot be replaced by a universal fixed bandwidth.  Suppose,
for some \(w<48N\), that

\[
 \sum_{j=0}^wA_j(r)c_{r+j}=0                         \tag{3.2}
\]

holds for every \(P\) of degree below \(48N\).  At any fixed admissible
\(r\), polynomial interpolation makes

\[
 \bigl(P(r),P(r+1),\ldots,P(r+w)\bigr)
\]

arbitrary.  Since no \(D(r+j)\) vanishes, (3.2) forces every
\(A_j(r)=0\).  Thus no nontrivial scalar recurrence of bandwidth
independent of \(N\) can describe the whole beta image.

## 4. Why the endpoint second-order recurrence does not close

For either endpoint moment sequence, away from the single \(\mu_B\)
boundary at index zero,

\[
 M_{v+1}=vM_{v-1}-(v+h)M_v.                          \tag{4.1}
\]

Define the convolution hierarchy

\[
 S_{a,j}=\sum_{r=0}^Lr^jc_rM_{a+r}.                  \tag{4.2}
\]

Then (4.1) gives the exact lift

\[
 \boxed{
 S_{a+1,j}
 =aS_{a-1,j}-(a+h)S_{a,j}
 +S_{a-1,j+1}-S_{a,j+1}.}                            \tag{4.3}
\]

The second-order moment recurrence continually creates the next
\(r\)-moment; it does not close on \(S_{a,0}\).  Together with the
minimality argument above, this rules out a fixed-bandwidth shortcut.

The viable elimination must instead split the system:

1. Gosper-factor the high \(4N\)-row factorial block, where the rising
   factorial in \(D\) cancels;
2. retain the low \(40N\)-row block as a nested Cauchy/Nikishin
   resultant;
3. couple the two through the linear top-face residue of Note 1922.

Run

    python tools/check-note1923-low-degree-over-rising-factorial.py

