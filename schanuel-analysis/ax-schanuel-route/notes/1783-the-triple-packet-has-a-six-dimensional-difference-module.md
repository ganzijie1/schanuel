# Note 1783. The triple packet has a six-dimensional difference module

## 1. Result

Continue with Note 1779's notation

\[
 a=3,\quad b=5,\quad
 \eta_c={1\over2}\log{c+1\over c-1},
\]

and, under the contradiction hypothesis, put

\[
 q=\eta_a^2+\eta_a\eta_b\in\mathbf Q.
\]

The minimal aligned triple-Hadamard packet is

\[
 P=H_a\star H_a\star A_b+
   H_a\star H_b\star A_a-
   q\,A_a\star A_a\star A_b.                              \tag{1.1}
\]

This note proves the following finite-rank and local statements.

1. All six raw \(A/H\) coefficient channels in Note 1779 lie in the
   rank-six difference module

   \[
                    \operatorname {Sym}^2(V_a)\otimes V_b. \tag{1.2}
   \]

   The natural coefficient observation is cyclic: a displayed
   \(6\times6\) observability determinant is nonzero. Thus the universal
   scalar recurrence supplied by this module has exact shift order six.

2. After correcting the nonautonomous product order and removing the
   common cofactor content, the universal recurrence has polynomial
   coefficient degree exactly \(11\), not \(63\). Thus the unsymmetrized
   generating functions satisfy an inhomogeneous differential equation
   of order at most \(11\), or a homogeneous one of order at most \(12\).
   The quadratic \(Y_0(2)\) pushforward gives the unconditional bound

   \[
                   \operatorname {ord}(\mathcal L_y)\le24. \tag{1.3}
   \]

   Before homogenizing, restriction of scalars gives the corresponding
   inhomogeneous rank bound \(22\).

3. The six finite triple products have local Hadamard exponent \(1/2\).
   For the special linear combination (1.1), the all-small point
   \(a_-^2b_-\) is removable, as required by overconvergence. The other
   five local amplitudes are nonzero, so all five are genuine
   singularities of the unsymmetrized multivalued function \(P(x)\).

4. All five survive after forming
   \(G(y)=P(x)+P(x/(x-1))\): the involution sends the candidate set
   outside itself. A useful low-order minimal \(y\)-operator is the
   smallest remaining differential lemma.

No irrationality conclusion is claimed.

## 2. The common second-order recurrence

Write

\[
 A(c,x)=\sum_{n\ge0}u_n(c)x^n,\qquad
 H(c,x)=\sum_{n\ge0}v_n(c)x^n.
\]

The homogeneous and inhomogeneous first-order equations in CDT give,
for every \(n\ge1\), the same recurrence for \(s_n=u_n(c)\) and
\(s_n=v_n(c)\):

\[
 (n+1)s_{n+1}-c(2n+1)s_n+n s_{n-1}=0.                     \tag{2.1}
\]

Only the initial data differ. With

\[
 X_n(c)=\binom{s_n}{s_{n-1}},
\]

equation (2.1) is

\[
 X_{n+1}(c)=T_c(n)X_n(c),\qquad
 T_c(n)=
 \begin{pmatrix}
 {c(2n+1)\over n+1}&-{n\over n+1}\\
 1&0
 \end{pmatrix}.                                             \tag{2.2}
\]

Thus \(A_c,H_c\) are two solutions in one rank-two difference module
\(V_c\). Because the \(a\)-factor occurs twice and Hadamard
multiplication is commutative, all products in (1.1) lie in
\(\operatorname {Sym}^2(V_a)\otimes V_b\), whose rank is \(3\cdot2=6\).

In the symmetric-square basis \((x^2,xy,y^2)\), if

\[
 p={c(2n+1)\over n+1},\qquad r=-{n\over n+1},
\]

the transfer matrix is

\[
 S_c(n)=
 \begin{pmatrix}
 p^2&2pr&r^2\\
 p&r&0\\
 1&0&0
 \end{pmatrix}.                                             \tag{2.3}
\]

