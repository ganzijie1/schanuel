# The factorial-Schur residual is not a standard principal specialization

## 1. Exact identification of the specialization

Let

\[
 N={D+2\choose2},\qquad a_r=r-1,
\]

and append zero parts so that the partition in Note 1430 has length `N`:

\[
 \lambda_D=\left(
 {D\choose2}^{,1},{D-1\choose2}^{,2},\ldots,
 {2\choose2}^{,D-1},0^{,2D+1}
 \right).                                             \tag{1.1}
\]

Its size is `binom(D+2,4)`.  The factorial variables are the repeated
staircase multiset

\[
 X_D=(0^{D+1},1^D,2^{D-1},\ldots,D^1).               \tag{1.2}
\]

With `(x|a)^k=(x)_\underline{k}`, the residual is exactly

\[
             s_{\lambda_D}(X_D|a)=(-1)^{|\lambda_D|}\Psi_D.
                                                               \tag{1.3}
\]

These three pieces of data matter separately.  The fact that `a_r` is an
arithmetic progression does not make an arbitrary repeated `X_D` a
principal or vanishing-node specialization.

## 2. Why the factorial vanishing product does not apply

Molev--Sagan define, for a partition `rho` of length at most `N`,

\[
 a_\rho=(a_{\rho_1+N},a_{\rho_2+N-1},\ldots,a_{\rho_N+1}).     \tag{2.1}
\]

Their vanishing theorem evaluates `s_lambda(a_rho|a)` and gives the
diagonal product when `rho=lambda`.  For the present arithmetic sequence,
the entries of (2.1) are

\[
                   \rho_i+N-i,                         \tag{2.2}
\]

and are strictly decreasing:

\[
 (\rho_i+N-i)-(\rho_{i+1}+N-i-1)
                   =\rho_i-\rho_{i+1}+1\ge1.           \tag{2.3}
\]

By contrast, `X_D` contains repetitions of multiplicities
`D+1,D,...,1`.  Since a factorial Schur polynomial is symmetric in its
first variables, one may permute `X_D`, but no permutation removes those
repetitions.  Therefore

\[
                         X_D\ne a_\rho                 \tag{2.4}
\]

for every partition `rho` as soon as `D>=1`.  The empty partition at
`D=1` is a trivial value one, not a nontrivial instance of the product
formula.

At the diagonal vanishing node and `a_r=r-1`, the Molev--Sagan product is
the hook product

\[
              s_\lambda(a_\lambda|a)=H_\lambda
              =\prod_{(i,j)\in\lambda}h_{ij}.          \tag{2.5}
\]

Equation (2.4), not a missing normalization, is why (2.5) cannot be used
for `Psi_D`.

The shifted-Schur reformulation gives the same obstruction.  In the
present convention

\[
 s^*_\lambda(y_1,\ldots,y_N)
 =s_\lambda(y_1+N-1,y_2+N-2,\ldots,y_N|a).            \tag{2.6}
\]

If `X_D` came from evaluation at a partition `rho`, some ordering
`z_1,...,z_N` of `X_D` would satisfy

\[
                         z_i=\rho_i+N-i.               \tag{2.7}
\]

The right side is again strictly decreasing, impossible for a multiset
with repetitions.  Thus neither the factorial vanishing theorem nor the
shifted-Schur hook evaluation contains (1.3).

The relevant primary sources are:

