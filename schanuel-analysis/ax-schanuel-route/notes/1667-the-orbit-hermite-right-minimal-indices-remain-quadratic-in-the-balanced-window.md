# Note 1667. Small orbit-Hermite right minimal indices stay quadratic in the balanced window

## 1. Question and answer

Let $K$ be a characteristic-zero field containing $\alpha$ and $b\ne0$, and put

\[
 A_{(n,t),(i,j)}(\Theta)
 = (i+j\alpha)^t b^{in}\Theta^{jn},
 \qquad
 \begin{matrix}
 0\le n<S,\quad 0\le t<T,\\
 0\le i,j<r.
 \end{matrix}
\]

This note asks whether passing from maximal minors to a primitive polynomial
kernel vector can collapse the $\Theta$-degree from the previously observed
$O(rS)$ scale to an additive $O(r+S)$ scale.

The present answer is negative evidence, not a theorem of impossibility.
Exact rational and finite-field computations of the right Forney indices show
that in the balanced window $S\asymp T\asymp r$, the first primitive kernel
vectors still have degree comparable with $rS$.  In the near-square family
$(S,T)=(r,r-1)$, the largest observed indices for $r=3,4,5,6$ are
$4,10,23,33$, respectively.  There is no observed additive collapse.

What is proved uniformly here is an equation-counting upper bound.  A matching
uniform lower bound for the structured matrix remains open.  The computations
must therefore not be promoted to a proof for a fixed algebraic
$(\alpha,b)$, much less to the selected-place estimate needed by the main
argument.

## 2. The right invariant to compute

Write $m=ST$, $N=r^2$, and suppose temporarily that $A$ has normal row
rank $m<N$.  Since $K[\Theta]$ is a principal ideal domain,
$\ker A$ is free of rank

\[
 k=N-m=r^2-ST.
\]

Choose a column-reduced right minimal basis $v_1,\ldots,v_k$, and let

\[
 \varepsilon_1\le\cdots\le\varepsilon_k
\]

be its column degrees.  These are the right minimal, or Forney, indices.  A
minimal vector is primitive: if all its entries had a nonconstant common
factor, division by that factor would produce a smaller kernel vector.
Consequently $\varepsilon_1$, rather than the degree of an arbitrarily chosen
maximal minor, is the correct test of the hoped-for primitive cancellation.

For $d\ge0$, define the truncated-kernel Hilbert function

\[
 h(d)=\dim_K\{v\in K[\Theta]^N:A v=0,\ \deg v\le d\}.
\]

The minimal-basis decomposition gives the exact identity

\[
 h(d)=\sum_{a=1}^k\max(0,d-\varepsilon_a+1). \tag{2.1}
\]

Thus the second differences of $h$ recover all the indices.  This avoids
inferring a kernel degree from one potentially nonminimal cofactor vector.

Computationally, $h(d)$ is obtained from the rank of the block-convolution
matrix for the coefficient equations in

\[
 A(\Theta)\sum_{\ell=0}^d v_\ell\Theta^\ell=0.
\]

## 3. A rigorous dimension upper bound

The row indexed by $(n,t)$ has degree at most $n(r-1)$.  Hence a vector of
degree at most $d$ produces at most

\[
 d+n(r-1)+1
\]

scalar coefficient equations in that row.  Summing over all rows gives at most

\[
 E(d)=ST(d+1)+R,
 \qquad
 R=T(r-1)\frac{S(S-1)}2. \tag{3.1}
\]

There are $r^2(d+1)$ unknown scalar coefficients.  Therefore

\[
 (r^2-ST)(d+1)>R
 \quad\Longrightarrow\quad
 h(d)>0. \tag{3.2}
\]

In particular, whenever $A$ has full normal row rank,

\[
 \boxed{
 \varepsilon_1\le
 \left\lfloor
 \frac{T(r-1)S(S-1)}{2(r^2-ST)}
 \right\rfloor .}
 \tag{3.3}
\]

This statement uses only linear algebra and is valid for the structured
matrix.  It is an upper bound, not a lower bound.  A cofactor construction
also gives the weaker but explicit bound $\varepsilon_1\le R$: choose a
nonzero full-row-rank minor and append one further column, then use the signed
maximal minors as a syzygy.