The promised six-dimensional transfer is therefore completely explicit:

\[
                         K(n)=S_a(n)\otimes T_b(n).          \tag{2.4}
\]

This proves a finite-rank upper bound without guessing a recurrence from
coefficients.

## 3. An exact order-six determinant recurrence

Let \(\ell=(1,0,0,0,0,0)\), which reads the product of the three current
coefficients. Define row vectors

\[
 R_0(n)=\ell,\qquad
 R_j(n)=\ell K(n+j-1)\cdots K(n+1)K(n),\quad1\le j\le6.     \tag{3.1}
\]

Seven rows in a six-dimensional space obey the exact cofactor identity

\[
 \sum_{j=0}^6 C_j(n)R_j(n)=0,\qquad
 C_j(n)=(-1)^j
 \det\bigl(R_0,\ldots,\widehat{R_j},\ldots,R_6\bigr).        \tag{3.2}
\]

Hence every scalar coefficient channel \(c_n=\ell W_n\) satisfies

\[
                         \sum_{j=0}^6C_j(n)c_{n+j}=0.        \tag{3.3}
\]

This is an explicit recurrence: its coefficients are determinants of
the rational matrices (2.2)--(2.4), rather than coefficients inferred
from a finite sample.

The first six observations are generically independent. For
\((a,b,n)=(3,5,1)\), exact rational arithmetic gives

\[
 \det
 \begin{pmatrix}
 R_0(1)\\R_1(1)\\ \vdots\\R_5(1)
 \end{pmatrix}
 =-{30699823\over6000}\ne0.                                \tag{3.4}
\]

Since the determinant is a rational function of \(n\), (3.4) proves it
is not identically zero. Thus the observation is cyclic and the
universal module recurrence has exact order six. This does not say that
no specially chosen single solution can satisfy an accidental lower
order recurrence.

## 4. The primitive degree-eleven recurrence and differential bound

The degree-\(63\) estimate obtained by clearing the seven determinant
rows separately is far from primitive. Exact polynomial gcd removal
gives

\[
                    \sum_{j=0}^6p_j(n)c_{n+j}=0,            \tag{4.1}
\]

where the seven primitive polynomials have degrees

\[
                         11,11,11,11,11,11,11.              \tag{4.2}
\]

For example, the two edge coefficients are

\[
\begin{aligned}
p_0={}&(n+1)^3(n+2)(n+3)(2n+9)(2n+11)\\
 &\quad(1056n^4+16896n^3+98677n^2+248744n+227828),\\
p_6={}&(n+4)(n+5)(n+6)^3(2n+3)(2n+5)\\
 &\quad(1056n^4+12672n^3+54325n^2+97854n+61921).
\end{aligned}                                               \tag{4.3}
\]

All five middle coefficients are recorded, in factored exact integer
form, in the checker. This is not a recurrence guessed from a finite
coefficient prefix. Substitute the seven polynomials into the corrected
rows \(R_j\). After multiplication by

\[
                         \prod_{h=1}^{6}(n+h)^3,
\]

each of the six entries is a polynomial of degree at most \(74\).
The checker evaluates it exactly at \(75\) distinct positive integers;
hence each entry is identically zero. This proves (4.1) simultaneously
for all six raw channels. The nonzero determinant (3.4) proves that the
universal shift order is still exactly six.

