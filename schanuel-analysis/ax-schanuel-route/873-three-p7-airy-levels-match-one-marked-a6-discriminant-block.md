# Three `p=7` Airy levels match one marked `A_6` discriminant block

## Status

- **THEOREM:** at the good fibre of Note 860, three minimal-slope Airy
  iterates have ideal `(pi^6)=(7)`, exactly the discriminant ideal of the
  `A_6` Cartan lattice.
- **THEOREM:** chaining `q` marked Cartan discriminant blocks and one residual
  endpoint gives the cyclic receiver `A/(7^q mu)` with only one copy of the
  horizontal residual.
- **POSITIVE ADVANCE:** the local receiver now grows linearly with arbitrary
  Airy depth `T=3q` without replacing `mu` by a Rees power.
- **OPEN:** construct the actual filtered nearby-cycle comparison from the
  marked Dwork--Airy object to this chained Cartan plumbing, and prove its
  adelic metric strictness.

## 1. Exact valuation match

At `p=7`, let `pi^6=-7`.  Note 860 proves for the minimal Airy channel

\[
 v_\pi(G_{22})=2,
 \qquad \frac{c_2}{G_{22}}\in O^\times.                    \tag{1.1}
\]

After three consecutive Frobenius levels, the minimal-slope ideal is

\[
 (\pi^{2\cdot3})=(\pi^6)=(7).                             \tag{1.2}
\]

On the other hand,

\[
 \det C_6=7.                                               \tag{1.3}
\]

Thus one marked `A_6` discriminant block has exactly the integral valuation
of three low-slope Airy levels.  The endpoint generator of Note 872 may be
matched to the normalized return in (1.1), since both are primitive units
on their cyclic discriminant quotients.

## 2. Iterated endpoint plumbing

From now on put `A=O[[mu]]`, where `O` is the degree-six Dwork coefficient
ring.  We base-change the integral Cartan matrix to `O` and cancel its five
unit Smith directions.  Its remaining scalar is `7=unit times pi^6`.

After cancelling the unit Smith directions in each marked Cartan block, a
chain of `q` blocks and one residual endpoint has presentation

\[
 J_q(\mu)=
 \begin{pmatrix}
 7&1&&&0\\
 0&7&1&&\\
 &&\ddots&\ddots&\\
 &&0&7&1\\
 0&&&&\mu
 \end{pmatrix}                                             \tag{2.1}
\]

of size `q+1`.  Geometrically, every superdiagonal unit identifies the
marked endpoint of one Cartan discriminant group with the next block.

Triangularity gives

\[
 \det J_q(\mu)=7^q\mu.                                    \tag{2.2}
\]

The submatrix on the first `q` rows and last `q` columns is lower triangular
with diagonal entries one, hence has determinant one.  Therefore

\[
 \operatorname {Fitt}_1(\operatorname {coker}J_q)=A,      \tag{2.3}
\]

and

\[
 \boxed{\operatorname {coker}J_q(\mu)\simeq A/(7^q\mu).} \tag{2.4}
\]

Only one `mu` occurs, independently of `q`.  Thus (2.4) is not the Rees
thickening `(mu^q)` and not a direct sum of `q` residual copies.

## 3. Airy-depth interpretation

For

\[
 T=3q,
\]

the low Airy slope has

\[
 v_\pi=2T=6q=v_\pi(7^q).                                  \tag{3.1}
\]

Consequently (2.4) is the exact integral cyclic receiver for the first Airy
slope at every depth divisible by three.  The other residue classes of `T`
require only one or two fixed initial Airy factors and do not affect the
linear asymptotic.

After inverting `7`,

\[
 A[1/7]/(7^q\mu)\simeq A[1/7]/(\mu),                     \tag{3.2}
\]

so the complex realization retains exactly the original exponential
residual.  At `mu=7`, the arithmetic specialization is a single cyclic block
of length `q+1`, not `q+1` split length-one blocks.

## 4. What has and has not been constructed

The local algebra and valuation scales now match exactly:

\[
 \text{three Airy levels}
 \longleftrightarrow
 \text{one marked `A_6` discriminant}
 \longrightarrow
 \text{one factor `7` joined nonsplitly to `mu`}.
\]

What remains is not another Smith calculation.  It is a geometric
comparison theorem producing the endpoint plumbing (2.1) from the actual
filtered marked Dwork complex, with the last endpoint equal to the Padé
period coefficient.  In addition, the Cartan determinant `7^q` has a global
archimedean covolume cost and must remain inside the nonsplit Fitting object;
principalizing it separately would cancel the finite gain by the product
formula.

This note therefore closes the local receiver design but not the global
Schanuel contradiction.
