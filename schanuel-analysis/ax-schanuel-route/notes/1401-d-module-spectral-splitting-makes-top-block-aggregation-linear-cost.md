# D-module spectral splitting makes sparse top-block aggregation linear-cost

## 1. Starting point: the extractor proved in Note 1398

Let `B` be a finite set of distinct elements of a characteristic-zero
field `K`, and let

\[
 F(t)=\sum_{b\in B}P_b(t)e^{bt},\qquad
 P_b(t)=\sum_{r=0}^{m_b-1}c_{b,r}t^r.                    \tag{1.1}
\]

Put `N=sum_b m_b`.  Note 1398 proves that the constant-coefficient operator

\[
                    L(\partial)=\prod_{b\in B}(\partial-b)^{m_b} \tag{1.2}
\]

annihilates `F`, and is minimal when every top coefficient is nonzero.  It
also proves the unique primitive order-`N-1` extractor for one coefficient
`c_(b,m_b-1)`, including its exact factorial-resultant denominator.  This
note does not reprove that theorem.  It adds the `D`-module meaning of the
extractor and the cost of aggregating only the top spectral blocks.  The
relevant holonomic module on the affine `t`-line is

\[
                    \mathcal M=D_{\mathbb A^1}/D_{\mathbb A^1}L.    \tag{1.3}
\]

Its order-filtration characteristic variety is the zero section with
multiplicity `N`, because the principal symbol of `L` is `xi^N`.  Hence
the ordinary characteristic variety records the total order but neither
the positions `b` nor their separations.  It cannot see the arithmetic
Vandermonde factors.

## 2. What Fourier transform and the V-filtration separate

At every finite `t`, (1.3) is a nonsingular connection.  Multiplication by
the analytic units `e^(bt)` identifies the local summands, so the ordinary
`V`-filtration at `t=0` does not canonically separate the different `b`.
At infinity they are distinct irregular exponential factors `bt`.

Algebraic Fourier transform gives the useful spectral picture.  With the
convention `partial_t -> xi`, (1.2) becomes multiplication by

\[
                         \prod_b(\xi-b)^{m_b}.             \tag{2.1}
\]

The transformed module is supported at the distinct points `xi=b`, with
length `m_b` blocks.  The `V`-filtration at each support point organizes
the powers of `xi-b`; equivalently, this is the Chinese-remainder
decomposition

\[
 K[\xi]/(L)
       \simeq\bigoplus_b K[\xi]/((\xi-b)^{m_b}).           \tag{2.2}
\]

This is a genuine conceptual simplification: it says that one may project
to one spectral block before recovering every coefficient.  It is not an
integral splitting for free.  The projectors in (2.2) require inverses of
the cross-node resultants, so the same differences `b-c` reappear as
denominators.

## 3. The Note-1398 extractor as a spectral projector

Fix `b in B` and set

\[
 Q_b(X)=\prod_{c\ne b}(X-c)^{m_c},\qquad
 q_b=Q_b(b)=\prod_{c\ne b}(b-c)^{m_c}.                    \tag{3.1}
\]

The basic formula proved in Note 1398 is

\[
 \boxed{
 c_{b,m_b-1}=
 {\left[(\partial-b)^{m_b-1}Q_b(\partial)F\right]_{t=0}
  \over (m_b-1)!\,q_b}.}                                 \tag{3.2}
\]

Here `Q_b(partial)` is the polynomial spectral projector before
normalization, while `(partial-b)^(m_b-1)` selects the highest nilpotent
level inside the block.  The numerator operator

\[
 A_b(X)=(X-b)^{m_b-1}\prod_{c\ne b}(X-c)^{m_c}            \tag{3.4}
\]

has degree `N-1` and is monic.  By the primitivity theorem of Note 1398,
the common denominator of the raw-jet functional (3.2) is exactly

\[
 d_b=(m_b-1)!\prod_{c\ne b}(b-c)^{m_c};                   \tag{3.5}
\]

it cannot be lowered by cancelling a common integer factor.  Moreover, if
`|b|<=H` for all nodes, then

\[
 \log\|A_b\|_1\le(N-1)\log(1+H),
 \qquad
 \log|d_b|\le \log((m_b-1)!)+(N-m_b)\log(2H).             \tag{3.6}
\]

Thus the already-proved extractor has `O(N log(H+N))` logarithmic cost.
The new question here is how that cost accumulates when several, but not
all, spectral coordinates are required.

## 4. Comparison with full confluent recovery

The raw jet matrix for the basis `t^r e^(bt)`, with rows `0<=k<N`, has
entry

\[
 \left.\partial^k(t^re^{bt})\right|_0
 =\begin{cases}{k!\over(k-r)!}b^{k-r},&k\ge r,\\0,&k<r.
 \end{cases}                                             \tag{4.1}
\]

Its determinant is

