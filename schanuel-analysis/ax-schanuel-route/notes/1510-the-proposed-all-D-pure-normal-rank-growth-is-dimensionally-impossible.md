# Note 1510. The proposed all-\(D\) pure-normal rank growth is dimensionally impossible

## 1. Statement and decisive obstruction

Let \(A=A_{D,T}\) be the rational contact matrix on
\[
P_D=\langle a^i b^j c^k:i+j+k\le D\rangle,\qquad
T=\tau_D-1,\qquad
\tau_D=\left\lfloor{(D+2)^2\over4}\right\rfloor,
\]
and put
\[
R=\left\lfloor {T-1\over D+1}\right\rfloor.
\]
For the standard split pure-normal readings take
\[
S_r(F)=[a^r]F(a,0,0)={1\over r!}\partial_a^rF(0),\qquad 1\le r\le R.
\]

The proposed identity
\[
\operatorname {rank}\binom A{S_R}-\operatorname {rank}(A)=R
\tag{1}
\]
cannot hold for every \(D\). Indeed every row packet satisfies
\[
\operatorname {rank}\binom A S-\operatorname {rank}(A)
=\operatorname {rank}(S|_{\ker A})
\le \dim\ker A.
\tag{2}
\]
Notes 1480 and 1483 give, at \(T=\tau_D-1\),
\[
h_D:=\dim\ker A=
\begin{cases}
3,&D=1,\\
4,&D=2,\\
5,&D\ge4\text{ even},\\
6,&D\ge3\text{ odd}.
\end{cases}
\tag{3}
\]
But \(R\) is unbounded. The first even contradiction is
\[
D=22,\quad T=143,\quad R=6>h_D=5,
\]
and the first odd contradiction is
\[
D=27,\quad T=209,\quad R=7>h_D=6.
\]
Thus no Schur complement, Gröbner order, LGV network, or Smith minor can certify (1) in all degrees: the requested minor does not exist.

The strongest dimensionally possible replacement is
\[
\operatorname {rank}\binom A{S_R}-\operatorname {rank}(A)
=\min(R,h_D).
\tag{4}
\]
Equation (4) is a corrected conjecture, not proved here. Exact computations for \(2\le D\le10\) support it.

## 2. Ferrers proof of the cap

The initial-ideal theorem of Note 1483 gives standard monomials
\[
\mathcal O_D=\{K^iS^v:0\le i<\lambda_v\}
\]
and proves that every total-degree cutoff is a direct summand over
\(\mathbf Z[1/D!]\). Therefore \(\ker A_{D,T}\) is counted exactly by the
Ferrers boxes with \(i+v\ge T\).

For \(D=2d\),
\[
\lambda_0=\tau_D,\qquad
\lambda_{2j-1}=\lambda_{2j}=\tau_D-j^2.
\]
At \(T=\tau_D-1\), row \(v=0\) contributes one box, row \(v=1\) one,
row \(v=2\) two, and row \(v=4\) one when \(d\ge2\). Hence the total is
four for \(D=2\), and five for every even \(D\ge4\).

For \(D=2d+1\),
\[
\lambda_{2j}=\lambda_{2j+1}=\tau_D-j(j+1).
\]
At the same cutoff, rows \(v=0,1,2,3\) contribute respectively
\(1,2,1,2\), giving six for every odd \(D\ge3\); the exceptional case
\(D=1\) gives three. This proves (3) without finite extrapolation.

## 3. The useful Schur-complement minor

Let \(B=A_{I,J}\) be any nonsingular rank-\(A\) pivot block, and let
\(J'\) be \(\rho\) complementary source columns. Choose \(\rho\) rows of
the normal packet. Then
\[
\det\begin{pmatrix}
B&A_{I,J'}\\
S_J&S_{J'}
\end{pmatrix}
=\det(B)\det\left(S_{J'}-S_JB^{-1}A_{I,J'}\right).
\tag{5}
\]
The second factor is precisely a matrix for \(S|_{\ker A}\) in the
kernel chart determined by \(B\). Consequently the correct target size
is
\[
\rho=\min(R,h_D),
\]
never \(R\) once \(R>h_D\).

There are three credible ways to prove the corrected statement:

1. Gröbner-reduce the \(S_r\) against the contact rows and show that the
   reduced rows have distinct leading boxes among the top Ferrers boxes.
2. Express the entries in (5) as path sums and exhibit \(\rho\)
   vertex-disjoint paths; LGV then gives a nonzero determinant.
3. Prove that (5), after the Note 1483 unit pivots, has a unit Smith
   minor over \(\mathbf Z[1/D!]\).

Any of these must stop at \(h_D\). That stopping point is structural,
not a weakness of a certificate search.

## 4. Modular certificates and lifting

Use either the raw-jet contact matrix over \(\mathbf Z\), or clear the
denominators of the logarithmic/divided-power rows. If an integer minor
\(\Delta\) is nonzero modulo one prime \(p\), then \(\Delta\ne0\) in
\(\mathbf Z\), hence the corresponding rank statement holds over
\(\mathbf Q\). No advance bound on bad primes is needed for this
one-sided certificate.

Conversely, a successful computation at one prime does not prove that
all other primes are good. For a uniform prime statement:

* denominators must first be cleared, and primes dividing them excluded;
* the Ferrers pivot block of Note 1483 is a unit over
  \(\mathbf Z[1/D!]\), so its only possible bad primes are at most \(D\);
* if the Schur minor is also a unit over this ring, the same bound
  \(p>D\) follows;
* otherwise the additional bad primes are precisely the prime divisors
  of the primitive integer numerator of the Schur determinant.

An explicit but crude search bound follows from Hadamard. If the cleared
minor has size \(m\) and entries bounded by \(H\), then
\[
\log|\Delta|\le m\log H+{m\over2}\log m.
\]
For raw derivatives one may take a coarse \(H\le(2D)^T\). This is
effective but far too large to be mathematically useful; a unit Smith
minor is the desirable all-\(D\) certificate.

## 5. Consequence for the proof architecture

At the subterminal cutoff there are only five even-degree or six
odd-degree source directions left. A pure-normal packet cannot supply
\(R\sim D/4\) independent new conditions there. To obtain linearly many
directions one must lower \(T\), enlarge the source space, or use a
derived packet that changes the source/kernel rather than merely adding
rows to the same matrix.

The checker tools/check-pure-normal-ferrers-rank-cap.py verifies the
Ferrers count through \(D=500\), locates the first contradictions, and
computes the exact small-degree contact ranks.
