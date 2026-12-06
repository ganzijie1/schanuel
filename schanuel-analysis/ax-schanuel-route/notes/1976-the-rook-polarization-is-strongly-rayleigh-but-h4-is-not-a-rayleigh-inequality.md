# Note 1976. The rook polarization is strongly Rayleigh, but H4 is not a Rayleigh inequality

## 1. Exact decorated-matching representation

For integral (x\ge n), let
\[
 r_k(n,x)=\binom nk\binom xk k!
\]
be the number of (k)-matchings of (K_{n,x}), equivalently the (k)-th
rook number of the full (n\times x) board.  Since
(x^{\underline k}=k!\binom xk),
\[
 F_x(-z)=\sum_{k=0}^n\binom nk r_k(n,x)z^k.        \tag{1.1}
\]

Introduce (n) auxiliary variables and define
\[
 \boxed{\mathcal B_{n,x}(y_1,\ldots,y_n)
 =\sum_{k=0}^nr_k(n,x)e_k(y_1,\ldots,y_n).}       \tag{1.2}
\]
Then
\[
 \mathcal B_{n,x}(z,\ldots,z)=F_x(-z).            \tag{1.3}
\]
Combinatorially, (1.2) enumerates pairs ((M,S)) in which (M) is a
matching of (K_{n,x}) and (S\subseteq[n]) is an auxiliary subset with
(|S|=|M|), with weight (y^S).  Equivalently it is the Hadamard diagonal
\[
 \mathcal B_{n,x}(y)=\operatorname{CT}_t\left{
 \left(\sum_kr_k(n,x)t^k\right)
 \prod_{i=1}^n(1+y_i/t)\right}.                 \tag{1.4}
\]

This is an exact rook/matching representation, but it is a decorated
matching model: the auxiliary subset is not the set of matched vertices.

## 2. Stability and the adjacent deleted-column mixture

The reflected diagonal (F_x(-z)) has only real negative zeros.  Its
multiaffine polarization (1.2) is therefore real stable.  After positive
normalization it is the generating polynomial of a strongly-Rayleigh
measure in the sense of
[Borcea--Branden--Liggett](https://arxiv.org/abs/0707.2340).

Deleting one right vertex from the board replaces (K_{n,x}) by
(K_{n,x-1}).  Thus the adjacent mixture of Note 1974 has the exact model
\[
 a\mathcal B_{n,x}+b\mathcal B_{n,x-1}.           \tag{2.1}
\]
Its diagonal is (aF_x(-z)+bF_{x-1}(-z)).  The contiguous interlacing
theorem of Note 1969 implies stability for (a,b\ge0); polarizing again
shows that (2.1) is strongly Rayleigh.  The actual ray is ((a,b)=(26,33)).

The classical matching theorem supplies the real-rooted rook-size
polynomial, while polarization supplies the multivariate stability.  This
is consistent with the stable multivariate matching framework extending
Heilmann--Lieb; see, for example,
[Amini, Stable multivariate generalizations of matching polynomials](https://arxiv.org/abs/1905.02264).

## 3. It is not the ordinary edge matching measure

One must not identify (1.2) with the edge-subset generating polynomial of
matchings.  For the path with three consecutive edges that polynomial is
\[
 E(y_1,y_2,y_3)=1+y_1+y_2+y_3+y_1y_3.
\]
Its Rayleigh difference is
\[
 \Delta_{13}E=(\partial_1E)(\partial_3E)-E\partial_{13}E=-y_2. \tag{3.1}
\]
It is negative when (y_2>0), so (E) is not real stable and its edge
matching measure is not strongly Rayleigh.  The stable Heilmann--Lieb
multivariate matching polynomial uses vertex/monomer variables and
alternating matching signs; it is a different object from a nonnegative
edge matching generating measure.

Thus (1.2), not the ordinary edge measure, is the correct exact stable
representation of (F_x(-z)).

## 4. Strongly Rayleigh does not control the fourth Euler-Hankel sign

The target determinant is evaluated after undoing the reflection.  In
the subset expansion this inserts
\[
 (-1)^{k_1+\cdots+k_4}\Delta(k_1,\ldots,k_4)^2,   \tag{4.1}
\]
which is not a Rayleigh difference or a negative-association covariance.
There is an exact no-go showing that the strongly-Rayleigh axioms alone
cannot determine its sign.

Let
\[
 Q_+(z)=\prod_{a\in\{1/3,2/3,3/2,5/2\}}(z-a),
\]
\[
 Q_-(z)=\prod_{a\in\{2/5,3/5,9/5,11/5\}}(z-a).
\]
Both reflected polynomials (Q_\pm(-z)) have strictly positive
coefficients and four negative real roots.  Their polarizations are
therefore strongly-Rayleigh generating polynomials.  Nevertheless
\[
 H_4(Q_+)={79775\over54}>0,
 \qquad
 H_4(Q_-)=-{20705328\over78125}<0.                \tag{4.2}
\]
Hence real stability, Rayleigh inequalities, negative association, and
the full generic strongly-Rayleigh package do not imply the desired
(H_4) orientation.

## 5. Exact conclusion

There is a genuine stable decorated-rook model for the actual adjacent
mixture.  It may still be useful for coupling, interlacing, or deriving
special identities.  But neither of the two obvious shortcuts works:

1. the ordinary edge matching measure is not strongly Rayleigh;
2. even a genuine strongly-Rayleigh polarization does not determine the
   parity-twisted fourth Euler-Hankel sign.

Therefore a successful matching proof must exploit structure beyond
negative dependence: specifically the complete-board rook numbers, the
adjacent deleted-column coupling, and the paired Hurwitz/block minors of
Note 1975.  A generic Rayleigh or negative-association inequality cannot
close the (d=4) gate.

Run

    python tools/check-note1976-rook-strong-rayleigh.py
