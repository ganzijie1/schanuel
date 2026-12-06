# Note 1577. The corrected causal potential removes the bare capacity jump

The causal cokernel \(c_a\) is monotone, but Note 1569 shows that its bare
row--column contribution can jump by 17 at \((D,a)=(4838,35)\).  This note
separates that contribution exactly.  The resulting rank-defect potential has
an unconditional Schur formula and a corrected flagged-Pascal target.  The
formula is proved below; the uniform endpoint bound is still open.

## 1. The smaller-side rank defect

Write the stage-\(a\) causal prefix as

\[
 A_a:X_{\le a+1}\longrightarrow Y_{\le a},
 \qquad
 C_a=\dim X_{\le a+1},\quad R_a=\dim Y_{\le a},\quad
 r_a=\operatorname {rank}A_a.
\]

Put

\[
 c_a=R_a-r_a,\qquad d_a=(R_a-C_a)_+,\qquad
 \boxed{\rho_a=c_a-d_a=\min(R_a,C_a)-r_a}.                    \tag{1.1}
\]

Thus \(d_a\) is forced by dimensions, while \(\rho_a\) is the failure to have
maximal possible rank.  In particular

\[
 \operatorname {null}A_a=(C_a-R_a)_++\rho_a.                  \tag{1.2}
\]

This is the potential relevant to the Newton--Morse defect.

## 2. Exact full-old-kernel Schur identity

At stage \(a\), use Note 1567's block notation

\[
 A_a=\begin{pmatrix}F&0\\G&H\end{pmatrix},
 \qquad
 F=A_{a-1}:X_{\le a}\longrightarrow Y_{<a},                   \tag{2.1}
\]

and set

\[
 W_a=HX_{a+1}+G\ker F\subseteq Y_a.                            \tag{2.2}
\]

The old image contributes \(\operatorname {rank}F\) independent directions.
After eliminating its first component, the new independent directions are
exactly \(W_a\).  Hence

\[
 \boxed{r_a-r_{a-1}=\dim W_a}.                                 \tag{2.3}
\]

This is equivalent to Note 1567's recurrence
\(c_a-c_{a-1}=\dim Y_a-\dim W_a\).

Define the newly available smaller-side capacity

\[
 \mu_a=\min(R_a,C_a)-\min(R_{a-1},C_{a-1}).                    \tag{2.4}
\]

There is also a useful closed form.  Put \(s_a=C_a-R_a\) and
\(y_a=\dim Y_a=R_a-R_{a-1}\).  Since
\(\min(R_a,C_a)=R_a+\min(0,s_a)\),

\[
 \boxed{\mu_a=y_a+\min(0,s_a)-\min(0,s_{a-1}).}                \tag{2.5}
\]

Subtracting (2.3) from (2.4) proves the all-parameter identity

\[
 \boxed{\rho_a-\rho_{a-1}=\mu_a-\dim W_a}.                     \tag{2.6}
\]

Equivalently,

\[
 c_a-c_{a-1}=(d_a-d_{a-1})+(\mu_a-\dim W_a).                  \tag{2.7}
\]

Formula (2.6) removes the pure capacity jump.  At \((4838,35)\), the
smaller-side dimension does not grow: \(\mu_{35}=0\).  Consequently the
17-dimensional row surplus contributes nothing positive to
\(\rho_{35}-\rho_{34}\); that increment equals
\(-\dim W_{35}\le0\).

For two steps one obtains, without any new assumption,

\[
 \rho_a-\rho_{a-2}
 =\mu_{a-1}+\mu_a-\dim W_{a-1}-\dim W_a.                       \tag{2.8}
\]

Thus an odd--even pairing is available if a one-stage endpoint injection is
too rigid.

## 3. Corrected flagged Hermite--Pascal lemma

The natural one-step statement is now

> **Corrected flagged augmentation conjecture.**  For the complete high-window
> Newton normal form and every \(p>D\),
> \[
>                    \dim W_a\ge\mu_a-16.                      \tag{3.1}
> \]

By (2.6), this is exactly

\[
                         \rho_a-\rho_{a-1}\le16.               \tag{3.2}
\]

It asks a retained maximal old minor to gain the newly available smaller-side
capacity, not to pivot every new target row.  This distinction is precisely
what the \(D=4838\) stress test requires.

The proposed endpoint set is unchanged from Note 1569:

\[
 \partial_p I_{a-1}^{(D)}\cup\partial_p I_a^{(D)}\cup
 \partial_p I_{a+1}^{(D)}\cup\partial_p J_a^{(D-1)}.           \tag{3.3}
\]

Every interval has length less than \(p\), splits into at most two Lucas runs,
and supplies at most four endpoints, giving sixteen in total.  On an
admissible pair of runs, Lucas reduces the entries to an ordinary Pascal
block and the consecutive minor is a \(p\)-unit Vandermonde/Hermite
determinant.  This proves the required pivots inside each already admissible
run block.

The missing statement remains global: after retaining an arbitrary maximal
old minor, one must construct \(\mu_a-16\) augmenting paths whose Lucas blocks
are admissible and then prove that high-window Newton reduction preserves the
chosen augmentation modulo the endpoint rows.  Monicity alone does not prove
the latter restriction.  Therefore (3.1) is a precise conjecture, not a
theorem in this note.

A stronger constant four is compatible with all current exact data, but the
four-interval endpoint count does not prove it.  A possible paired substitute
is

\[
 \dim W_{a-1}+\dim W_a
 \ge\mu_{a-1}+\mu_a-C_2,                                      \tag{3.4}
\]

equivalently \(\rho_a-\rho_{a-2}\le C_2\).  Exact data support \(C_2=3\),
again without an all-degree proof.

## 4. Consequence of the corrected conjecture

Since \(\rho_{-1}=0\), summing (3.2) over the \(L_D\) active target layers
would give

\[
                         \rho_{L_D-1}\le16L_D.                 \tag{4.1}
\]

At the full window, (1.2) and Note 1563's proved bound
\((S_D-S_{D-1})_+\le2L_D\) would then imply

\[
 \operatorname {null}A\le18L_D,\qquad
 \boxed{\epsilon(D,p)\le18L_D=O(D^{1/3})}.                    \tag{4.2}
\]

This route does not require a constant bound for the original cokernel
increments \(c_a-c_{a-1}\).

## 5. Exact audit

The checker tools/check-corrected-rank-defect-potential.py verifies (1.1),
(2.3), and (2.6) from exact modular ranks.  With three sampled relevant primes
in every degree through \(D=60\), the largest observed one-step increment of
\(\rho\) is three.  The largest same-parity two-step growth is also three;
separated by target-layer parity, the one-step maxima are two on even layers
and three on odd layers.  One-prime continuation through \(D=100\) still has
both maxima equal to three.

The prime-independent capacity audit through \(D=10000\) finds
\(\mu_a\le\dim Y_a\) everywhere tested, so dimensions alone force no positive
increment of \(\rho\) in that range.  This last statement is finite evidence,
not an all-degree proof.  No counterexample to \(C=4\), \(C=16\), or the
paired constant four is currently known.
