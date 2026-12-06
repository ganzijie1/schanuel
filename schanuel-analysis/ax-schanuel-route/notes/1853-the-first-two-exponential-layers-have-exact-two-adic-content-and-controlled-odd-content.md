# Note 1853. The first two exponential layers have exact two-adic content and controlled odd content

## 1. Scope and theorem

Let \(C=C_{D,T}\) be the normalized endpoint matrix

\[
 C_{n,(i,j)}
 =D_t^n\left({U^i\over i!}{V^j\over j!}\right)(0),
 \qquad
 U=e^{2t}-1,\quad V=-\log(1-t),                     \tag{1.1}
\]

with \(0\le i,j<D\), \(0\le n<T\), and let
\(\Delta_T(C)\) be the gcd of its full-row minors.  Put

\[
                         \mu_p(D,T)=v_p(\Delta_T(C)).              \tag{1.2}
\]

The following is an all-\(D\) theorem, not a finite extrapolation.

**Theorem 1.1.**  For \(1\le T\le2D-1\),

\[
 \boxed{\mu_2(D,T)=\max(0,T-D).}                    \tag{1.3}
\]

For every odd prime \(p\),

\[
 \boxed{
 \mu_p(D,T)=0\quad(p>T),\qquad
 \mu_p(D,T)\le {T(T-1)\over2(p-1)}\quad(p\le T).}    \tag{1.4}
\]

In particular, throughout this first two-layer strip,

\[
 \mu_2(D,T)=O(T^2/D).                                \tag{1.5}
\]

This is the requested shape of the two-adic estimate, but only for
\(T\le2D-1\).  It does not yet cover
\(T=D\lceil(\log D)^2\rceil\).  Nor does (1.4) prove odd-prime
primitivity for \(p\le T\).  Those extensions remain conjectural.

## 2. Integral change to the logarithmic coordinate

Write

\[
 t=1-e^{-V},\qquad
 f(V)={e^{2(1-e^{-V})}-1\over2}={U\over2}.           \tag{2.1}
\]

Composition from \(t\) to \(V\) changes the first \(T\) ordinary
derivatives by a lower unitriangular integral matrix.  Thus it preserves
all determinantal divisors.  Every ordinary derivative of \(f\) at zero
is integral: \(D_t^nU(0)=2^n\) is divisible by \(2\), and composition with
\(t=1-e^{-V}\) has integral ordinary jets.

As in Note 1849, divide exponential layer \(i\) by \(2^i\):

\[
 B_{n,(i,j)}
 =D_V^n\left({f(V)^i\over i!}{V^j\over j!}\right)(0),
 \qquad C=B\,\operatorname {diag}(2^i).              \tag{2.2}
\]

The matrix \(B\) is integral.

## 3. The exact two-adic Schur complement

The key congruence is

\[
                         f^{(n)}(0)\equiv1\pmod2
 \qquad(n\ge1).                                      \tag{3.1}
\]

Indeed,

\[
 f(V)=\sum_{m\ge1}2^{m-1}{(1-e^{-V})^m\over m!},
\]

and

\[
 D_V^n{(1-e^{-V})^m\over m!}(0)
 =(-1)^{m+n}S(n,m).                                  \tag{3.2}
\]

Modulo \(2\), only \(m=1\) remains in (3.2), proving (3.1).
Equivalently, as a Hurwitz series,

\[
                         f(V)\equiv e^V-1\pmod2.      \tag{3.3}
\]

First suppose \(T=D+r\), \(0\le r\le D-1\).  Select all \(D\) columns
with \(i=0\), and the \(r\) columns

\[
                         (i,j)=(1,0),\ldots,(1,r-1). \tag{3.4}
\]

In the \(V\)-derivative coordinates, the \(i=0\) block is

\[
 D_V^n(V^j/j!)(0)=\delta_{n,j}.                      \tag{3.5}
\]

It is the identity on rows \(0,\ldots,D-1\) and zero below.  Hence the
Schur complement of the divided \(i=1\) block is the \(r\times r\)
matrix

\[
 H_{q,j}=D_V^{D+q}\left(f(V){V^j\over j!}\right)(0),
 \qquad0\le q,j<r.                                   \tag{3.6}
\]

By (3.1),

\[
                         H_{q,j}\equiv{D+q\choose j}\pmod2.        \tag{3.7}
\]

The consecutive Pascal minor has determinant one:

\[
 \det\left({D+q\choose j}\right)_{0\le q,j<r}=1.      \tag{3.8}
\]

This follows either by successive row differences or because the
polynomials \({x\choose j}\) are monic in the falling-factorial basis.
Thus the corresponding minor of \(B\) is odd.  Restoring the \(i=1\)
column factors shows that the named minor of \(C\) has valuation exactly
\(r\):

\[
                         v_2(\det C_S)=r.             \tag{3.9}
\]

