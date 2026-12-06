# Cyclotomic descent cannot select the analytic branch integrally

**Scope correction (Note 2294).**  The module below is the additive
`C_ell`-orbit of all `ell` roots of unity used in discrete Fourier
interpolation.  It is not the Galois orbit of a primitive `ell`-th root,
whose group has order `ell-1`.  For prime `ell` the primitive roots form an
integral normal basis and their sum is `-1`.  Hence the obstruction below
does not rule out cyclotomic Galois descent; it only rules out scalar
averaging over the full additive root set.

There is an exact integral obstruction to averaging the full additive
Fourier orbit and then selecting one root branch.

Let `G=C_ell=<g>` and let
\[
 M=\mathbb Z[G]
\]
be the branch module.  Its invariant submodule is
\[
 M^G=\mathbb Z N,
 \qquad N=1+g+\cdots+g^{\ell-1}.                       \tag{1}
\]
For the augmentation `epsilon:M -> Z`,
\[
                         \epsilon(N)=\ell.              \tag{2}
\]
Consequently the augmentation sequence has no `G`-equivariant integral
splitting.  Indeed, the image of `1` under such a splitting would have to
be invariant and have augmentation `1`, but every invariant element has
augmentation divisible by `ell`.  Over `Q` the unique invariant projector
is
\[
                  e_G=\frac1\ell N.                    \tag{3}
\]
Thus the denominator `ell` is structural, not an artifact of a chosen
theta basis.

The same obstruction appears in elementary cyclotomic formulas.  For a
prime `ell`,
\[
 \prod_{a=1}^{\ell-1}(U-\zeta_\ell^aV)
   =\frac{U^\ell-V^\ell}{U-V},                         \tag{4}
\]
and specializing `U=V` gives `ell V^(ell-1)`.  Trace descent gives
\[
 \sum_{a=0}^{\ell-1}\zeta_\ell^{am}
 =\begin{cases}\ell,&\ell\mid m,\\0,&\ell\nmid m,
 \end{cases}                                           \tag{5}
\]
so inverse Fourier selection again divides by `ell`.

## Consequence for a theta/Ferrers construction

A scalar norm, trace, or Fourier average over this full additive orbit can
make the branch expression invariant, but it cannot recover
the distinguished branch with a unimodular integral map.  Repeating this
at several primes accumulates the corresponding prime denominators.

Therefore the proposed matrix-valued refinement has a sharply defined
homological task.  It must provide an exact integral complex whose torsion
boundary cancels the index
\[
                         [\mathbb Z: \epsilon(M^G)]=\ell,             \tag{6}
\]
while retaining the analytic branch evaluation.  A Ferrers/Hermite
determinant with determinant merely nonzero is insufficient; after column
ordering its relevant minor must be a unit relative to this augmentation
index.  Equivalently, its Smith invariants must cancel the `ell` factor in
(2), prime by prime.

This identifies the exact place where a multi-level theta lift could beat
the rational-step obstruction.  No such cancelling complex is constructed
here, so the rational-kernel theorem remains open.

**Further restriction within this scope.**  Note 2293 proves that no *finite free*
`Z[C_ell]`-complex can perform this cancellation equivariantly: the trivial
branch module has nonzero `ell`-torsion Tor in infinitely many degrees.
Any viable refinement must therefore use a nonfree ramified lattice (such
as an inverse-different module), an infinite/complete resolution with a
justified determinant, or a construction that never isolates one branch.
This says nothing against the tame Galois normal-basis construction of
Note 2294.
