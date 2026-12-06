# GPRA is a balanced center-Krylov theorem

> **STATUS UPDATE (Notes 1331--1332).**  Note 1332 closes the clean
> separated-transition region by the pure-tail filtered induction.  It
> does not yet glue all \(O(L)\) periods up to the terminal order
> \(Q_L=\Theta(L^2)\).  Thus the single-center rank formula (1.2) remains
> the all-period coupled Pluecker/Schur target; CKB additionally asks for
> multi-center balance and the pointed extension.

## 1. The single-center Hilbert sequence

Put

\[
 B=2L+1,
 \qquad
 c_L(q)=\left\lfloor{3\lfloor q/B\rfloor+1\over2}\right\rfloor,
\]

and define the central width

\[
 w_L(q)=\max\{0,\,2(L+q-c_L(q))+1\}.             \tag{1.1}
\]

The central-band theorem and the completed local RGL chain give the
single-center rank, before source saturation,

\[
 \rho_L(T)=\sum_{q=0}^{T-1}w_L(q).                \tag{1.2}
\]

Thus the exact single-center rank is

\[
                         \min\{C_L,\rho_L(T)\},
 \qquad C_L=(L+1)^2(2L+1)^2.                     \tag{1.3}
\]

The first periods illustrate the boundary loss: `c_L(q)=0` for `q<B`,
`c_L(q)=2` for `B<=q<2B`, and `c_L(q)=3` for `2B<=q<3B`.  Hence the raw
width loses respectively `0,4,6` rows.  This is exactly the jump sequence
seen in the complete radial matrix, not a fitted recurrence.

## 2. Integer centers form a block Krylov orbit

For a source column, restriction to the dilation orbit is a finite sum of
sequences

\[
                         k^d\lambda^k,
 \qquad \lambda=2^u3^v.                           \tag{2.1}
\]

All `lambda` in the declared torus box are distinct.  The shift
`S:f(k)->f(k+1)` acts on (2.1) by a Jordan block with eigenvalue `lambda`.

Let `U_(L,T)` be the row space of the complete single-center radial
coefficient block.  After identifying all center blocks in the sequence
state space, the rows at centers `1,...,N` span

\[
 U_{L,T}+U_{L,T}S+\cdots+U_{L,T}S^{N-1}.          \tag{2.2}
\]

This is a block Krylov/observability space.  Its rank is governed by the
observability indices of `(S,U_(L,T))`.

## 3. The exact remaining theorem

The computations support the following stronger and cleaner form of GPRA.

> **CENTER-KRYLOV BALANCE (CKB).**  The observability indices of
> `(S,U_(L,T))` are balanced.  Equivalently, for every `N>=1`,
> \[
> \operatorname{rank}J_{L,N,T}
> =\min\{C_L,\,N\rho_L(T)\}.                       \tag{3.1}
> \]
> Moreover, if `A_o` is the rational anchor row, then
> \[
> \operatorname{rank}\binom{J_{L,N,T}}{A_o}
> =\min\{C_L,\,N\rho_L(T)+1\}.                    \tag{3.2}
> \]

Equation (3.2) is precisely GPRA.  It also automatically handles the real
internal dependencies of the raw restriction rows: those dependencies are
already absorbed into `rho_L(T)`.

In module language, CKB says there is no nonzero polynomial relation of
center-shift degree below `floor(C_L/rho_L(T))` among a row basis of the
single-center output, apart from the final unavoidable saturation
relation.  This is the center analogue of the balanced local Krylov module
of Note 1201.

## 4. Exact numerical agreement

The following values show both the central-width law and center balance:

\[
\begin{array}{c|c|c|c|c}
L&T&\rho_L(T)&N&\operatorname{rank}J_{L,N,T}\\ \hline
2&7&69&2&138\\
3&10&148&3&444\\
3&12&196&2&392\\
3&6&72&5&360\\
3&5&55&6&330\\
3&4&40&8&320.
\end{array}                                             \tag{4.1}
\]

In every unsaturated case the anchor adds one rank.  At `(L,N,T)=(2,2,10)`,
`2 rho_L(T)>C_L`, the radial matrix has rank `C_L=225`, and the anchor gain
is necessarily zero.  Thus (3.1)--(3.2) also predict the transition to
source saturation correctly.

The checker

```text
python tools/check-logproduct-center-krylov-law.py
```

verifies the displayed law at two unrelated primes on a collection of
unsaturated, dependent-row, and saturated cases.

## 5. Determinant route to CKB

The difference spectrum in (2.1) is simple across frequencies and has
only the declared polynomial Jordan confluence inside each frequency.
The universal center Casoratian is therefore a positive confluent
Vandermonde after ordering the positive nodes `lambda`.

What remains after extracting this universal factor is the normal output
minor.  The completed local chain supplies exactly its candidate factors:

1. all-height RGL gives the central-width rank (1.2);
2. FACE-1 has sign-controlled Gregory/Cauchy flags;
3. FACE-2 has the parity-controlled harmonic Hankel flags;
4. the pointed amplitude node is nonzero uniformly in `alpha`.

Thus a proof of CKB should expand the first unsaturated block-Krylov minor
by Cauchy--Binet and show that only the admissible Ferrers lower-set
allocations occur and have one common normalized sign.  Note 1319 shows
why arbitrary minors cannot be used: even-confluence minors outside this
lower-set family change sign.

The next exact lemma is therefore:

> **FERRERS--KRYLOV SIGN COHERENCE.**  After the universal confluent
> Vandermonde and factorial content are removed, every nonzero
> Cauchy--Binet term admitted by the central-band filtration has the sign
> of the FACE-1/FACE-2 leading flag, and at least one such term is present
> at every unsaturated center prefix.

This lemma proves both (3.1) and the pointed extension (3.2) without
claiming total positivity for forbidden even-confluence shapes.
