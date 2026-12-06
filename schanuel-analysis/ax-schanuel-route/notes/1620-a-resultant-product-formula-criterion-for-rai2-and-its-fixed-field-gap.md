# Note 1620. A resultant/product-formula criterion for \(RAI_2\) and its fixed-field gap

## 1. Arithmetic setup

Fix

\[
 \beta\in\overline{\mathbf Q}^{\times}\setminus\{1\},\quad
 \alpha\in\overline{\mathbf Q}\setminus\mathbf Q,\quad
 \lambda=\log\beta,\quad \theta=e^{\alpha\lambda}=\beta^\alpha. \tag{1.1}
\]

Gelfond--Schneider makes \(\theta\) transcendental.  Negating the target
of Note 1616, assume that \(\lambda\) and \(\theta\) are algebraically
dependent.  Choose a number field \(K\) containing \(\alpha,\beta\) and
the coefficients of a primitive irreducible relation

\[
 P(\lambda,\theta)=0,\qquad P(X,Y)\in K[X,Y],\qquad
 d=\deg_XP,\quad e=\deg_YP.                                  \tag{1.2}
\]

Then

\[
 E=K(Y)[X]/(P)                                                \tag{1.3}
\]

is a degree-\(d\) extension of \(K(Y)\).  This is a function field, not a
number field: \(Y=\theta\) is transcendental.

## 2. Auxiliary polynomial and derivative packet

Let

\[
 Q(X,Y)=\sum_{0\le i\le a,\ 0\le j\le b}c_{ij}X^iY^j
 \in K[X,Y],
 \quad {\cal D}=\partial_X+\alpha Y\partial_Y,
 \quad \Phi_Q(q)=Q(q\lambda,\theta^q).                        \tag{2.1}
\]

Because the chosen logarithm of \(\theta\) is \(\alpha\lambda\),

\[
 \Phi_Q^{(r)}(1)=\lambda^r({\cal D}^rQ)(\lambda,\theta).      \tag{2.2}
\]

The derivative is explicit:

\[
 {\cal D}^rQ
 =\sum_{i,j}c_{ij}\sum_{u=0}^{\min(i,r)}
 {r\choose u}(i)_u(\alpha j)^{r-u}X^{i-u}Y^j.                \tag{2.3}
\]

Hence

\[
 \deg_X{\cal D}^rQ\le a,\qquad \deg_Y{\cal D}^rQ\le b,       \tag{2.4}
\]

and, for coefficient \(L^1\)-height, the safe estimate

\[
 h_1({\cal D}^rQ)
 \le h_1(Q)+r\{h(\alpha)+\log(2(a+b+1))\}.                   \tag{2.5}
\]

Choose \(r\) such that

\[
 A={\cal D}^rQ,\qquad A(\lambda,\theta)\ne0,                 \tag{2.6}
\]

and write \(a_A=\deg_XA,\ b_A=\deg_YA\).  Its analytic smallness is

\[
 S=-\log|A(\lambda,\theta)|
   =-\log|\Phi_Q^{(r)}(1)|+r\log|\lambda|.                    \tag{2.7}
\]

## 3. Eliminate \(\lambda\): resultant ledger

Let \(p_d(Y)\) be the leading \(X\)-coefficient of \(P\), and put

\[
 R_A(Y)=\operatorname {Res}_X(P,A)\in K[Y].                  \tag{3.1}
\]

Since \(A(\lambda,\theta)\ne0\), irreducibility gives \(P\nmid A\), so the
resultant is nonzero.  The degree and Sylvester-determinant estimates are

\[
 \deg_YR_A\le d\,b_A+a_Ae,                                  \tag{3.2}
\]

\[
 h_1(R_A)
 \le a_Ah_1(P)+d\,h_1(A)+\log((d+a_A)!).                    \tag{3.3}
\]

Combining (2.5) and (3.3), a safe height budget is

\[
 H_A=a_Ah_1(P)+d\{h_1(Q)+r[h(\alpha)+\log(2(a+b+1))]\}
       +\log((d+a_A)!).                                      \tag{3.4}
\]

Let \(x_1=\lambda,x_2,\ldots,x_d\) be the roots of
\(P(X,\theta)\), counted with multiplicity.  Then

\[
 R_A(\theta)=p_d(\theta)^{a_A}\prod_{i=1}^d A(x_i,\theta).
                                                               \tag{3.5}
\]

Set

\[
 U=\max_{2\le i\le d}\log^+|A(x_i,\theta)|,\qquad
 L=\log^+|p_d(\theta)|.
                                                               \tag{3.6}
\]

The anchored small factor yields the exact lower estimate

\[
 -\log|R_A(\theta)|\ge S-(d-1)U-a_AL.                        \tag{3.7}
\]