Conversely, modulo \(2\) every \(i>0\) column of \(C\) vanishes, while the
\(i=0\) block has rank \(\min(D,T)\).  If \(T>D\), at least \(T-D\)
Smith invariants are even.  Hence

\[
                         \mu_2(D,D+r)\ge r.           \tag{3.10}
\]

Equations (3.9)--(3.10) prove (1.3).  For \(T\le D\), the first \(T\)
columns \(V^j/j!\) form a unit minor.

## 4. An odd-prime adapted minor

Put

\[
                         A(V)=f(V)-V.                 \tag{4.1}
\]

Then

\[
 A(0)=A'(0)=0,\qquad A''(0)=1.                       \tag{4.2}
\]

For \(n<T\le2D-1\), write \(n=2k+\epsilon\) with
\(\epsilon\in\{0,1\}\), and define

\[
 G_n(V)={A(V)^k\over k!}{V^\epsilon\over\epsilon!}.  \tag{4.3}
\]

The condition \(n\le2D-2\) gives \(k+\epsilon<D\).  Expanding \(A=f-V\)
shows that \(G_n\) is an integral combination of columns of \(B\):

\[
 G_n
 =\sum_{a=0}^k(-1)^{k-a}{k-a+\epsilon\choose\epsilon}
 {f^a\over a!}{V^{k-a+\epsilon}\over
                 (k-a+\epsilon)!}.                  \tag{4.4}
\]

The valuation of \(G_n\) is exactly \(n\), and its first nonzero ordinary
derivative is

\[
 d_n:=D_V^nG_n(0)=
 \begin{cases}
 (2k-1)!!,&n=2k,\\
 (2k+1)!!,&n=2k+1.
 \end{cases}                                         \tag{4.5}
\]

Here \((-1)!!=1\).  Therefore the first-\(T\)-jet matrix of
\(G_0,\ldots,G_{T-1}\) is triangular, and

\[
 \det J(G_0,\ldots,G_{T-1})
 =P_T:=\prod_{n=0}^{T-1}d_n.                         \tag{4.6}
\]

The integer \(P_T\) is odd.  Since (4.4) is an integral column map,
\(\Delta_T(B)\mid P_T\).  For odd \(p\), the diagonal passage
\(C=B\operatorname {diag}(2^i)\) is invertible over \(\mathbf Z_p\), so

\[
                         \mu_p(D,T)\le v_p(P_T).      \tag{4.7}
\]

Every prime divisor of \(P_T\) is at most \(T\).  This proves the first
part of (1.4).  Since \(d_n\mid n!\) for \(n\ge1\),

\[
\begin{aligned}
 v_p(P_T)
 &\le\sum_{n=1}^{T-1}v_p(n!)\\
 &\le\sum_{n=1}^{T-1}{n\over p-1}
 ={T(T-1)\over2(p-1)},                               \tag{4.8}
\end{aligned}
\]

which proves the second part.

The adapted determinant is only a local upper certificate.  It does not
say that \(P_T\) is the determinantal divisor, and it does not replace the
gcd across all minors.

## 5. What this proves for the Note 1849 gate

Theorem 1.1 proves both desired local phenomena in the first nontrivial
strip:

1. the two-adic content has exactly the \(T^2/D\)-compatible scale;
2. all sufficiently large odd primes are absent, with an explicit bound
   at the remaining odd primes.

The proof also identifies the correct objects for an iteration:

* a normalized residual \(A=f-V\) whose first nonzero derivative is a
  unit;
* a Pascal Schur complement giving the exact two-adic lift;
* adapted divided-power columns with consecutive valuations.

What fails at \(T=2D\) is explicit.  The last proposed adapted column
would be

\[
                         A^{D-1}V/(D-1)!,             \tag{5.1}
\]

whose expansion contains \(V^D\), outside the \(D\times D\) rectangle.
Thus the proof stops because of support closure, not because of an
uncontrolled estimate.  Passing to \(T>D\lceil\log^2D\rceil\) requires
new residuals obtained by cancelling whole repeated-valuation blocks.
That is precisely the multilevel Ferrers/Fitting step still missing.

The following remain conjectural.

1. \(\mu_p(D,D\lceil\log^2D\rceil)=0\) for every odd \(p\).
2. \(\mu_2(D,D\lceil\log^2D\rceil)
   =O(T^2D^{-1}\operatorname {polylog}D)\).
3. The true-log large rectangle has the primitive lower bound required
   in Note 1849.

No conclusion about Schanuel follows from Theorem 1.1 alone.

## 6. Verification

Run

    python tools/check-note1853-first-two-layer-content.py

The checker verifies the derivative congruence (3.1), the Pascal
determinant (3.8), the named-minor valuation (3.9), the adapted-column
identity (4.4), the triangular determinant (4.6), and selected complete
Smith audits through \(D=6\).  The all-\(D\) theorem follows from the
displayed proof.