* I. G. Macdonald, [*Schur Functions: Theme and Variations*, Section 6](https://www.mat.univie.ac.at/~slc/s/s28macdonald.pdf), for the factorial alternant and tableau definitions;
* A. Molev and B. Sagan, [*A Littlewood--Richardson Rule for Factorial Schur Functions*, Theorem 2.1](https://users.math.msu.edu/users/bsagan/Papers/Old/lrr-pub.pdf), for (2.1) and the vanishing product;
* A. Okounkov and G. Olshanski, [*Shifted Schur Functions*](https://arxiv.org/abs/q-alg/9605042), for the shifted specialization and its partition evaluations.

## 3. Ordinary hook-content specialization is different too

The ordinary principal specialization is

\[
 s_\lambda(1^N)=\prod_{(i,j)\in\lambda}
                      {N+j-i\over h_{ij}}.             \tag{3.1}
\]

It applies to the ordinary Schur polynomial, equivalently the top
homogeneous part obtained after setting all factorial parameters to zero.
Here the parameters are `a_r=r-1` and the variables are (1.2), so (3.1)
is not a specialization identity for (1.3).

The discrepancy is already exact at `D=2`:

\[
 \lambda_2=(1),\qquad
 \Psi_2=11,\qquad H_{\lambda_2}=1,\qquad
 s_{\lambda_2}(1^6)=6.                                \tag{3.2}
\]

At `D=3`, the three values are

\[
 \Psi_3=2030316=2^2\cdot3\cdot71\cdot2383,qquad
 H_{\lambda_3}=20,qquad s_{\lambda_3}(1^{10})=4752. \tag{3.3}
\]

There is also a useful factor-size obstruction.  For `lambda_D`, every
hook factor is at most

\[
       \lambda_1+\ell(\lambda)-1=D(D-1)-1,             \tag{3.4}
\]

and every numerator factor in (3.1) is at most

\[
                         N+\lambda_1-1=D(D+1).         \tag{3.5}
\]

At `D=3`, the primes `71` and `2383` exceed both standard bounds.  They
cannot arise from an omitted hook or content factor.

## 4. Exact symbolic comparison through `D=8`

The checker computes `Psi_D` from the integer confluent alternant, not
from floating-point evaluation.  To display the rapidly growing values
compactly, the table gives their decimal digit counts and exact residues
modulo `1000003`.  The last three columns are the standard vanishing hook
product, ordinary hook-content value, and its unreduced content numerator.

\[
\begin{array}{c|r|r|r|r|r}
D&\#\mathrm{digits}(\Psi_D)&\Psi_D\bmod 1000003&H_\lambda&s_\lambda(1^N)&
 \prod(N+j-i)\pmod {1000003}\\ \hline
1&1&1&1&1&1\\
2&2&11&1&6&6\\
3&7&30310&20&4752&95040\\
4&22&799414&382504&279070&71045\\
5&56&343912&637073&357036&313257\\
6&119&60039&69667&841229&724928\\
7&227&984773&318140&270032&722759\\
8&398&411940&252566&396582&828926
\end{array}                                             \tag{4.1}
\]

The `D=1` row is the empty-shape identity.  Every nonempty row `D=2,...,8`
differs from all three candidate products.  This finite table is only a
verification of the already exact parameter mismatch (2.4); it is not
being extrapolated into a classification of all possible product
identities.

## 5. Minimal exact algorithm when no product applies

Let

\[
 F_{k,p}(q)=\left({d\over dx}\right)^p
                    (x)_{\underline k}\big|_{x=q}.     \tag{5.1}
\]

It obeys the integer recurrence

\[
 F_{0,0}=1,\qquad F_{0,p}=0\ (p>0),
\]

\[
 \boxed{F_{k,p}(q)=(q-k+1)F_{k-1,p}(q)
                    +pF_{k-1,p-1}(q).}                \tag{5.2}
\]

For the mixed-radix degrees `k=i(D+1)+j` and columns `(p,q) in S_D`, form

\[
                         M_D=(F_{k,p}(q)).              \tag{5.3}
\]

Then the minimal exact determinant formula is

\[
 \boxed{\Psi_D={|\det M_D|\over V_D},}                \tag{5.4}
\]

where `V_D` is the explicit confluent Vandermonde factor of Note 1430.
Fraction-free Bareiss elimination evaluates (5.4) with exact integer
division and `O(N^3)` arithmetic operations.  For a single prime, the DVR
elimination of Note 1433 is preferable and gives

\[
                         v_p(\Psi_D)=v_p(\det M_D)-v_p(V_D).      \tag{5.5}
\]

Equations (5.2)--(5.5) are an algorithm, not a hook-content closed
product.

## 6. Consequence for the p-adic target

Because (1.3) is not a standard product specialization, the hook and
content factors provide no valuation formula for `Psi_D`.  In particular,
they do not imply

\[
 \log\gcd(Q_D,\Psi_D)=\log Q_D-O(D^3\log D).           \tag{6.1}
\]

The exact `D<=8` valuations in Note 1433 remain valid: at `D=8` only about
`11.4%` of `log Q_D` is cancelled, and the reduced denominator retains
more than `88%`.  That is finite evidence against a cubic collapse, not an
asymptotic disproof of (6.1).

The theorem-level verdict is therefore:

\[
 \boxed{\text{standard factorial-Schur specialization theorems neither
 give a product for }\Psi_D\text{ nor decide (6.1).}}   \tag{6.2}
\]

Until a new congruence, Smith-form theorem, or genuinely new product
identity is proved, the safe endpoint budget remains
`log Q_D=Theta(D^4 log D)`.  Claiming that (6.1) is false from `D<=8`
would be the same forbidden finite-data extrapolation as claiming it true.

`tools/check-factorial-schur-specialization-boundary.py` reconstructs
`lambda_D`, `X_D`, the canonical-node obstruction, the shifted-partition
obstruction, the three standard products, and the exact integer values of
`Psi_D` through `D=8`.
