# The cyclotomic cross matrix has a large common Fourier kernel

Let `f_1,...,f_q` generate `I(W)` and write
\[
 f_j(Z,X,Y)=\sum_{\beta\in S_j}c_{j,\beta}(Z,X)Y^\beta. \tag{1}
\]
Fix a primitive `v in Z^r`, a prime `ell`, and `zeta=zeta_ell`.
For residues `a,b in F_ell^times`, put
\[
 M_{j,\ell}(a,b)
 =f_j(T,b_0,\zeta^{(b-a)v}e^{b_0}),                   \tag{2}
\]
where `b_0` denotes the original logarithm tuple.  This is the
cross-evaluation `f_{j,a}(p_b)` from Note 2294: the additive rational shift
cancels, while the two cyclotomic branches leave a toric difference.

Group the monomials in (1) by the residue
\[
                         m=\langle\beta,v\rangle\pmod\ell.
\]
Then
\[
 M_{j,\ell}(a,b)
 =\sum_{m\in R_{j,\ell}}C_{j,m}\zeta^{-am}\zeta^{bm}, \tag{3}
\]
with
\[
 C_{j,m}=\sum_{\langle\beta,v\rangle=m}
 c_{j,\beta}(T,b_0)e^{\langle\beta,b_0\rangle}.        \tag{4}
\]
Consequently `M_{j,ell}` factors through a space of dimension
`|R_{j,ell}|`, and
\[
                 \operatorname {rank}M_{j,\ell}
                 \leq |R_{j,\ell}|\leq |S_j|.          \tag{5}
\]

More strongly, let
\[
 R_\ell=\bigcup_jR_{j,\ell}.
\]
Every vector `(lambda_b)_{b in F_ell^times}` satisfying
\[
              \sum_{b\ne0}\lambda_b\zeta^{bm}=0
              \qquad(m\in R_\ell)                     \tag{6}
\]
lies in the right kernel of every `M_{j,ell}`.  Therefore
\[
 \dim\bigcap_j\ker M_{j,\ell}
 \geq(\ell-1)-|R_\ell|.                               \tag{7}
\]
For all sufficiently large primes, the right side grows linearly in
`ell`, while the number of modes is bounded by the fixed Laurent supports
of the ideal generators.

The diagonal entries are zero because
\[
 M_{j,\ell}(a,a)=f_j(T,b_0,e^{b_0})=0.                \tag{8}
\]
Unlike diagonal vanishing alone, (5)--(7) give a genuine large rank defect.
Together with the unimodular normal basis of Note 2294, this removes both
the low-rank and elementary denominator parts of the cyclotomic comparison.

## The remaining map is not automatic

Equation (2) compares a conjugated translated equation `f_{j,a}` with a
conjugated translated point `p_b`.  Both the equation and the point move.
The kernel in (7) therefore gives identities among cross-evaluations of the
family of loci `g_{a/ell}W`; it does not imply
\[
 f_j(T,b_0+Tv,e^{b_0})=0
\quad\hbox{or}\quad
 (\partial_v f_j)(p)=0.                                \tag{9}
\]

To reach Note 2288 one still needs a **fixed-locus comparison map** taking
the common Fourier kernel (7) to the additive Jacobian block of the single
ideal `I(W)`.  A multi-level theta/Hermite construction should now be
judged by exactly this chain-map property.  Nonvanishing of its determinant
or low rank of (2) alone is insufficient.

This is nevertheless a positive reduction: the conjugate branch packet
already has a large, integral common kernel.  The unresolved work is its
compatibility with additive finite differences across rational levels.
