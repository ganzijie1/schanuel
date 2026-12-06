# The Hermite weight gap is real, but its residue stability is false

Status: the sufficient condition `HRF(s)` proposed in Note 1110 has been
tested in the actual raw-`t` honest coefficient matrices and is false
already at `s=1`.  The current/intermediate character gap remains an exact
observation, but the virtual-Hermite residue does not lie in the proposed
weight-nondecreasing old span.  Thus the stable boundary cannot be closed
by semisimple weight separation without first enlarging or resolving the
intermediate module.

## 1. The tested condition

Let `P_(q,d)` be the raw-`t` honest source row, let

\[
 \mathcal C_\lambda^{hon}
\]

be the finite upper-Hermite dilation, and put

\[
 R_{q,d}=\lambda^{d-q}P_{q,d}
          -P_{q,d}\mathcal C_\lambda^{hon}.                  \tag{1}
\]

For `lambda=2`, the Hermite coefficients are integral and explicit:

\[
 ((1+z)^2-1)^v=(2z+z^2)^v,
\]

so

\[
 C_{jv}(2)={v\choose j-v}2^{2v-j}
 \quad(v\le j\le2v).                                        \tag{2}
\]

The wall-gap cutoff from Note 1110 is

\[
 p_0=D-J+2.                                                   \tag{3}
\]

Write `W_(p0)` for the span of all intermediate rows and low old rows of
declared weight `d-q>=p0`.  The weakest aggregate form needed by the
proposed argument is

\[
 R_{q,d}\in W_{p_0}
 \quad\text{for every intermediate }(q,d),\ d-q\ge p_0.      \tag{4}
\]

The full `HRF` condition asks the analogous inclusion at every individual
weight cutoff.

## 2. Exact modular counterevidence

The entries in (1)--(2) are reductions of exact rational numbers.  At the
good prime `1000003`, adjoining the residue rows to `W_(p0)` gives:

\[
\begin{array}{c|c|c|c|c}
s&p_0&\operatorname{rank}W_{p_0}&
\operatorname{rank}(W_{p_0}+R)&\text{excess}\\ \hline
1&-1&26&28&2\\
2&-6&143&161&18\\
3&-13&436&530&94
\end{array}                                                     \tag{5}
\]

Thus even the aggregate invariance at the single gap cutoff fails.  The
stronger cutoff-by-cutoff condition also fails; its first failing weight is
reported by the checker.

Because a nonzero modular minor is a nonzero rational minor, every positive
excess in (5) rigorously disproves the corresponding characteristic-zero
membership assertion.  This is not a numerical near-zero test.

## 3. Interpretation

Three statements must now be kept separate.

1. Low rows `d<=D` are exact Hermite weight vectors in raw-`t`
   coordinates.
2. Current weights are at most `D-J`, while declared intermediate weights
   are at least `D-J+2`.
3. The intermediate row span is **not** stable under the finite honest
   Hermite dilation.

The first two are true; the third is false by (5).  The missing virtual
Hermite columns create genuinely new source directions rather than a
triangular correction internal to the intermediate row space.

Accordingly the conditional implication in Note 1110 remains logically
valid, but its hypothesis is not the desired theorem.  Any successful use
of the weight gap must first construct a larger resolved module containing
the virtual-`v` residue and then prove that its additional cohomology does
not meet the current characters.  That is essentially a relative Ferrers
resolution, not a one-step invariance argument.

## 4. Relation to the page-four coordinate failure

The first failure of the naive triangular/Pascal coordinates at `n=4`
and the failure of (4) have the same structural source: truncating the
Hermite direction creates an additional jet before the pure half
components have been isolated.  The page-five missing pivot `(42,5)` of
Note 1110 lies between the predicted half diagonals, exactly where a
resolved virtual-Hermite jet can appear.

The next target should therefore be a complex, not another invariant
subspace assertion:

> construct the finite virtual-Hermite/Ferrers resolution, identify its
> true `n`-dimensional triangular jet on every shell, and only then take
> the weighted-Pascal and reciprocal-factorial quotient.

## 5. Verification

Run

```text
python tools/check-hermite-residue-weight-gap.py 1 2 3
```

The checker constructs the full honest raw-`t` matrices, forms (1) using
the exact formula (2), and compares the filtered row-space ranks modulo a
good prime.
