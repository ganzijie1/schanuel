# Note 1575. All linear amplitude--frequency weights either stay large or land in low-contact pivots

Note 1572 left one possible escape: refine remaining amplitude depth by a
frequency weight, so that the leading symbol of \(U_1\) uses only a small
subset of the distinct torus characters.  This note classifies every linear
weight

\[
                         \omega_{\alpha,\beta}(s,k,i)
                         =\alpha(D-i)+\beta k.                       \tag{1.1}
\]

There is one apparently viable sign choice.  It makes the complete prefix
linear-sized, but its selected coordinates form an explicit factorial
triangular pivot block of the *low* contact rows.  Hence no leading remainder
survives.  The other sign choices are already too large or fail to lower
translation.  This closes the linear-weight escape without returning to the
old quotient or mapping-cone constructions.

Throughout, “leading” means maximal \(\omega_{\alpha,\beta}\).  Reversing
all signs gives the equivalent minimum convention.

## 1. Exact feasibility conditions

Translation sends

\[
                         e_{s,k,i}^*\longmapsto e_{s,k,i+1}^*
\]

in its first off-diagonal term.  Its weight change is

\[
 \omega(s,k,i+1)-\omega(s,k,i)=-\alpha.                            \tag{1.2}
\]

Therefore translation leakage strictly drops filtration if and only if

\[
                              \boxed{\alpha>0.}                     \tag{1.3}
\]

For fixed \(U_r\), the remaining depth \(D-r\) is constant and the support is

\[
                         0\le k\le s\le D-r.                        \tag{1.4}
\]

The frequency term gives three cases.

1. If \(\beta=0\), every node in (1.4) is leading.  There are
   \({D-r+2\choose2}=\Theta(D^2)\) characters.
2. If \(\beta<0\), the leading face is \(k=0\), with
   \(s=0,\ldots,D-r\).  One row uses \(D-r+1=O(D)\) characters, but the
   disjoint leading faces of \(U_1,\ldots,U_R\) contain
   \(\sum_{r\le R}(D-r+1)=\Theta(DR)=\Theta(D^2)\) coordinates.
3. If \(\beta>0\), the unique leading node is

   \[
                         (s,k,i)=(D-r,D-r,r).                        \tag{1.5}
   \]

   Thus the whole prefix has exactly \(R=O(D)\) leading characters.

Consequently

\[
               \boxed{\alpha>0,\quad\beta>0}                       \tag{1.6}
\]

is the only linear-weight chamber with strictly lower translation leakage
and a linear-sized leading symbol for the complete current prefix.

## 2. A terminal order ideal containing the prefix is still cubic

The chamber (1.6) does not make the corresponding *order ideal* small.  Put

\[
 a=D-w=i,\qquad b=w-k,
\]

or, equivalently, parameterize a cell below the global maximum by
\[
 w=D-a,\qquad k=D-a-b.
\]

There are \(b+1\) choices of \(s\) between \(k\) and \(w\), and the weight
deficit from the global maximum is

\[
                         (\alpha+\beta)a+\beta b.                    \tag{2.1}
\]

The leading node (1.5) for \(U_r\) has \(a=r,b=0\), hence deficit
\((\alpha+\beta)r\).  Any terminal cap containing all \(r\le R\) must use
height at least \((\alpha+\beta)R\).  It then contains every pair
\(a+b\le R\), because

\[
 (\alpha+\beta)a+\beta b
 \le(\alpha+\beta)(a+b).
\]

Therefore its dimension is at least

\[
 \sum_{a+b\le R}(b+1)={R+3\choose3}=\Theta(D^3).                    \tag{2.2}
\]

This lower bound is independent of the ratio \(\beta/\alpha\), even if the
weights are allowed to depend on \(D\).  Thus only the non-order-ideal
selection of the \(R\) lines in (1.5) remains potentially useful.

For \(\beta<0\), a cap containing the leading \(k=0\) face through \(r=R\)
contains at least the cells \(a=0,\ldots,R,\ k=0\), with all
\(0\le s\le D-a\).  Its dimension is at least

\[
 \sum_{a=0}^{R}(D-a+1)=\Theta(DR)=\Theta(D^2).                      \tag{2.3}
\]

## 3. The linear-sized selection is a low-contact pivot block

Take the only viable chamber (1.6), and let \(C_r\) be the selected column
in (1.5).  Restrict the low Ferrers evaluation rows \(K^q\),
\(1\le q\le R\), to these columns.  Note 1509 gives

\[
 M_{q,r}=
 \begin{cases}
 {q!\over(q-r)!}(D-r)^{q-r},&q\ge r,\\
 0,&q<r.
 \end{cases}                                                        \tag{3.1}
\]

This matrix is lower triangular with diagonal \(r!\).  Hence

\[
                              \boxed{\det M=\prod_{r=1}^{R}r!\ne0.} \tag{3.2}
\]

All these rows are genuinely low: \(q\le R<T\).  Thus the low contact space
already surjects onto the entire \(R\)-dimensional leading selection.  After
imposing the contact equations, no nonzero leading remainder remains there.

The failure begins in the first nonvacuous prefix:

\[
 D=5,\qquad R=1,\qquad C_1=(4,4,1),\qquad\det M=1.                  \tag{3.3}
\]

This is not a large-degree capacity problem; it is a unit pivot.

## 4. The negative-frequency face is also entirely low

For completeness, suppose \(\beta<0\).  At fixed \(r\), its leading columns
are

\[
                         (s,0,r),\qquad0\le s\le D-r.               \tag{4.1}
\]

Use the rows \(K^rS^v\), \(0\le v\le D-r\).  Their restriction is

\[
                         r!\,s^v.                                  \tag{4.2}
\]

This is \(r!\) times the Vandermonde matrix on
\(0,1,\ldots,D-r\), hence invertible.  Since \(r+v\le D<T\) for
\(D\ge4\), every row in (4.2) is low.  Therefore even the quadratic
negative-frequency leading face is completely consumed by low-contact
pivots.

## 5. Linear-weight no-go

Combining the preceding sections gives the all-parameter statement:

> **LINEAR FREQUENCY-WEIGHT NO-GO.**  No weight
> \(\alpha(D-i)+\beta k\) simultaneously
> 1. makes translation leakage strictly lower filtered;
> 2. leaves an \(O(D)\) leading packet for the full current prefix; and
> 3. leaves a nonzero leading remainder after the low contact equations.

The obstruction is classified exactly:

\[
\begin{array}{c|c}
\text{parameter chamber}&\text{failure}\\ \hline
\alpha\le0&\text{translation does not strictly lower filtration}\\
\alpha>0,\ \beta=0&\text{one prefix row has }\Theta(D^2)\text{ characters}\\
\alpha>0,\ \beta<0&\text{full prefix is }\Theta(D^2)\text{ and low-pivoted}\\
\alpha>0,\ \beta>0&\text{prefix is }O(D)\text{ but has determinant }\prod r!.
\end{array}                                                        \tag{5.1}
\]

This theorem concerns linear weights in the declared variables.  A nonlinear
frequency boundary or a weight involving both \(k\) and \(s-k\) could select
a different sparse set, but it must avoid the same Hermite evaluation
pivots and would require a new arithmetic normality theorem.

No Schanuel conclusion follows.

The checker tools/check-linear-frequency-weight-no-go.py verifies the
factorial triangular minors, the negative-face Vandermonde minors, the cap
lower bounds, and the minimal \(D=5\) failure.
