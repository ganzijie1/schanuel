# The first rectangular Hadamard Fitting minor has 5-primary content

The coefficient-level two-edge square of Notes 2341--2342 can be tested on
the four rational Hadamard germs
\[
 U=A_3\star A_2,quad X=H_3\star A_2,quad
 Y=A_3\star H_2,quad Z=H_3\star H_2.                \tag{1}
\]
Let the `n`-th coefficient row be
\[
 R_n=(u_n(3)u_n(2),,v_n(3)u_n(2),
      ,u_n(3)v_n(2),,v_n(3)v_n(2)).                \tag{2}
\]

## 1. The first truncation is full rank

For `n=0,1,2,3`, the rational matrix is
\[
\begin{pmatrix}
1&0&0&0\\
6&2&3&1\\
143/2&99/4&39&27/2\\
1071&2227/6&588&1834/9
\end{pmatrix},                                     \tag{3}
\]
with
\[
 \det(3)=-{25\over12}.                              \tag{4}
\]
Thus the two edge columns `X,Y` are genuinely independent over `Q`; the
rectangular proposal does not collapse at its first possible truncation.

Clearing each row by its least common denominator gives scales
\[
 (1,1,4,18)                                         \tag{5}
\]
and Smith form
\[
 \operatorname{SNF}=\operatorname{diag}(1,1,1,150). \tag{6}
\]
After localizing away from the unavoidable sheet denominators `2` and `3`,
the first Fitting index is therefore `25`.

## 2. One factor of 5 survives longer prefixes

For every prefix of rows `R_0,...,R_{N-1}`, clear each row minimally and
take the gcd of all maximal `4 by 4` minors.  Exact computation gives
\[
\begin{array}{c|cccccccc}
N&4&5&6&7&8&\cdots&18\\ \hline
\gcd&150&150&30&10&10&\cdots&10.
\end{array}                                        \tag{7}
\]
Hence at least one 5-primary Fitting factor survives every tested prefix.
The corresponding observed mod-5 edge kernel is particularly simple:
\[
 \boxed{X+Y=0\pmod5}.                               \tag{8}
\]

The structural explanation is the parameter resonance
\[
 3\equiv-2\pmod5,                                   \tag{9}
\]
together with the parity laws
`u_n(-a)=(-1)^n u_n(a)` and
`v_n(-a)=(-1)^{n-1}v_n(a)`.  Away from denominator jumps this immediately
gives (8).

## 3. What is and is not proved

Equation (6) is the first actual Fitting minor of the proposed two-edge
Hadamard block, and (8) is a concrete arithmetic coupling between those
edges.  It is not yet an asymptotic content theorem.  At indices divisible
by `5`, minimal denominator clearing interacts with the recurrence division
by `n+1`; a proof of (8) for all levels needs an integral divided-recurrence
argument.  Moreover, a single persistent factor `5` has zero quadratic
energy and cannot by itself beat the archimedean budget.

The next useful lemma is therefore precise: prove the all-level mod-5 edge
relation in the minimally saturated row lattice, then determine whether its
Bockstein lifts at levels `5^r` create growing 5-adic Fitting length.  This is
the natural multilevel replacement for the failed Frobenius repetition of
Note 2333.

Checker: `tools/check-note2343-first-hadamard-fitting-content.py`.
