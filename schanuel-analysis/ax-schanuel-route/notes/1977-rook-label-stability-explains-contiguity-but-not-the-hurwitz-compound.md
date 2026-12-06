# Note 1977. Rook-label stability explains contiguity but not the Hurwitz compound

## 1. The integer kernel is a matching-label enumerator

For the application \(x=66N\), and more generally for integers \(x\ge n\),

\[
 {n\choose k}^2x^{\underline k}
 =\left({n\choose k}^2k!\right){x\choose k}.       \tag{1.1}
\]

The first factor on the right is the number \(r_k\) of \(k\)-edge matchings
in \(K_{n,n}\), equivalently the number of placements of \(k\) nonattacking
rooks on an \(n\) by \(n\) board.  Hence the absolute coefficient counts a
pair

\[
 (\text{a size-}k\text{ matching of }K_{n,n},
   \text{ a size-}k\text{ subset of }[x]).          \tag{1.2}
\]

Introduce one variable for every label and define the symmetric multiaffine
polynomial

\[
 \mathcal R_{n,x}(y_1,\ldots,y_x)
 =\sum_{k=0}^n r_k e_k(y_1,\ldots,y_x).            \tag{1.3}
\]

Its diagonal is exactly the unsigned kernel:

\[
 \mathcal R_{n,x}(t,\ldots,t)
 =\sum_{k=0}^n{n\choose k}^2x^{\underline k}t^k
 =F_x(-t).                                         \tag{1.4}
\]

This is a genuine combinatorial model, not merely an analogy.

## 2. Stability and deletion are genuine theorems

The rook polynomial \(\sum r_kt^k\) has only negative real zeros.  Applying
the finite binomial multiplier \(({x\choose k})_k\), or equivalently the
Schur--Szego composition, shows that the diagonal (1.4) also has only
negative real zeros.  The Grace--Walsh--Szego polarization theorem then gives

\[
 \boxed{\mathcal R_{n,x}\text{ is real stable}.}    \tag{2.1}
\]

Because its coefficients are nonnegative and it is multiaffine, it defines
a Strong Rayleigh measure after every positive external-field
specialization; its homogenization is Lorentzian.

Deleting the last label variable gives

\[
 \mathcal R_{n,x}(y_1,\ldots,y_{x-1},0)
 =\mathcal R_{n,x-1}(y_1,\ldots,y_{x-1}).           \tag{2.2}
\]

More strongly, for \(a,b>0\), multiaffinity gives

\[
\begin{split}
 &aF_x(-t)+bF_{x-1}(-t)\\
 &\quad=(a+b)\mathcal R_{n,x}
 \left(t,\ldots,t,{a\over a+b}t\right).           \tag{2.3}
\end{split}
\]

Thus every positive adjacent mixture is again real-rooted.  Formula (2.3)
is the stable-polynomial explanation of the contiguous identity in Note
1974.  At the target \((a,b)=(26,33)\), the exceptional last label simply has
external field \(26/59\).

## 3. What Strong Rayleigh really gives at order two

Let \(G=\mathcal R_{n,x}\), evaluate all variables at \(-1\), and by symmetry
write

\[
 A=G,\qquad B=\partial_iG,\qquad
 C=\partial_i\partial_jG\quad(i\ne j),
\]

at that point.  Put

\[
 \delta=B^2-AC.                                    \tag{3.1}
\]

Real stability of a multiaffine polynomial implies the Rayleigh inequality
\(\delta\ge0\) at every real specialization, including this negative one.
For \(f(z)=F_x(z)=G(-z,\ldots,-z)\), direct differentiation gives

\[
 \mu_0=f(1)=A,\quad
 \mu_1=\theta f(1)=-xB,\quad
 \mu_2=\theta^2f(1)=-xB+x(x-1)C.
\]

Consequently the second moment Hankel determinant has the exact decomposition

\[
\begin{split}
 H_2&=\mu_0\mu_2-\mu_1^2\\
 &=-x\{B(A+B)+(x-1)\delta\}.                       \tag{3.2}
\end{split}
\]

Here \(A+B=F_{x-1}(1)\), by deletion.  Thus Strong Rayleigh supplies the
nonnegative term \((x-1)\delta\); together with the required sign of
\(B F_{x-1}(1)\), it proves the reverse-Turan sign.  It does not by itself
prove that remaining sign at the negative external field.  This precisely
separates the valid Rayleigh contribution from the additional interlacing or
congruence input used in the earlier first-pair proof.

## 4. Why Lorentzian theory does not automatically prove the quartic pencil

The stable polynomial \(\mathcal R_{n,x}\) is Lorentzian, but the operation
that forms the order-four moment Hankel determinant is nonlinear and does
not preserve the Lorentzian cone.

There is already an exact counterexample at \(n=x=5\).  Remove the positive
common content from

\[
 \det(M_x^{(4)}+tM_{x-1}^{(4)})=\sum_{j=0}^4C_jt^j.
\]

The resulting coefficient vector is

\[
 (C_0,C_1,C_2,C_3,C_4)
 =(382625,622950,391195,108606,12456).              \tag{4.1}
\]

For a homogeneous bivariate Lorentzian quartic, normalized log concavity
would require

\[
 3C_1^2-8C_0C_2\ge0.
\]

Instead, (4.1) gives

\[
 3C_1^2-8C_0C_2=-33247787500<0.                    \tag{4.2}
\]

Nevertheless its Hurwitz quantities are positive:

\[
 \Delta_2=34726658970>0,
 \qquad
 \Delta_3=17119809609687000>0.                    \tag{4.3}
\]

Therefore neither Lorentzianity nor normalized log concavity of the compound
pencil is the missing theorem.  Strong Rayleigh controls deletion,
contraction, pairwise Rayleigh differences, and the rank sequence of the
original matching-label measure; it does not automatically control the
Hurwitz minors of a signed moment determinant evaluated at a negative field.

## 5. Consequences for the proof search

The matching model gives three rigorous gains:

1. it explains the coefficient \({n\choose k}^2x^{\underline k}\) by an
   explicit rook-and-label object;
2. it proves stability and real-rootedness of every positive adjacent
   mixture by deletion plus one scaled label variable; and
3. it decomposes the order-two reverse-Turan determinant into a Rayleigh
   term and one residual deletion-sign term.

It does not prove the order-four Hurwitz determinants.  Note 1970 already
shows that real-rootedness alone cannot do so, and (4.2) now rules out the
more specific idea that the Hankel compound remains Lorentzian.  For
\(\Delta_2,\Delta_3\), the Schur-compound/subresultant identities of Note
1975 and the dissipative Jacobi bounds of Note 1974 remain the viable
targets.  A future combinatorial proof would need a sign-reversing
involution or a planar model directly for those compounds, not merely for
the underlying rook polynomial.