\[
 \det W=\pm
 \left(\prod_b\prod_{r=0}^{m_b-1}r!\right)
 \left(\prod_{b<c}(c-b)^{m_bm_c}\right).                 \tag{4.2}
\]

Consequently the integral jet lattice has exactly this index in the full
coefficient lattice.  Hermite interpolation, a complete inverse
confluent Vandermonde, a Fourier-block decomposition, or a microlocal
decomposition can redistribute this index among coordinates but cannot
remove it while recovering all coefficients.

By contrast, taking only the top coefficient from every block gives the
product of exact denominators

\[
 \prod_b|d_b|=
 \left(\prod_b(m_b-1)!\right)
 \prod_{b<c}|b-c|^{m_b+m_c}.                              \tag{4.3}
\]

For uniform multiplicity `m>2`, the cross exponent drops from `m^2` in
(4.2) to `2m` in (4.3), and the within-block factorial tower drops to one
factorial per block.  The gain comes from asking for less information, not
from a new normalization of the full inverse.

For consecutive nodes `0,...,s` of uniform multiplicity `m`, (3.5) is the
closed formula

\[
                   |d_b|=(m-1)![b!(s-b)!]^m.             \tag{4.4}
\]

It is the exact arithmetic price of isolating the highest vector in the
`b`-Jordan block.

Write `S=s+1`, `N=Sm`, and

\[
             V_S=\sum_{d=1}^{S-1}(S-d)\log d.             \tag{4.5}
\]

Multiplying (4.4) over all `S` top blocks gives the exact aggregate
logarithmic denominator

\[
 \log D_{\rm top}
   =S\log((m-1)!)+2mV_S
   =\Theta(Sm\log m+mS^2\log S).                         \tag{4.6}
\]

The full Wronskian instead has

\[
 \log|\det W|
 =S\sum_{r=0}^{m-1}\log(r!)+m^2V_S.                      \tag{4.7}
\]

When `S` and `m` are both `Theta(D)`, a fixed number of top blocks costs
`O(D^2 log D)`, all top blocks cost `Theta(D^3 log D)`, and full recovery
costs `Theta(D^4 log D)`.  This three-level separation is the new aggregate
gain supplied by stopping at the top of each Fourier block.

## 5. Why microlocal theory cannot improve (3.5)

The characteristic cycle forgets all node positions.  The finite-point
`V`-filtration before Fourier transform does not distinguish the analytic
units `e^(bt)`.  The irregular decomposition at infinity or, equivalently,
the Fourier support decomposition does distinguish them, but only over
`K`; its integral projectors are Hermite--Chinese-remainder projectors.
Their first scalar inverse is exactly `q_b^(-1)`, and extracting the top
nilpotent level adds `(m_b-1)!^(-1)`.

Thus (3.5) is already the cheapest spectral top extraction from the raw
jet lattice.  A `D`-module reformulation proves its canonicity over `K`,
but it supplies no smaller arithmetic denominator.  Divided jets may
cancel parts of a particular displayed denominator, but then their lattice
covolume contains the row factorials from Note 1390; this is a change of
lattice, not free arithmetic decay.

## 6. A useful interface with the leading Pluecker route

This audit gives a positive refinement of Note 1397.  If the bordered
observability map needs only a fixed number `q` of highest exponential
block coefficients, it can use (3.2) at total logarithmic cost

\[
                         O(qN\log(H+N)),                  \tag{6.1}
\]

rather than form a full `N by N` Wronskian with quadratic-scale log
determinant.  For node count and multiplicity both of order `D`, one has
`N=Theta(D^2)`: a single top extraction costs `O(D^2 log D)`, whereas the
full determinant in Note 1389 has `O(D^4 log D)` scale.

What remains to be proved is structural: the adjacent nonzero analytic
remainder should pair with only `O(1)` such top blocks.  If it needs every
top block, the cost grows to `Theta(D^3 log D)` in the balanced rectangular
model; if it also needs the internal nilpotent levels, the full
`Theta(D^4 log D)` Wronskian cost returns.  Formula (3.2) therefore
identifies an exact sparsity target for the Ferrers-bordered construction;
it does not itself produce the small Philippon value.

## 7. Verification and sources

`tools/check-exponential-polynomial-top-extraction.py` independently
regresses the Note-1398 extractor and verifies the new aggregate formulas:
the product (4.3), consecutive-node formula (4.4), and the separation
between fixed-top, all-top, and full-recovery costs in (4.6)--(4.7).

The Fourier convention and the microlocal treatment of exponential factors
are reviewed in D'Agnolo--Kashiwara,
[*A microlocal approach to the enhanced Fourier--Sato transform in dimension
one*](https://docenti.math.unipd.it/dagnolo/publications/2018_Fourier.pdf).
Explicit inverse confluent Vandermonde denominators are the classical
Hermite interpolation factors; see Gautschi,
[*On inverses of Vandermonde and confluent Vandermonde matrices II*](https://www.cs.purdue.edu/homes/wxg/selected_works/section_01/019.pdf).
