# Note 1627. The multicenter Kummer norm multiplies the Waldschmidt deficit

## 1. The proposed rational centers

Fix the Gel'fond--Schneider number

\[
 \theta=\beta^\alpha,qquad
 q_j=1+{j\over Q},qquad
 z=\theta^{1/Q},qquad \theta^{q_j}=\theta z^j.        \tag{1.1}
\]

Let $J\subset\{0,\ldots,Q-1\}$ be a nonempty set of selected numerators,
and let

\[
 0\ne F_j(T)\in K[T],qquad
 D_j=\deg F_j,qquad h_j=\log\|F_j\|_1,               \tag{1.2}
\]

where $K$ is a fixed number field containing the fixed algebraic data.  More
precisely, after one fixed-field denominator clearing, $\|F_j\|_1$ denotes
the maximum coefficient $L^1$ norm over all embeddings of $K$, enlarged to
be at least one; the denominator contribution is included in $h_j$.  This
is the global budget needed when the final coefficient norm is taken.
Suppose interpolation gives

\[
                         S_j=-\log|F_j(\theta^{q_j})|. \tag{1.3}
\]

The question is whether these selected small values can be converted into
one polynomial small value at $\theta$, to which the measure in Note 1622
applies, with a net positive exponent.

## 2. First reduce the Kummer denominator

Put

\[
 g=\gcd\bigl(Q,\{j:j\in J,\ D_j>0\}\bigr),qquad
 Q'={Q\over g},qquad j'={j\over g}.                  \tag{2.1}
\]

The convention is $g=Q$ if only $j=0$ occurs.  Set $w=z^g$; then

