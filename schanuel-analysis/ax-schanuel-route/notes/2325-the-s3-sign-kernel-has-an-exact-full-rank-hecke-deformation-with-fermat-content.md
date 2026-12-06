# The S3 sign kernel has an exact full-rank Hecke deformation with Fermat content

Note 2324 asks for an arithmetic deformation that is nonsingular over the
rationals but reduces to the target sign projector modulo selected primes.
The rank-theoretic part of that construction is supplied exactly by the
Iwahori--Hecke algebra of `S_3`.

## 1. Hecke deformation

Let the two generators satisfy the braid relation and
\[
 (T_s-1)(T_s+q)=0,
 \qquad (T_t-1)(T_t+q)=0.                            \tag{1}
\]
A two-dimensional standard model is
\[
 T_s=\begin{pmatrix}-q&1\\0&1\end{pmatrix},
 \qquad
 T_t=\begin{pmatrix}1&0\\q&-q\end{pmatrix}.         \tag{2}
\]
Define the deformed target operator
\[
 A(q)=I-T_s+2T_t.                                    \tag{3}
\]

On the three irreducible Hecke modules its determinant factors are
\[
 \begin{array}{c|c}
 \text{module}&\det A(q)\\\hline
 \text{trivial}&2\\
 \text{sign}&1-q\\
 \text{standard}&-2q(q+2).
 \end{array}                                         \tag{4}
\]
At `q=1`, (4) specializes to the ordinary `S_3` operator of Note 2324.
For every positive rational `q != 1`, all three factors are nonzero.

## 2. Determinant on the degree-m block

Let `a_m,b_m,c_m` be the trivial, sign, and standard multiplicities in
`Sym^m`.  Character theory gives
\[
 \det A_m(q)
 =2^{a_m}(1-q)^{b_m}[-2q(q+2)]^{c_m},                \tag{5}
\]
where
\[
 b_m={m+1-3\epsilon_2(m)+2\epsilon_3(m)\over6}
 ={m\over6}+O(1).                                    \tag{6}
\]
Thus the entire characteristic-zero rank defect has become the explicit
factor `(1-q)^{b_m}`.

## 3. Fermat specialization

For a prime `p=2m+1` with `p` not dividing 6, take
\[
 q_m=6^{2m}=6^{p-1}.                                 \tag{7}
\]
Then `q_m != 1` over the rationals, while Fermat gives
\[
 v_p(1-q_m)\ge1.                                     \tag{8}
\]
Consequently
\[
 \boxed{v_p(\det A_m(q_m))\ge b_m.}                 \tag{9}
\]
For `p=7,11 mod 24`, this Hecke rank loss occurs on exactly the same prime
classes as the two modular-orbit cancellations of Note 2323.

The choice of base 6 is not artificial: the five dilogarithm sheets already
carry powers of 2 and 3.  Hence (7) uses the existing endpoint-height scale
rather than introducing a new prime denominator.

## 4. Remaining analytic realization

Equations (5)--(9) solve the abstract finite-state deformation problem, but
not yet the moment problem.  It remains to realize the matrices (2) by
integer row/column operations on the five-sheet Cauchy kernel so that:

* the `O(3)` block realizes `A_m(q_m)`;
* the CM block and cusp share its `(1-q_m)^{b_m}` content;
* the real-place determinant retains contraction after the factors
  `q_m=6^{2m}` are cleared.

This is now a concrete intertwining problem between the Burau matrices (2)
and the diagonal sheet conjugations of Note 2259, rather than an unspecified
theta lift.

Checker: `tools/check-note2325-hecke-deformed-sign-projector.py`.

