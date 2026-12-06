# Note 1842. Prefix-kernel volume is promising but needs a balanced primitive basis

## 1. Verdict

Let \(C=C_{D,T}\) be the factorially normalized endpoint jet matrix and

\[
 L_{D,T}=\ker_{\mathbf Z}C,
 \qquad N=D^2,qquad q=N-T.                         \tag{1.1}
\]

Note 1839 constructs a saturated basis at every jet prefix, but the
generic LLL theorem loses an additive \(O(q)\) in logarithmic height.
This is unusable when

\[
 D\log D=o(T)\ll D^2,qquad q\sim D^2\gg T.        \tag{1.2}
\]

The exact Gram audit gives a sharper decomposition of the missing
theorem.

1. The kernel volume is the Euclidean norm of the primitive maximal-minor
   vector.  Finite proxies are consistent with
   \(\log\det L=O(T^2)\).  Such a theorem would make the geometric-mean
   cost \((\log\det L)/q=o(T)\) throughout (1.2).
2. A basis height is not controlled by volume alone.  For a primitive
   basis \(B=(b_1,\ldots,b_q)\), its exact excess over geometric mean
   splits into an orthogonality defect and a row-length spread.
3. On the scalable proxies \(T=\lfloor D^{3/2}\rfloor\), an explicit LLL
   basis has small aggregate defect and moderate spread.  This is
   evidence for a special balanced-basis theorem, not a consequence of
   standard LLL.
4. Pairwise near-orthogonality and Gram diagonal dominance are false
   proof targets: strict diagonal dominance already fails at
   \((D,T)=(4,8)\), and the failure ratio grows past \(9\) by
   \((8,22)\).

Thus the route has reduced to two structural estimates: an
\(O(T^2)\) primitive-Pluecker norm bound and a primitive basis whose
average Gram defect and log-length spread are \(o(T)\).  Neither estimate
is presently proved uniformly.

## 2. Exact primitive-Pluecker identity

Let \(\Delta_T(C)\) be the gcd of the \(T\times T\) minors of \(C\).
For a column set \(S\) of size \(T\), put

\[
 p_S={\det C_S\over\Delta_T(C)}\in\mathbf Z.       \tag{2.1}
\]

The vector \((p_S)_S\) is the primitive Pluecker vector of the rational
row space.  Cauchy--Binet and orthogonal-complement duality give the
exact identities

\[
 \boxed{
 \det L={\sqrt{\det(CC^{\mathsf T})}\over\Delta_T(C)}
       =\left(\sum_{|S|=T}p_S^2\right)^{1/2}.}      \tag{2.2}
\]

This is stronger than a Hadamard entry bound: the large common Smith
content has already been removed.

It also gives a rigorous lower bound for the last successive minimum.
If \(v_1,\ldots,v_q\in L\) are independent and
\(\|v_i\|_\infty\le H\), their span has index at least one in \(L\), so

\[
 \det L
 \le\prod_i\|v_i\|_2
 \le(DH)^q.
\]

Therefore

\[
 \boxed{
 \log\lambda_q^{(\infty)}(L)
 \ge {\log\det L\over q}-\log D.}                 \tag{2.3}

\]

This lower bound must not be confused with the height of an LLL basis.
The latter is an explicit upper bound for a saturated-basis problem;
(2.3) applies to every set of \(q\) independent vectors.

## 3. A sufficient primitive-minor theorem

Equation (2.2) isolates a concrete determinant target.  If

