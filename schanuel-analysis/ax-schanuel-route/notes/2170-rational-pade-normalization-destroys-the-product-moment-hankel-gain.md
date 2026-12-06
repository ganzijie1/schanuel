# Note 2170. Rational Pade normalization destroys the product-moment Hankel gain

## 1. The coefficient hidden by the moment notation

For the adjacent form of Note 2169,
\[
 I_{c,k}=A_{c,k}L_c+B_{c,k},\qquad L_c=\log{c+1\over c},
\]
the logarithmic coefficient is the central Laurent coefficient
\[
 A_{c,k}=[u^k](u-c)^k(c+1-u)^k.                       \tag{1.1}
\]
It is not of bounded size.  The exact identity is
\[
 \boxed{A_{c,k}=P_k(2c+1),}                            \tag{1.2}
\]
where (P_k) is the Legendre polynomial.  Indeed, both sides have the
generating function
\[
 \boxed{
 \sum_{k\ge0}A_{c,k}z^k
 ={1\over\sqrt{1-2(2c+1)z+z^2}}.}                    \tag{1.3}
\]

Put
\[
 \rho_c=(\sqrt{c+1}-\sqrt c)^2,
 \qquad \rho_c^{-1}=(\sqrt{c+1}+\sqrt c)^2.           \tag{1.4}
\]
Standard singularity analysis (or the classical Legendre asymptotic)
gives
\[
 \boxed{
 A_{c,k}=\Theta_c(k^{-1/2}\rho_c^{-k}),\qquad
 I_{c,k}=\Theta_c(k^{-1/2}\rho_c^k).}                 \tag{1.5}
\]
Consequently the rational Pade error
\[
 \varepsilon_{c,k}
 :=L_c-\left(-{B_{c,k}\over A_{c,k}}\right)
 ={I_{c,k}\over A_{c,k}}                              \tag{1.6}
\]
satisfies
\[
 \varepsilon_{c,k}=\Theta_c(\rho_c^{2k}).             \tag{1.7}
\]

## 2. Why substituting rational approximants loses HRP

Let (P\in\mathbf Q[X_1,\ldots,X_r]) have degree (d), with
(P(L)=0), and substitute the rational approximants
(R_{a,k}=-B_{c_a,k}/A_{c_a,k}).  Taylor expansion gives
\[
 P(R_k)=-\sum_{0<|\alpha|\le d}
 {\partial^\alpha P(L)\over\alpha!}
 \prod_a(-\varepsilon_{a,k})^{\alpha_a}.              \tag{2.1}
\]
But making (P(R_k)) integral requires the degree-(d) denominator
coming from the (A_{c_a,k}).  Already in one selected direction, the
cleared linear Taylor term has size
\[
 A_{c,k}^d\varepsilon_{c,k}
 =A_{c,k}^{d-1}I_{c,k}
 =\Theta_c\left(k^{-d/2}\rho_c^{-(d-2)k}\right).       \tag{2.2}
\]
For (d=2), the exponential smallness is exactly erased.  For (d>2),
the cleared term grows exponentially.

Nor can the Hankel determinant silently restore Note 2168: the multiplier
\(A_{c,n+i+j}^{d-1}=P_{n+i+j}(2c+1)^{d-1}) is not a product of one row
factor and one column factor.  It changes the moment sequence itself;
the positive product-moment Andreief formula for (I_{c,n+i+j}^\ell)
does not apply to the cleared relation residual.

This identifies a strict invalid implication:
\[
 \text{small Hankel determinant of }I_k^\ell
 \not\Longrightarrow
 \text{small cleared determinant of }P(R_k).           \tag{2.3}
\]

## 3. Correct surviving realization

Note 2168 remains a valid analytic/arithmetic module, but HRP must be
implemented **before** rational Pade normalization.  The viable order is:

1. keep the unnormalized Weyl/Cayley operator relation, whose coefficients
   are algebraic shift-resolvents;
2. apply integral binomial/Ferrers column filters at the operator level;
3. form the exterior determinant, so its Cauchy--Binet/Andreief expansion
   creates the Vandermonde factor;
4. only then clear the common odd-lcm and fixed resolvent denominators;
5. use Note 2163 to split the relation block from its kernel-adapted
   complement.

In the Cayley coordinates for (2) and (3), the scalar eigenvalues are
(1/3) and (1/2).  Their numerator is one, so fixed resolvent powers can
factor by rows and columns after clearing; this is precisely what fails
for the Legendre coefficient (A_{c,i+j}).  The next target is therefore
an operator-level filtered Cayley Hankel identity, not another scan of
rational Pade values.

Run

    python tools/check-note2170-pade-normalization-no-go.py