The other branch values and leading coefficient are genuine norm losses.

## 4. Strict conditional criteria

### 4.1 Fixed-number-field criterion

Suppose a sequence \(Q_N,r_N\) can be constructed for which the associated
nonzero resultants are constants

\[
 R_N(Y)=c_N\in K^\times.                                     \tag{4.1}
\]

With \(D_K=[K:\mathbf Q]\), the product formula gives at the selected
complex embedding

\[
 -\log|c_N|\le D_Kh(c_N)\le D_KH_N.                          \tag{4.2}
\]

Consequently the strict inequality

\[
 \boxed{S_N>(d-1)U_N+a_{A,N}L+D_KH_N}                        \tag{PF}
\]

is a contradiction.  Equivalently, it is enough that the difference
between the left side and all four losses tend to \(+\infty\).  The same
criterion holds if \(R_N(\theta)\), rather than \(R_N(Y)\), is
independently shown to be a nonzero algebraic number of degree at most
\(D_0\) and height at most \(H_N\), replacing \(D_K\) by \(D_0\).

### 4.2 Transcendence-measure criterion

Suppose instead that a proved lower-bound function for
\(\theta=\beta^\alpha\) is available:

\[
 -\log|R(\theta)|
 \le {\cal M}_\theta(\deg R,h_1(R))
 \quad(0\ne R\in K[Y]).                                     \tag{4.3}
\]

Then (3.2)--(3.7) give a contradiction as soon as

\[
 \boxed{
 S_N>(d-1)U_N+a_{A,N}L+
 {\cal M}_\theta(d\,b_{A,N}+a_{A,N}e,H_N).}                  \tag{TM}
\]

Thus a quantitative transcendence measure is a valid substitute for a
fixed number field, but its full degree-height cost must be beaten.
Qualitative Gelfond--Schneider alone supplies no inequality of the form
needed in (TM).  Note 1622 inserts Waldschmidt's explicit measure for
$\theta=\beta^\alpha$ and shows that its cubic degree cost dominates the
quadratic contact budget of the present Hermite--Pade packet.

## 5. The exact fixed-field obstruction

The dependence assumption supplies only

\[
 \operatorname {Norm}_{E/K(Y)}(A)
 =R_A(Y)/p_d(Y)^{a_A}\in K(Y).                               \tag{5.1}
\]

At \(Y=\theta\), this lies in \(K(\theta)\), a field of positive
transcendence degree.  Unless the norm is constant, \(R_A(\theta)\) is
transcendental.  It has no algebraic degree, no Weil height for (4.2), and
no finite number-field conjugate packet with rational norm.

Taking coefficient-field norms \(K/\mathbf Q\) merely produces another
polynomial in \(Y\); it does not remove \(Y\).  The function-field product
formula records zero and pole divisors of \(R_A(Y)\), but the ordinary
complex size at the transcendental point \(Y=\theta\) is not one of those
discrete valuations.  It therefore does not convert (3.7) into a
contradiction.

This identifies the exact obstruction: (1.2) eliminates \(\lambda\) but
leaves \(\theta\).  A successful construction must either

1. force the resultant norm to be constant or independently algebraic;
2. provide a transcendence measure strong enough to satisfy (TM); or
3. create a second arithmetic specialization removing \(Y\) while
   preserving anchored smallness.

Increasing contact order, taking derivatives, or taking coefficient norms
alone does none of these.

## 6. Scope

The criteria are unconditional implications: any packet satisfying (PF),
or satisfying (TM) with a proved measure, rules out the assumed relation.
No such packet is constructed here.  In particular, this is not a proof
of \(RAI_2\).  It is a fully priced target:

\[
 \text{anchored gain }S
 \quad\text{versus}\quad
 \text{other branches }(d-1)U
 +\text{leading term }a_AL
 +\text{arithmetic height}.
\]

The checker tools/check-rai2-resultant-product-formula-ledger.py verifies
the derivative identity, resultant degree and Sylvester-height bounds,
norm factorization, and both strict threshold ledgers.

## 7. Sources

- A. Baker, [*Linear forms in the logarithms of algebraic numbers I*](https://doi.org/10.1112/S0025579300003971), Mathematika 13 (1966), 204--216.
- M. Waldschmidt, [*The transcendence methods of Gel'fond and Schneider in several variables*](https://doi.org/10.1017/CBO9780511897181.032), in *New Advances in Transcendence Theory* (1988), 375--398.
- M. Waldschmidt, [lecture notes on Gel'fond--Schneider algebraic-independence conjectures and quantitative measures](https://webusers.imj-prg.fr/~michel.waldschmidt/articles/pdf/AWSLecture5.pdf).
