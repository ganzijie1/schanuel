# Note 1795. Infinite integer radial zeros force an exponential period

## 1. A second exact compression target

Notes 1791 and 1794 show why rational accumulation and finite integer
stacking do not by themselves give the missing fixed envelope.  There is,
however, a useful intermediate target which does not require finite
accumulation.

Let (c=(c_1,\ldots,c_n)\in\mathbf C^n), put
(P=(c,e^c)\), and let

\[
 F(X,Y)=\sum_{u\in U} A_u(X)Y^u
 \in\overline{\mathbf Q}[X_1,\ldots,X_n,
                          Y_1^{\pm1},\ldots,Y_n^{\pm1}].       \tag{1.1}
\]

On the integer radial orbit,

\[
 a_q:=F(qc,e^{qc})
     =\sum_{u\in U} A_u(qc)\lambda_u^q,
 \qquad \lambda_u=e^{u\cdot c}.                              \tag{1.2}
\]

This is a polynomial-exponential sequence, hence a linear recurrence
sequence over the characteristic-zero field
(\overline{\mathbf Q}(c,e^c)\).

> **Integer radial-zero theorem.**  Suppose infinitely many positive
> integers (q) satisfy (a_q=0).  After discarding the terms for which
> (A_u(tc)\) is identically zero, either the radial restriction of (F)
> is identically zero, or there are distinct surviving exponents (u,v)
> such that
> \[
>       e^{d(u-v)\cdot c}=1                              \tag{1.3}
> \]
> for some positive integer (d).  Equivalently,
> \((u-v)\cdot c\in 2\pi i\mathbf Q\).

Thus, if (c_1,\ldots,c_n,2\pi i) are linearly independent over
\(\mathbf Q\), one fixed non-additive Laurent equation cannot vanish at
infinitely many integer radial samples.  In that nonperiodic case, an
infinite integer sample set is already as contradictory as the
accumulating sample set sought by OTCRC.

This is not a proof of Schanuel: the original coordinates are only assumed
independent among themselves, and their span may contain (2\pi i).
The theorem splits the missing bridge into a nonperiodic case and a
kernel-containing case rather than eliminating it.

## 2. Proof by Skolem--Mahler--Lech

Each polynomial (A_u(qc)\) belongs to
(K[q]\), where (K=\overline{\mathbf Q}(c,e^c)\).  Consequently (1.2)
is annihilated by

\[
 \prod_{u\in U}(E-\lambda_u)^{1+\deg A_u(qc)},                 \tag{2.1}
\]

where (E(a)_q=a_{q+1}).  The Skolem--Mahler--Lech theorem says that the
zero set of this characteristic-zero recurrence is a finite union of a
finite set and full arithmetic progressions.  Infinitely many zeros
therefore give integers (a\ge0,d\ge1) with

\[
                         a_{a+kd}=0\quad(k\ge0).               \tag{2.2}
\]

Substitution into (1.2) gives

\[
 \sum_{u\in U}
  \lambda_u^a A_u((a+kd)c)(\lambda_u^d)^k=0.                  \tag{2.3}
\]

Polynomial-exponential functions with distinct nonzero bases are linearly
independent over (K[k]\).  Grouping (2.3) by the value of
(\lambda_u^d\), the polynomial coefficient of each group must vanish.
If every group is a singleton, every surviving
(A_u((a+kd)c)\) vanishes identically in (k\), hence every
(A_u(tc)\) vanishes identically in (t\); this is precisely the purely
additive radial case.  Otherwise a group contains (u\ne v), and

\[
 \lambda_u^d=\lambda_v^d,
\]

which is (1.3).  Finally, the kernel of the complex exponential is
(2\pi i\mathbf Z\), so (1.3) is equivalent to the asserted rational
period relation.

No height estimate is used here.  The price is that one must first produce
one fixed equation on infinitely many integer samples.

## 3. How this changes the target

The earlier radial target demanded rational (q_j\to1), because an
analytic identity theorem then turns exact values into a germ.  The
integer theorem provides a different route:

\[
\begin{array}{c}
\text{one fixed Laurent equation on infinitely many }[q]P
\\[2mm]\Downarrow\\[-1mm]
\text{purely additive radial equation, or }(u-v)\cdot c\in2\pi i\mathbf Q.
\end{array}                                                   \tag{3.1}
\]

Hence a successful integer-level interpolation determinant need not
produce an accumulating sequence.  It must instead satisfy three exact
conditions:

1. the descended equation has support independent of (q);
2. it is not in the additive-line ideal;
3. either the construction excludes toric torsion collisions, or a
   separate argument handles the case
   (2\pi i\in\operatorname{span}_{\mathbf Q}(c)).

The third clause is essential.  Schanuel for a tuple containing
(2\pi i) is still open: after a rational change of basis it asks for the
relative transcendence contributed by \(\pi\) over the remaining
exponential field.  Lindemann's theorem proves only that \(\pi\) is
transcendental over \(\overline{\mathbf Q}\), not over that field.

## 4. Interaction with finite amplification

For each fixed finite (Q), Note 1794 says that the stacked orbit is only
one closed copy of the original variety.  Note 1795 uses a genuinely
infinite assertion: the same descended (F) must work for infinitely many
integers.  This is exactly where recurrence rigidity enters.  A sequence
of changing equations (F_q), or equations whose Newton support grows
with (q), does not meet the hypothesis.

The remaining geometric/arithmetic compression problem can therefore be
stated in two alternative forms.

* **Accumulating form:** produce OTCRC/LRC as in Notes 1759, 1762, 1791.
* **Integer form:** produce one fixed non-additive equation on infinitely
  many integer orbit points, then handle or exclude the exponential-period
  branch in (1.3).

The integer form avoids Kummer denominators.  It does not avoid the need
for uniform support, and the norm/Newton-polytope calculation in Note 1792
quantifies that remaining obstruction.

## 5. Status

The recurrence dichotomy is unconditional.  It creates a sharper target
for integer multi-level theta or interpolation constructions, but neither
the fixed equation nor the kernel-containing branch has been proved.
Accordingly this note does not prove Schanuel's conjecture.