If $S\asymp T\asymp r$ and $ST/r^2$ stays away from both $0$ and $1$,
the right side of (3.3) is $O(rS)$.  Thus ordinary dimension counting is
consistent with the quadratic balanced scale and supplies no additive bound.

## 4. Audited small cases

The checker performs modular Gaussian elimination directly on the coefficient
convolution matrices and then verifies (2.1).  The main noncollision sample is
$(p,\alpha,b)=(1009,5,7)$.  It gives:

| $r$ | $S$ | $T$ | $k=r^2-ST$ | right minimal indices |
|---:|---:|---:|---:|:---|
| 3 | 2 | 2 | 5 | $0,1,1,1,1$ |
| 3 | 3 | 2 | 3 | $3,3,4$ |
| 4 | 3 | 3 | 7 | $3,3,3,3,3,4,4$ |
| 4 | 4 | 3 | 4 | $9,9,10,10$ |
| 5 | 4 | 4 | 9 | $8,8,8,8,8,8,8,8,8$ |
| 5 | 5 | 4 | 5 | $18,18,18,23,23$ |
| 5 | 3 | 5 | 10 | $5,5,5,5,5,5,5,5,5,5$ |

The cases $(r,S,T)=(3,2,2),(3,3,2),(4,4,3)$ were also recomputed over
$\mathbb Q$ at $(\alpha,b)=(2/7,3)$, with exactly the same index lists.
This is an exact rational calculation, but it is still only a specialization.

An extended modular run at

\[
 (r,S,T,p,\alpha,b)=(6,6,5,1009,2,3)
\]

finds

\[
 h(31)=0,\qquad h(32)=1,\qquad h(33)=7,
\]

and hence the six indices

\[
 32,33,33,33,33,33.
\]

This specialization has frequency collisions modulo $p$, so its role is
only diagnostic; notably, even this degeneration does not create an additive
degree vector.

## 5. Specialization dependence is real

At $(r,S,T)=(4,4,3)$, the collision-prone sample
$(p,\alpha,b)=(101,2,3)$ gives

\[
 9,9,9,9
\]

instead of $9,9,10,10$.  Thus the indices are not determined by
$(r,S,T)$ alone.  They can drop on algebraic specialization loci.
For the actual problem $\alpha$ is irrational, so the frequencies
$i+j\alpha$ are distinct, but distinctness alone has not been proved to
exclude every other rank-drop locus involving $b$.

A nonzero minor after reduction modulo a good prime proves that the
corresponding universal minor is not the zero polynomial in formal parameters.
It does not prove that this minor is nonzero at the fixed algebraic parameters
of the Schanuel problem.  Conversely, a modular rank drop may be purely a bad
specialization.  These are the exact logical limits of the experiment.

## 6. What can and cannot be concluded

The data rule out the naive expectation that taking a primitive kernel vector
automatically removes the $rS$ degree layer.  In the balanced samples the
primitive minimum itself remains quadratic in the one-dimensional scale.
This makes a universal $O(r+S)$ Popov-basis shortcut implausible.

It does **not** establish a uniform lower bound

\[
 \varepsilon_1\ge c rS,
\]

because such a statement requires symbolic control of every truncated
convolution minor, or an equivalent predictable-degree theorem adapted to
the products $jn$.  The only unconditional lower bound presently proved in
full generality is the tautological $\varepsilon_1\ge0$.  For any fixed
$(r,S,T,\alpha,b)$, a nonzero full-column minor of the truncated convolution
matrix certifies $\varepsilon_1>d$; the checker supplies such certificates
only through exact rank computations in its listed specializations.

Most importantly, even a future proof that
$\varepsilon_1\asymp rS$ would only price polynomial-kernel normalization.
It would not yield the analytic-arithmetic estimate

\[
 -\log|G_s(\theta)|
 \le C_0\bigl(B_s+q_s^2\log(q_s+2)\bigr)+O_S(s)
\]

required after Note 1663.  The selected-place problem therefore remains open.

## 7. Reproducibility

Run

```text
python tools/check-orbit-hermite-minimal-indices.py
```

for the finite-field table, the exact rational checks, the Hilbert-function
reconstruction, and the dimension-counting inequality.  The larger
$r=6$ calculation is deliberately optional:

```text
python tools/check-orbit-hermite-minimal-indices.py --extended
```

The extended run takes roughly one minute on the current machine.

Schanuel's conjecture is not proved here.
