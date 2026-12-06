# Only the active maximal-valuation lift remains

The old-oriented split of Note 2397 is too coarse.  Fix a prime and write

\[
 A=\sum_s v_p(P_{M,s}),\quad u=\max_s v_p(P_{M,s}),
 \qquad
 B=\sum_t v_p(N_t),\quad v=\max_t v_p(N_t).
\]

The multiplicity residual has exponent

\[
 r=\min(A,B)-\min(u,v).
\]

But the new repetition content already has exponent $A-u$.  The elementary
inequality

\[
 \boxed{r\le (A-u)+(u-v)_+}
\tag{2398.1}
\]

follows from $\min(A,B)\le A$.  Thus one must not charge all of $r$ to
the old box when $u>v$.

Define the exact active-lift correction

\[
 Z_M=
 \frac{R_M^{\rm mult}}
 {\gcd(R_M^{\rm mult},C_M^{\rm new})}.
\tag{2398.2}
\]

Primewise,

\[
 \boxed{
 v_p(Z_M)
 =\max\{0,u-v-(A-B)_+\}
 \le (u-v)_+.}
\tag{2398.3}
\]

Consequently

\[
 \boxed{
 R_M^{\rm mult}\mid C_M^{\rm new}Z_M.}
\tag{2398.4}
\]

The first factor is already paid by Note 2397.  The only remaining local
mass is therefore a prime-power lift in one largest new radial factor
beyond the largest valuation attained by every old cell.

If $v_p(Z_M)>0$, then $v\ge1$ because the prime is active in the old box.
Hence

\[
 v_p(Z_M)\le u-v\le u-1.
\]

It follows that $Z_M$ divides the powerful packet $W_M$ of Note 2393, but
is usually far smaller: it retains only powerful primes already active in
the old box and only their new record increment.

## Why the old-oriented packet gave a false obstruction

At $M=22,p=11$ one has

\[
 (A,B,u,v)=(10,39,2,1),\qquad r=9.
\]

The new repetition content pays $A-u=8$ units.  Therefore the true active
lift is only one unit of $11$, although the old-oriented split assigned all
$11^9$ to the old side.

The full old-oriented one-step conjecture from Note 2397 indeed fails:

\[
 R_{22}^{\rm old}=11^9 19^2,
\qquad
 \gcd(R_{22}^{\rm old},d_{20,21}k_{1,22})=11^7 19^2.
\tag{2398.5}
\]

The missing factor is $11^2$.  In contrast,

\[
 Z_{22}=11\cdot19
\]

and this corrected packet is already contained in $d_{20,21}$.

## Exact profile

Through $M=50$, the largest observed value of
$M^{-2}\log Z_M$ is

\[
 \frac{2\log7}{6^2}=0.108106119\ldots
\]

at $M=6$, where $Z_6=7^2$.  Except for $Z_6=7^2$ and the factor $5^3$
in $Z_{41}$, every observed active-lift exponent is one.  This is evidence,
not an asymptotic proof.

The remaining theorem is now narrower than a squarefull-value conjecture:
one needs a multilevel Hermite/theta argument that absorbs only record
valuation increments at primes which already occurred on a different old
ray.  No estimate for the full powerful part of every cyclotomic value is
required.

## Verification

Run

    python tools/check-note2398-active-maximal-lift.py

The checker verifies (2398.2)--(2398.4) through $M=50$ and independently
computes the exact Smith counterexample (2398.5).
