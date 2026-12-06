# Note 2216. A horizontal least relation contradicts independent logarithmic monodromy

## 1. The explicit logarithmic family

Let (a_i) be chosen logarithms of distinct nonzero algebraic numbers
\(\beta_i\), and assume the \(a_i\) are \(\mathbf Q\)-linearly independent.
After choosing compatible paths, put

\[
 L_i(z)=\log(1+(\beta_i-1)z)+c_i,
 \qquad L_i(1)=a_i.                                  \tag{1.1}

The constants (c_i) only choose branches.  Differentiation gives

\[
 L_i'(z)=\frac{\beta_i-1}{1+(\beta_i-1)z}.          \tag{1.2}

The poles

\[
 \zeta_i=-\frac1{\beta_i-1}                         \tag{1.3}

are distinct: equality would give \(\beta_i=\beta_j\), hence
(a_i-a_j\in2\pi i\mathbf Z), contradicting the assumed rational
independence after including the chosen branches.

## 2. Differential Galois group

The extension

\[
 \mathbf C(z)\subset
 \mathbf C(z)(L_1,\ldots,L_n)                       \tag{2.1}

is an iterated additive Picard--Vessiot extension.  Its differential
Galois group is the full additive group

\[
 \boxed{\mathbf G_a^n.}                             \tag{2.2}

Indeed, a proper additive subgroup would give a nonzero constant vector
(u=(u_i)) for which

\[
 \sum_i u_iL_i'(z)=R'(z)                            \tag{2.3}

for some rational (R).  The left side has residue (u_i) at the
distinct pole (zeta_i), while a rational derivative has zero residue
at every pole.  Hence every (u_i=0), a contradiction.

Equivalently, analytic continuation around (zeta_i) translates only
(L_i) by (2\pi i); the lattice of these independent translations is
Zariski dense in (mathbf G_a^n).

It follows that

\[
 \boxed{L_1(z),\ldots,L_n(z)
 \text{ are algebraically independent over }\mathbf C(z).} \tag{2.4}

## 3. Fixed-kernel specialization lifting

Let (P\in\mathbf Q[X_1,\ldots,X_n]) be a nonzero least-degree relation
at the selected point,

\[
 P(a_1,\ldots,a_n)=0.                                \tag{3.1}

The finite symmetric-tensor evaluation packet contains the row

\[
 c_P\longmapsto P(L_1(z),\ldots,L_n(z)),             \tag{3.2}

where (c_P) is the fixed coefficient vector of (P).  If Note 2215's
horizontal-kernel construction applies to this packet, its first
coordinate gives

\[
 P(L_1(z),\ldots,L_n(z))\equiv0.                    \tag{3.3}

Equation (3.3) contradicts (2.4).  Thus a genuine fixed horizontal lift
of the numerical relation is already impossible.  The final exit needs
no additional conjectural period statement and no attempt to apply
Ax--Schanuel to an isolated constant fibre.

This is exactly the specialization bridge isolated in Note 2121: the
interpolation determinant is useful only insofar as it converts (3.1)
into the functional identity (3.3).

## 4. Exact remaining global theorem

The local chain is now complete:

\[
 \text{complete bordered Pluecker vanishing}
 \Longrightarrow B_Nc_P=0
 \Longrightarrow B_{\log E}c_P=0
 \Longrightarrow P(L(z))\equiv0
 \Longrightarrow\bot.                              \tag{4.1}

What remains unproved is the first implication's global arithmetic
hypothesis in the actual conjugate-tuple determinant:

> **BPP (bordered Pluecker product theorem).** Every bordered Pluecker
> coordinate needed in Note 2215 is an algebraic number after the declared
> clearings and satisfies, uniformly over the complete packet,
> 
> \[
> \sum_v\log|\Pi_{N,m}|_v
> \le-\eta m^2+o(m^2),\qquad \eta>0,                \tag{4.2}
> \]
> 
> with the reference labelled complement and the fixed-relation theta
> rows included.

Notes 2210--2213 prove (4.2) for the saturated beta/Cayley part and show
that every newly declared transition cost is (o(m^2)).  To prove BPP one
must still match the normalization and collision exponent of the actual
reference complement for **all** bordered Pluecker coordinates, not only
for one selected global minor.

Accordingly, neither Schanuel's conjecture nor its algebraic-logarithm
case is declared proved here.  BPP is the remaining specialization
lifting theorem.

## 5. Verification

Run

```text
python tools/check-note2216-logarithmic-monodromy-exit.py
```

The checker verifies the distinct-pole residue criterion and illustrates
that independent monodromy translations annihilate every nonconstant
polynomial invariant.
