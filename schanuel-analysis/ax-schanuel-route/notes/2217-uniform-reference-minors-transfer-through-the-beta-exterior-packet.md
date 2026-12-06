# Note 2217. Uniform reference minors transfer through the beta exterior packet

## 1. The quantifier in the reference estimate

The analytic estimate needed for BPP is genuinely uniform.  Proposition
12.3 of arXiv:2611.39117 states its upper bound for **every** integer
(H>0) and **every selection** of columns.  Its proof expands the selected
minor as in equation (12.3), and Lemma 12.2 bounds the determinant for
each fixed assignment before the assignment sum is taken.

Thus the labelled collision estimate is a uniform norm estimate on the
relevant exterior component, not merely an estimate for one minor chosen
after nonvanishing.

Primary source:

* <https://arxiv.org/html/2611.39117>, Proposition 12.3 and Lemma 12.2.

## 2. Exterior transfer lemma

Let (A\in M_{R,C}(\mathbf C)), and suppose every (R\)-minor satisfies

\[
 |\det A_J|\le\mathcal B.                            \tag{2.1}

For a column operator (T:V'\to\mathbf C^C), Cauchy--Binet gives

\[
 \wedge^R(AT)=(\wedge^RA)(\wedge^RT).               \tag{2.2}

Consequently every transformed Pluecker coordinate is bounded by

\[
 \boxed{
 |\Pi(AT)|\le
 \sqrt{\binom CR}\,\mathcal B\,\|\wedge^RT\|_2.}  \tag{2.3}

The same statement holds after adjoining a fixed finite number of border
rows, with the corresponding exterior degree.  It is exactly the
Cauchy--Binet expansion of that bordered coordinate.

For the complete-support Cayley shifts, Note 2213 gives

\[
 \log\|\wedge^RT\|=o(m^2),                           \tag{2.4}

and the binomial entropy in (2.3) is at most linear in the number of
selected columns.  Hence the reference estimate transfers uniformly to
every bordered Pluecker coordinate required in Note 2215.

At finite places the same complete-support transform is integral after
the declared lcms.  Notes 2210--2211 control its determinant-line content,
so no undeclared prime divisor is introduced.

## 3. Packing double-width beta blocks in a weighted simplex

Let the column simplex have dimension (D), and choose one beta direction
of weight (w).  Put

\[
 m=\left\lfloor\frac{cH}{w}\right\rfloor,
 \qquad0<c<\frac12.                                  \tag{3.1}

For every transverse exponent of weighted degree at most
(H-2wm), the complete interval of (2m) beta columns fits in the
simplex.  Distinct transverse exponents give disjoint packets.  Weighted
lattice-point asymptotics give

\[
 B_H\sim
 \frac{(H-2wm)^{D-1}}
 {(D-1)!\prod_{j\ne\beta}w_j}                       \tag{3.2}

packets.  Their aggregate strict beta gain is

\[
 \eta B_Hm^2,
 \qquad\eta=0.1401078676\ldots.                     \tag{3.3}

Relative to the natural reference scale

\[
 |\mathcal C_H|H
 \sim\frac{H^{D+1}}{D!w\prod_{j\ne\beta}w_j},      \tag{3.4}

the normalized gain is

\[
 \boxed{
 G_D(c)=\frac{\eta D}{w}c^2(1-2c)^{D-1}.}           \tag{3.5}

It is maximized at

\[
 c=\frac1{D+1},                                     \tag{3.6}

giving

\[
 \boxed{
 G_D^{\max}=
 \frac{\eta}{w}\frac{D}{(D+1)^2}
 \left(\frac{D-1}{D+1}\right)^{D-1}
 \sim\frac{\eta e^{-2}}{wD}>0.}                   \tag{3.7}

Thus the factor-two redundancy leaves a strict aggregate gain at every
finite outer dimension.  If (D) grows, the interpolation parameters and
analytic remainders must be chosen afterward to be (o(1/D)); the
iterated parameter order in the reference construction permits this.

## 4. Consequence for BPP

The reference paper supplies:

1. full row rank and a nonzero selected minor (Theorem 8.2 and Lemma
   11.1);
2. an arithmetic lower bound for every nonzero selected minor
   (Proposition 11.2);
3. an analytic upper bound for every selection at every labelled embedding
   (Proposition 12.3).

Equations (2.3)--(3.7) show that complete-support beta/Cayley column
operations and the complete bordered Pluecker packet preserve those
quantifiers and add a strict term (G_D^{\max}) to the normalized upper
bound.

The remaining exact check is an entry-level module identification, not
merely a row-counting problem.  In the reference matrix the chosen
additive coordinate has local coefficient block

\[
 [u^\beta](u+A)^\gamma=\binom{\gamma}{\beta}A^{\gamma-\beta}.
\]

One must identify this binomial-translation module, after the allowed
complete-support row and column operations, with the redundant beta
Hankel module of Note 2211 while retaining the theta borders.  Disjoint
simplex packets guarantee enough indices once that identity is known,
but do not prove the identity.  Note 2218 gives the abstract
\(\mathbf Q[S]\)-module equivalence and isolates the remaining effective
completion/lift.

## 5. Verification

Run

```text
python tools/check-note2217-uniform-transfer-and-packing.py
```

The checker verifies the exterior Cauchy--Binet norm inequality on exact
matrices, the weighted packet count in representative simplices, and the
optimizer and constants in (3.5)--(3.7).