Indeed, after multiplying the shifted sum by a suitable power of \(x\),
each term is \(x^{6-j}p_j(\theta-j)F(x)\) minus a polynomial made from
the first \(j\) coefficients. Thus the standard conversion
\(n\mapsto\theta=x\,d/dx\) gives an inhomogeneous scalar differential
equation of order at most \(11\): shifts change \(\theta\) by constants
but do not increase the degree of \(p_j\). Its finite initial boundary
is rational (indeed polynomial). If that boundary is \(R(x)\ne0\), the
first-order rational operator \(d/dx-R'(x)/R(x)\) annihilates it; if it
is zero no extra factor is needed. Hence a homogeneous operator has
order at most \(12\).

The involution \(w(x)=x/(x-1)\) has degree two over
\(\mathbf Q(y)\), where \(y=x+w(x)=x^2/(x-1)\). Restriction of scalars
therefore gives an inhomogeneous bound \(22\), or the safe homogeneous
bound

\[
                               2\cdot12=24.                 \tag{4.4}
\]

Neither statement identifies the minimal operator of the particular
linear combination \(P\); a special solution could still have smaller
order.

## 5. Formal characteristic roots and local exponent

As \(n\to\infty\), the eigenvalues of \(T_c(n)\) tend to

\[
                         c_\pm=c\pm\sqrt{c^2-1}.
\]

The limiting eigenvalues of (2.4) are consequently

\[
 a_-^2b_-,\ a_-^2b_+,\ b_-,\ b_+,\ a_+^2b_-,\ a_+^2b_+.
                                                               \tag{5.1}
\]

The set is closed under reciprocals, so it is also the finite
Hadamard-product singular set in the \(x\)-plane. Each factor \(A\) or
an uncancelled branch of \(H\) has local exponent \(-1/2\). The local
Hadamard product rule for three factors gives

\[
                -{1\over2}-{1\over2}-{1\over2}+2={1\over2}. \tag{5.2}
\]

Thus a nonzero local amplitude at a point in (5.1) produces a genuine
square-root branch with exponent \(1/2\).

## 6. Exact local-amplitude test for the unlikely packet

The ratio \(H_c/A_c\) at the small root is

\[
                         R_c(-)=\eta_c.
\]

Continuing from the small root to the large root along either side of
the cut adds the elementary period

\[
 \int_{c_-}^{c_+}{dt\over\sqrt{(t-c_-)(t-c_+)}}
 =\kappa,\qquad \kappa=\pm i\pi.                            \tag{6.1}
\]

Hence

\[
                         R_c(+)=\eta_c+\kappa.              \tag{6.2}
\]

Normalize every local coefficient by the corresponding nonzero
\(A_a\star A_a\star A_b\) amplitude. If \(k=0,1,2\) is the number of
large \(a\)-roots and \(t\in\{-,+\}\) is the \(b\)-root, the normalized
amplitudes of (1.1) are

\[
\begin{array}{c|cc}
 &t=-&t=+\\ \hline
k=0&
0&
\eta_a\kappa\\[2mm]
k=1&
{\kappa(2\eta_a+\eta_b)\over2}&
{\kappa(4\eta_a+\eta_b+\kappa)\over2}\\[2mm]
k=2&
\kappa(2\eta_a+\eta_b+\kappa)&
\kappa(3\eta_a+\eta_b+2\kappa).
\end{array}                                                  \tag{6.3}
\]

For \(k=1\), the average of the two assignments of the small and large
\(a\)-roots accounts for the factor \(1/2\). Formula (6.3) follows by
substitution into

\[
 R_a(s_1)R_a(s_2)
 +{R_a(s_1)+R_a(s_2)\over2}R_b(t)-q.                        \tag{6.4}
\]

The zero in the upper-left corner is precisely
\(\eta_a^2+\eta_a\eta_b-q=0\). It is not merely cancellation of the
first local term: CDT's error-factor decomposition proves full
overconvergence through \(a_-^2b_-\), so that point is removable.

Every other entry is nonzero. On a coherent branch
\(\kappa=i\pi\), each has a nonzero imaginary coefficient because
\(\eta_a,\eta_b>0\); entries containing \(\kappa^2\) also have a real
part. By (5.2), the other five points are therefore genuine exponent
\(1/2\) singularities of the unsymmetrized \(P(x)\).

For \((a,b)=(3,5)\), their quotient coordinates are

\[
\begin{array}{c|r|r|c}
(k,t)&x&Y(x)=x^2/(x-1)&P\\ \hline
(0,-)&0.00297376629235&-0.00000886966226419&\text{removable}\\
(0,+)&0.291398748936&-0.119832177482&\text{genuine in }x,y\\
(1,-)&0.101020514434&-0.0113519212622&\text{genuine in }x,y\\
(1,+)&9.89897948557&11.0113519213&\text{genuine in }x,y\\
(2,-)&3.43172372445&4.84295465087&\text{genuine in }x,y\\
(2,+)&336.273903760&337.276886396&\text{genuine in }x,y
\end{array}                                                   \tag{6.5}
\]

The old CDT lune still does not apply: four genuine points are in the
moderate range and even the largest is far below \(10^6\).

There is no cancellation on passage to the quotient. The three
candidates below \(1\) are sent by \(w(x)=x/(x-1)\) to the negative
axis. The other three candidates are greater than \(2\), so their
partners lie strictly between \(1\) and \(2\). No candidate lies in
that interval, and none equals the ramification point \(x=2\).
Consequently, near any of the five genuine candidates, \(P(w(x))\) is
analytic while \(P(x)\) has the nonzero exponent-\(1/2\) branch.
All five branches therefore survive in
\(G(y)=P(x)+P(w(x))\).

## 7. The corrected rank-six slope ledger

Difference-module rank six is not differential order six and is not
yet a CDT functional-independence theorem. Nevertheless it gives the
honest raw-channel arithmetic audit. The number of \(H\)-factors in
(3.3) is \(0,1,1,2,2,3\); since each contributes principal lcm slope
two, the sorted denominator row sums are

\[
                              (0,2,2,4,4,6).
\]

Thus the principal convex rate for all six channels is

\[
 \tau^\flat_6
 ={2(3+5)+4(7+9)+6(11)\over6^2}
 ={73\over18}=4.055555555\ldots .                          \tag{7.1}
\]

Using Note 1779's old derivative value
\(\log(256\cdot1287/2516)=4.874821034\ldots\), and even setting the
nonnegative added-integration cost to zero, the old coarse
\(\mathcal B<10\) ledger gives

\[
 \log(256\cdot1287/2516)-{73\over18}-{10\over6}
 =-0.847401187967\ldots<0.                                 \tag{7.2}
\]

Hence the former fictional rank-\(27\) surplus \(+0.2906425\ldots\)
does not survive: with the proved six-channel packet the same coarse
holonomy certification is negative already before integration costs.
If the particular \(G\) has actual dimension \(M<6\), that does not
rescue this old estimate automatically. Giving each \(M\) the cheapest
possible prefix of \((0,2,2,4,4,6)\), the best-case coarse surpluses for
\(M=1,\ldots,6\) are respectively

\[
 -5.12518,\ -1.62518,\ -0.23629,\ -0.37518,\ -0.32518,\
 -0.84740.
\]

This is a failure of the old \(\mathcal B<10\) certificate, not a
no-go theorem for a new contour with a substantially smaller holonomy
integral.

## 8. The smallest unproved lemma

The quotient noncancellation is settled above. The smallest remaining
differential issue is:

> **Minimal-operator lemma.** Compute the minimal operator of the
> particular \(G(y)\), decide whether its order is strictly below the
> safe bound \(24\), and classify all apparent singularities and local
> exponents.

After that lemma, one still needs CDT-style functional independence of
enough derivatives and integrals and a contour avoiding the surviving
points. The present note supplies a strict finite-order framework and a
five-point genuine singularity calculation, but not those later steps.

## 9. Reproducibility and source

The recurrence (2.1), the Apéry-limit ratio, and the Hadamard
overconvergence mechanism come from Sections 14.1--14.3 of
F. Calegari, V. Dimitrov, and Y. Tang,
*The linear independence of \((1,\zeta(2),L(2,\chi_{-3}))\)*,
[arXiv:2408.15403v2](https://arxiv.org/abs/2408.15403).
The singular-product principle is Hadamard's multiplication theorem.

The checker

    python tools/check-triple-hadamard-difference-module.py

verifies the exact transfer matrices, the corrected cyclic determinant
(3.4), the primitive degree-\(11\) recurrence by the degree-\(74\)
identity test, quotient-orbit separation, all six amplitude
factorizations in (6.3), the coordinates in (6.5), and the corrected
rank-six slope ledger.
