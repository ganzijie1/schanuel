# Note 2175. Conjugate-tuple labels give analytic collisions but no theta--Smith coupling

## 1. Authoritative matrix interface

The actual matrix of Chudnovsky--Chudnovsky,
*Linear forms in logarithms of algebraic numbers and the rank of conjugate
tuples* (arXiv:2611.39117), has entries
\[
 [t^\lambda u^\beta]\prod_j(b_{c,j}(1+t_j))^{h_j}
 \prod_i\left(u_i+G_i(t_k)-\sum_{j<k}r_{i,j}G_i(t_j)\right)^{\gamma_i}.
                                                               \tag{1.1}
\]
At an embedding, the labelled logarithms are
\[
 Y_c=Y^0_{\mu(c)}+s_cL.                                  \tag{1.2}
\]
For the exact linear forms \(\ell_i^*(L)=0\), Lemma 12.1 of that paper
rewrites every selected entry as
\[
 \boxed{
 e^{h\cdot Y^0_{\mu(c)}}
 [t^\lambda]f_{a,P}(s_cL+\log(1+t)).}                    \tag{1.3}
\]

## 2. What labels actually do

In the Taylor expansion used by Lemma 12.2, the coefficient row belonging
to Taylor index (p) is
\[
 \boxed{\bigl(e^{h\cdot Y^0_\mu}c_p(a,P)\bigr)_P.}       \tag{2.1}
\]
It depends on the group ((\mu,a,p)), but not on (s_c).  The integer
(s_c) occurs only in the analytic row test
\[
 [t^{\lambda-\ell e_0}]
 \prod_t\left({s_cL_t+\log(1+t_t)\over R}\right)^{p_t}.
                                                               \tag{2.2}
\]
Repeated coefficient rows vanish in the determinant, producing the
labelled collision gain
\[
 \exp\left(-{\log2\over8}
 \sum_\kappa n_\kappa^{(k+2)/(k+1)}+\text{controlled costs}\right). \tag{2.3}
\]

Thus labels have two precise effects:

1. a columnwise algebraic factor (e^{h\cdot Y^0_\mu}), charged by the
   ordinary number-field height ledger;
2. an analytic collision partition by ((\mu,a)).

They do **not** identify the two Hasse coordinates supporting a cleared
theta row ((Q,p)), do not impose a nilpotent companion relation on those
coordinates, and do not force any maximal minor to contain (Q).

## 3. No label-generated CTCD

Let (R_K) be the raw theta coefficient matrix of Note 2174.  Tensoring
or diagonally scaling its columns by label factors preserves the fact that
its Smith factors over the tangent coefficient ring are all units: the
minor selecting the (p)-coordinate in every primitive pair remains
available whenever (p) is a unit at a prime dividing (Q).  Grouping
rows by ((\mu,a,p)) removes repeated **analytic coefficient rows**, but
does not remove this arithmetic minor.

Consequently the following hoped-for implication is false at the level of
the reference construction:
\[
 \text{fewer labels}
 \quad\not\Longrightarrow\quad
 Q^{\delta K}\mid\Delta_{\max}(\text{theta--label block}). \tag{3.1}
\]
Any CTCD must come from an additional nonseparable operator/column
constraint not present in Lemmas 12.1--12.2.  It cannot be attributed to
the conjugate labels themselves.

## 4. Correct use of the reference theorem

The reference determinant remains essential, but on the analytic side:
its labelled collision constant (c_0=\log2/8), all-embedding center
supply and arithmetic lower bound are already proved.  The nonlinear
relation packet must therefore be attached in one of two ways:

1. construct a genuinely coupled operator column module whose theta
   coordinate alternative is absent before labels are introduced; or
2. retain the critical arithmetic equality and prove that equality in the
   full collision/Pluecker comparison places the interpolation point in a
   proper exceptional subvariety, then use Ax--Schanuel to classify that
   subvariety as a torus coset/translation stabilizer and descend the
   minimal counterexample.

The second option now matches the stated geometric strategy more closely.
The immediate target is an **equality-to-exceptional-locus theorem** for
the combined relation/Cayley determinant, not another label-counting or
fixed-prime divisor estimate.

Reference: <https://arxiv.org/html/2611.39117>, especially equations
(11.2), (12.2)--(12.3) and Lemmas 12.1--12.2.

Run

    python tools/check-note2175-labels-no-theta-smith.py

