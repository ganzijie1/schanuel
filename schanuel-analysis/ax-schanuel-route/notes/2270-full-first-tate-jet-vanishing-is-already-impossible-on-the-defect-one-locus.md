# Full first Tate-jet vanishing is already impossible on the defect-one locus

Let `W` be the irreducible `Qbar`-locus of a minimal counterexample
`p=(a,e^a)`. The point `p` is `Qbar`-generic on `W`. Since the ground field
has characteristic zero, the singular locus is a proper `Qbar`-closed
subset; hence `p` is smooth. Also `dim W=n-1`.

Let `f_1,...,f_s` generate `I(W)`. If the first Tate jets required in the
finite-coideal version of AJR vanished, then for every `i,j`,
\[
 \frac{\partial f_j}{\partial X_i}(p)=0
\]
(the nonzero scalar `2 pi i` is irrelevant). Therefore every pure additive
vector
\[
 (e_i,0)\in T_p(\mathbb G_a^n\times\mathbb G_m^n)
\]
would annihilate the differentials of all ideal generators and hence lie in
`T_pW`. These `n` vectors are linearly independent, forcing
`dim T_pW>=n`, contrary to smoothness and `dim W=n-1`.

Thus the full first-jet AJR condition is not a plausible intermediate local
property of a hypothetical defect-one locus. It is already the contradiction
in infinitesimal form. A theta, conormal, or Ferrers construction cannot
derive it from the existing local geometry without introducing arithmetic
information equivalent to the desired theorem.

This changes the preferred arithmetic target. Instead of forcing every jet
in a tensor degree box to vanish, seek a **discrete orbit theorem**:

> produce enough consecutive branch-labelled Tate translates along one
> primitive integral direction to force the entire rational affine line.

Note 2275 shows that `D+1` consecutive points for line degree `D` suffice and
then contradict minimality after a `GL_n(Z)` coordinate change. Artinian
bounds may lower auxiliary point counts, but arbitrary points giving only an
unspecified positive-dimensional fibre do not by themselves close Schanuel.

The remaining arithmetic difficulty is still substantial: even one new
Tate zero is not supplied by Ax--Schanuel. But the revised target no longer
builds the final contradiction into every first derivative.