\[
 \max_{|S|=T}|p_S|\le\exp(CT^2+o(T^2)),            \tag{3.1}

then

\[
 \log\det L
 \le CT^2+{1\over2}\log{D^2\choose T}+o(T^2).
\tag{3.2}

In the range \(D\ll T\ll D^2\),

\[
 \log{D^2\choose T}
 \le T\log{eD^2\over T}=o(T^2),                  \tag{3.3}

so (3.1) proves

\[
 {\log\det L\over q}
 =O\left({T^2\over D^2}ight)=o(T).              \tag{3.4}

This explains precisely why an \(O(T^2)\), rather than the generic
\(O(T^2\log T)\), primitive-minor estimate matters.  It also links the
volume problem back to the all-depth Ferrers determinant work: the
required object is the **primitive** minor \(p_S\), after common Smith
content, not the raw Wronskian determinant.

No estimate (3.1) is asserted here.  The finite data below identify it
as a plausible exact target.

## 4. Exact balance ledger for a primitive basis

For a primitive basis \(B=(b_1,\ldots,b_q)\) of \(L\), define

\[
 \eta(B)=\log{\prod_i\|b_i\|_2\over\det L}\ge0    \tag{4.1}

and

\[
 \sigma(B)=max_i\log\|b_i\|_2-min_i\log\|b_i\|_2.
\tag{4.2}

The first is the logarithmic Hadamard or orthogonality defect; the
second measures imbalance among the basis rows.  Since

\[
 {1\over q}\sum_i\log\|b_i\|_2
 ={\log\det L\over q}+{\eta(B)\over q},            \tag{4.3}

one has the exact elementary bound

\[
 \boxed{
 \max_i\log\|b_i\|_\infty
 \le {\log\det L\over q}+{\eta(B)\over q}+\sigma(B).}
\tag{4.4}

Consequently (3.1), together with a primitive basis satisfying

\[
 {\eta(B)\over q}=o(T),\qquad \sigma(B)=o(T),       \tag{4.5}

would prove the desired \(\exp(o(T))\) saturated basis in (1.2).
For the weaker analytic threshold, the sum of the three right-hand
terms in (4.4) must be less than
\(2\log(1+\sqrt2)T\).

This criterion is substantially sharper than asking for a small
condition number or invoking generic LLL.  It permits many moderately
correlated rows, provided their aggregate volume defect and length
spread have the required scale.

## 5. Scalable finite proxies

The table uses \(T=\lfloor D^{3/2}\rfloor\), so \(q\) remains a positive
fraction of \(D^2\).  These small values do not realize the full
asymptotic separation \(D\log D=o(T)\); they are scalable proxies for
the underdetermined geometry.

The displayed basis is an exact saturated LLL basis.  The volume,
defect, spread, and all kernel equations are computed exactly; only the
printed logarithms are decimal approximations.

\[
\begin{array}{c|c|c|c|c|c|c|c}
D&T&q&\log\det L/T^2&(\log\det L/q)/T&
\log H/T&\eta/(qT)&\sigma/T\\ \hline
4&8&8&0.381&0.381&0.618&0.007&0.342\\
5&11&14&0.449&0.353&0.449&0.009&0.184\\
6&14&22&0.502&0.320&0.593&0.021&0.322\\
7&18&31&0.552&0.320&0.620&0.024&0.347\\
8&22&42&0.592&0.310&0.564&0.031&0.282
\end{array}                                        \tag{5.1}
\]

Several distinctions are important.

* The column \((\log\det L/q)/T\) is a geometric-mean scale, not an
  upper bound for \(\lambda_q\).
* The column \(\log H/T\) is a rigorous explicit basis upper bound, not
  an exact minimum when \(q>1\).
* The very small \(\eta/(qT)\) shows that aggregate nonorthogonality is
  not currently the dominant finite cost.  The row-length spread is
  larger and must be controlled in a proof.
* The determinant lower bound (2.3), divided by \(T\), is smaller by
  \((\log D)/T\).  It does not certify that the displayed basis is
  optimal.

Thus the table supports the two-part target (3.1), (4.5), while proving
neither asymptotic statement.

## 6. Simple orthogonality claims fail

Let \(G=BB^{\mathsf T}\).  Strict row diagonal dominance would require

\[
 \sum_{j\ne i}|G_{ij}|<G_{ii}\quad\text{for every }i. \tag{6.1}

For the same reduced bases, the maximum ratio of the left side to the
right side is

\[
\begin{array}{c|ccccc}
(D,T)&(4,8)&(5,11)&(6,14)&(7,18)&(8,22)\\ \hline
\max_i\sum_{j\ne i}|G_{ij}|/G_{ii}
&1.94&3.14&5.48&7.69&9.89.
\end{array}                                        \tag{6.2}

Therefore neither Gershgorin diagonal dominance nor a claim that all
pairwise correlations are tiny can prove (4.5).  The favorable feature
is aggregate determinant balance after basis reduction, not entrywise
orthogonality.

This is also a warning against reading LLL output as a theorem.  Standard
LLL inequalities allow exponentially bad defect and length spread in
the rank \(q\).  Since \(q\gg T\), those inequalities do not imply
(4.5), even though the endpoint samples are much better.

## 7. Next exact target

The remaining uniform prefix theorem can now be stated without reference
to an algorithm:

> For every relevant prefix \(T\) in (1.2), prove (3.1) for the
> primitive endpoint Pluecker coordinates and construct a primitive
> basis satisfying (4.5).

A plausible route is block reduction by total-order layers.  It would
need two estimates absent from generic LLL:

1. each block replacement changes primitive Pluecker height by at most
   \(\exp(O(T\,\Delta r))\), summing to \(O(T^2)\);
2. the block basis can be chosen with log-length spread
   \(O(D\log D)=o(T)\), while its average Gram defect is also \(o(T)\).

The exact identities (2.2) and (4.4) show that these two estimates are
sufficient.  The diagonal-dominance counterexample (6.2) shows why a
weaker pairwise argument is unlikely to work.

## 8. Reproducibility

Run

```text
python tools/check-prefix-kernel-gram-balance.py
```

The checker verifies the primitive Pluecker identity exactly, the
determinant lower bound for independent vectors, the balance ledger
(4.4), the proxy table, and the failure of diagonal dominance.  It makes
no claim that LLL proves (3.1) or (4.5).
