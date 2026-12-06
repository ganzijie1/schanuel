# A complete simplex border has only linear total observability cost

## 1. Interior and minimal border

Let `k=n+1` be the number of defect-source generators and take the standard
total-degree Ferrers order ideal

\[
 \mathcal O_D=\{\alpha\in\mathbb N^k:|\alpha|\le D\}.    \tag{1.1}
\]

Its number of source columns is

\[
 N_D=|\mathcal O_D|={D+k\choose k}.                      \tag{1.2}
\]

The minimal monomial border of the complementary ideal is the next shell

\[
 \partial\mathcal O_D=\{\alpha:|\alpha|=D+1\},
 \qquad B_D=|\partial\mathcal O_D|={D+k\choose k-1}.     \tag{1.3}
\]

These sizes satisfy the exact identity

\[
                         B_D={k\over D+1}N_D.            \tag{1.4}
\]

Thus a complete border has order `D^(k-1)`, one power smaller than the
`D^k` source, even though every minimal generator must be covered to invoke
the local-length theorem of Note 1399.

## 2. Conditional pure-weight cost ledger

By Note 1402, each fixed adjacent Pluecker coordinate can be balanced to an
ordinary additive polynomial.  Assume the cofactor/Ferrers triangularity
proves the following **single-pivot linear-degree property**:

* every minimal border monomial is represented by an adjacent wedge that
  replaces one leading pivot;
* after character balance, its nonzero polynomial remainder has degree at
  most `cD`, with `c` independent of `D`.

Extracting one top coefficient from a degree-`r` polynomial pays at most
`log(r!)<=r log r`.  Therefore the total factorial ledger for the complete
border is bounded by

\[
 \begin{aligned}
 \Phi_{\partial,D}
   &\le B_D\log((cD)!)\\
   &\le cD B_D\log(cD)\\
   &=c{kD\over D+1}N_D\log(cD)\\
   &=O(N_D\log D).                                      \tag{2.1}
 \end{aligned}
\]

This is linear, up to a logarithm, in the original source dimension.  It
is qualitatively smaller than the quadratic full-Wronskian ledger and also
smaller than completing a dense source to `Theta(D^(2n))` translation
descendants.

No cross-frequency resultant occurs: each border coordinate is treated in
its own pure character line before the costs are summed.

## 3. What this does and does not establish

The calculation removes a previous exponent-level objection to using a
**complete** Ferrers border.  Combining the desired property with Note
1399 would give an initial monomial ideal of finite colength, and Note 1400
would then provide the singularity-theoretic stability framework.

However (2.1) is conditional on the actual cofactor packet satisfying the
single-pivot linear-degree property.  A general adjacent exterior
coordinate can contain determinant paths involving many pivots; its
additive degree could then be much larger than `D`.  Nor does the counting
identity prove that the border relations have the required spatial initial
monomials.

The next algebraic theorem to prove is now precise:

\[
 \boxed{\text{every minimal spatial Ferrers border relation is represented
 by a pure-weight one-pivot minor of additive degree }O(D).}            \tag{3.1}
\]

If (3.1) holds with primitive triangular content, the complete-isolation
certificate is arithmetically affordable at the source scale.  If it
fails, the checker should expose either multi-pivot determinant paths or
superlinear additive degree before any Philippon claim is made.

## 4. Verification

`tools/check-complete-simplex-border-ledger.py` verifies (1.2)--(1.4),
enumerates the order ideal and its minimal border, and checks the exact
upper ledger against `ck N_D log(cD)` over a range of `k,D`.
