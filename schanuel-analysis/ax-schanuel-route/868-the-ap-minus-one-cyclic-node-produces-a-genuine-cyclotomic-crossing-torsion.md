# The `A_(p-1)` cyclic node produces a genuine cyclotomic crossing torsion

## Status

- **THEOREM:** for `s^p=a mu`, every nontrivial deck-character eigensheaf
  has monodromy difference associated to `zeta_p-1` in both base directions.
- **THEOREM:** its crossing Koszul complex has one copy of
  `O/(zeta_p-1)` in each of the two middle/top crossing degrees.
- **CANDIDATE:** this is the first relative vanishing-cycle carrier in the
  present route which is simultaneously nonsplit geometrically and
  nonunit at the same odd prime as the Airy Frobenius.
- **OPEN:** strict identification of its two coordinates with the Airy
  first layer and the Padé exponential residual, followed by the global
  metric/product-formula ledger.

## 1. Cyclic node and character monodromy

Fix an odd prime `p` and put

\[
 X_p=\{s^p=a\mu\}\subset\mathbb A_s^1\times\mathbb A_{a,\mu}^2.
                                                                    \tag{1.1}
\]

Over `a mu !=0`, projection to the base is a cyclic degree-`p` cover.  Let
`zeta=zeta_p` and let `L_j`, `1<=j<p`, be the `zeta^j` eigensheaf.  A loop
around either coordinate divisor multiplies a chosen root by `zeta`, so

\[
 T_a|_{L_j}=T_\mu|_{L_j}=\zeta^j.                         \tag{1.2}
\]

Over `O=Z_p[zeta]`, put

\[
 \varpi=\zeta-1,
 \qquad \delta_j=\zeta^j-1.
\]

For every `1<=j<p`,

\[
 \delta_j=\varpi(1+\zeta+\cdots+\zeta^{j-1}),             \tag{1.3}
\]

and the parenthesized factor is a unit modulo `varpi`, congruent to `j`.
Thus every `delta_j` is associated to `varpi`.

## 2. Exact crossing cohomology

The local two-torus complex of `L_j` is

\[
 0\to O\xrightarrow{x\mapsto(\delta_jx,\delta_jx)}O^2
 \xrightarrow{(u,v)\mapsto\delta_j(v-u)}O\to0.            \tag{2.1}
\]

Since `O` is a domain,

\[
 H^0(2.1)=0,
 \qquad H^1(2.1)\simeq O/(\delta_j),
 \qquad H^2(2.1)\simeq O/(\delta_j).                      \tag{2.2}
\]

By (1.3), both nonzero groups have `varpi`-length one.  Moreover

\[
 \prod_{j=1}^{p-1}(1-\zeta^j)=\Phi_p(1)=p.                \tag{2.3}
\]

Thus the full nontrivial character packet has total determinant content one
copy of `p` in each crossing degree.  Unlike the `A_1` sign system, this
torsion survives at the chosen odd prime.

## 3. Coherent character modules

The same character decomposition has explicit matrix factorizations.  For
`1<=j<p`, set

\[
 M_j=\begin{pmatrix}a&s^j\\s^{p-j}&\mu\end{pmatrix},
 \qquad
 N_j=\begin{pmatrix}\mu&-s^j\\-s^{p-j}&a\end{pmatrix}.     \tag{3.1}
\]

Then

\[
 M_jN_j=N_jM_j=(a\mu-s^p)I_2.                             \tag{3.2}
\]

These are the `A_(p-1)` rank-one MCM character modules, generalizing the
`A_1` odd module of Notes 63 and 866.  On `s=0` their underlying coherent
presentations split, but (2.2) shows that the cyclotomic nearby-cycle
filtration retains a nonunit crossing class.  This is precisely the extra
data absent from an ordinary coherent restriction.

## 4. Specialization to the cubic Airy prime

At `p=7`, the same coefficient extension satisfies

\[
 \varpi^6=7\cdot\text{unit}.                               \tag{4.1}
\]

Note 860 computes the marked cubic Airy return over a degree-six ramified
uniformizer `pi` with `pi^6=-7`.  After choosing an isomorphism of the two
totally ramified coefficient fields, `varpi` and `pi` differ by a unit.
Therefore the cyclic-node crossing torsion and the Airy slope lattice live
on the same valuation scale.

This does not yet identify their filtered objects.  It proves only that the
valuation and ramification types match exactly, removing the type mismatch
which killed the `A_1` candidate.

## 5. Acceptance criterion

To turn (2.2) into the missing Schanuel incidence, one must construct a
strict comparison satisfying all four clauses:

1. the `a`-monodromy character maps to the normalized marked Airy first
   layer;
2. the `mu`-monodromy character maps to the Padé/Kummer exponential
   residual, not to an external copy;
3. one of the two torsion groups in (2.2) becomes the primitive nonsplit
   Yoneda `d_2` after the unit Airy and Kummer pages are cancelled; and
4. the product of all character norms, including (2.3), leaves a strict
   global metric surplus rather than merely the source discriminant of
   `T^p-a mu`.

Clauses 1--3 are a filtered nearby-cycle comparison; clause 4 is the
Arakelov ledger.  Until they are proved, (1.1) is a concrete candidate, not
a proof of Schanuel.