\[
                    w^{Q'}=\theta,qquad
                    \theta^{q_j}=\theta w^{j'}.       \tag{2.2}
\]

Thus $Q'$ is the true common denominator and the true Kummer orbit length.
Using all $Q$ roots without this reduction merely repeats every reduced
conjugate $g$ times.  For a consecutive grid containing $j=1$, one has
$g=1$ and $Q'=Q$, so all other $Q-1$ roots are genuinely present.

## 3. Exact norm, degree, and height

Form

\[
 B(Y,W)=\prod_{j\in J}F_j(YW^{j'}),qquad
 R_J(Y)=\operatorname {Res}_W(W^{Q'}-Y,B(Y,W)).       \tag{3.1}
\]

Since $W^{Q'}-Y$ is monic,

\[
 R_J(Y)=\prod_{k=0}^{Q'-1}prod_{j\in J}
 F_j\bigl(Y\zeta_{Q'}^{,kj'}W^{j'}\bigr),qquad
 W^{Q'}=Y.                                             \tag{3.2}
\]

The expression is invariant under $W\mapsto\zeta_{Q'}W$ and therefore
lies in $K[Y]$.  Its degree is not merely bounded but, when $D_j$ denotes
the actual degree, is exactly

\[
 \boxed{E_J:=\deg_YR_J=\sum_{j\in J}(Q'+j')D_j.}      \tag{3.3}
\]

Indeed, the product of all leading monomials has $Y$-degree
$\sum_j(Q'+j')D_j$ and nonzero coefficient; every other choice has smaller
degree.

There is also a sharper height estimate than a generic Sylvester
determinant bound.  Substitution by $YW^{j'}$ does not change coefficient
$L^1$ norm, multiplication is submultiplicative, and each root of unity
has modulus one.  Reducing powers $W^{mQ'}$ to $Y^m$ can merge
coefficients but cannot increase their $L^1$ sum.  Hence

\[
 \boxed{\log\|R_J\|_1\le Q'\sum_{j\in J}h_j.}         \tag{3.4}
\]

For $K\ne\mathbf Q$, the coefficient norm of Note 1622 multiplies (3.3)
and (3.4) only by constants depending on $[K:\mathbf Q]$ and adds a fixed
linear denominator allowance.  It does not alter any exponent below.

## 4. The selected factor and every other root

At $Y=\theta$ and at the selected root $W=w$, the $k=0$ factor in (3.2)
is

\[
                       \prod_{j\in J}F_j(\theta^{q_j}),
\]

and contributes $\sum_jS_j$.  Put

\[
 \ell_\theta=\log^+|\theta|,qquad
 A=\sum_jD_j,qquad H=\sum_jh_j.                     \tag{4.1}
\]

Every other root has the same modulus as the selected root, so

\[
 \log^+\left|F_j(\theta\zeta_{Q'}^{,kj'}w^{j'})\right|
 \le h_j+D_j\left(1+{j'\over Q'}\right)\ell_\theta.  \tag{4.2}
\]

There are exactly $Q'-1$ such roots.  Therefore the complete
archimedean loss is

\[
 L_{\rm oth}=(Q'-1)\sum_{j\in J}
 \left[h_j+D_j\left(1+{j'\over Q'}\right)\ell_\theta\right], \tag{4.3}
\]

and

\[
 -\log|R_J(\theta)|\ge \sum_jS_j-L_{\rm oth}.         \tag{4.4}
\]

Since $0\le j'<Q'$, a convenient safe form is

\[
                 L_{\rm oth}\le(Q'-1)(H+2A\ell_\theta). \tag{4.5}
\]

This is the loss omitted if one keeps only the distinguished analytic
branch of the Kummer cover.

## 5. Waldschmidt's measure after the Kummer norm

Applying Note 1622 to the nonzero polynomial $R_J$ yields the sufficient
condition

\[
 \boxed{
 \sum_{j\in J}S_j>
 L_{\rm oth}+{\cal M}_{\theta,K}
 \left(E_J,Q'H+O_K(E_J)\right).}                      \tag{5.1}
\]

The exact inputs satisfy

\[
 Q'A\le E_J<2Q'A,qquad h(R_J)\le Q'H+O_K(E_J).       \tag{5.2}
\]

At polynomial height scales, the available measure in Note 1622 therefore
charges

\[
 {\cal M}_{\theta,K}
 \asymp_{\rm priced\ scale}
 {E_J^3(Q'H+E_J)\over\log(E_J+2)}.                    \tag{5.3}
\]

Keeping only the height part already gives the cost scale

\[
                     {Q'^4A^3H\over\log(Q'A+2)}.      \tag{5.4}
\]

This is a cost of the proved upper-bound function used in (5.1), not a
claim that the true value $|R_J(\theta)|$ always attains that scale.

## 6. Comparison with the most favorable interpolation budget

A shared Hermite--Pade construction with total effective degree $A$ has at
most quadratically many independent coefficient conditions.  Give it the
optimistic smallness envelope

\[
                         \sum_jS_j=O(A^2H).            \tag{6.1}
\]

This already lets every unit of arithmetic height pay for every available
quadratic contact.  Since

\[
 \sum_jD_j^2h_j\le A^2H,                               \tag{6.2}
\]

the same envelope also covers the unrealistically favorable alternative
in which every center receives its own independent polynomial.

Comparing (5.4) and (6.1) gives

\[
 {\text{Waldschmidt--Kummer cost}\over
  \text{optimistic selected gain}}
 \gg_{\rm scale}{Q'^4A\over\log(Q'A+2)}.               \tag{6.3}
\]

Thus the Kummer step does not recover the missing $A/\log A$ from Note
1622.  It multiplies that deficit by essentially the fourth power of the
true denominator.  The extra-root term (4.3) is an additional loss and was
not even needed to obtain (6.3).

There are two ways to package several centers:

1. norm every $F_j$ separately and apply the measure separately;
2. multiply the centers first and use the common norm (3.1).

The first has, for a center of reduced denominator $Q_j$, cost ratio at
least of scale

\[
                         {Q_j^4D_j\over\log(Q_jD_j+2)}. \tag{6.4}
\]

The second cubes the sum of the degrees and is never better at the exponent
level; for $M$ comparable centers with degree $D$ and height $h$, it costs
on the scale

\[
 {Q'^4M^4D^3h\over\log(Q'MD+2)},qquad
 \sum_jS_j=O(MD^2h),                                  \tag{6.5}
\]

leaving a ratio $Q'^4M^3D/\log(Q'MD)$.  More centers therefore worsen,
rather than amortize, the cubic degree charge.

## 7. No positive parameter region from the present ingredients

For $Q'=1$, there is no nontrivial Kummer orbit and (6.3) reduces to the
original $A/\log A$ deficit of Note 1622.  For every $Q'\ge2$, the deficit
is strictly worse.  In the consecutive grid $j=0,1,\ldots,M-1$, the
presence of $j=1$ forces $Q'=Q$; no gcd compression is available.

Accordingly there is no asymptotic positive parameter region using all of
the following present inputs:

- ordinary Hermite--Pade/Ferrers dimension counting;
- the Kummer norm needed to return $\theta^{1/Q}$ to $K(\theta)$;
- Waldschmidt's general transcendence measure for $\theta$;
- trivial but exact-modulus bounds on the other Kummer roots.

A positive region would require genuinely new information: cyclotomic
cancellation lowering the norm degree below $Q'A$, a smallness theorem on
all Kummer conjugates rather than only the selected root, or a
transcendence measure with degree exponent at most two.  Root sharing by
itself provides none of these.

The checker `tools/check-multicenter-kummer-waldschmidt-gap.py` verifies
the reduced denominator, exact resultant degree, sharp $L^1$ height bound,
full-versus-reduced norm identity, other-root count, and the exponent-gap
ledgers.
