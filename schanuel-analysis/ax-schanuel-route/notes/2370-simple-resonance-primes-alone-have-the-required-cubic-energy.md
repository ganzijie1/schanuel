# Simple resonance primes alone have the required cubic energy

The local-intersection formulation of Note 2369 isolates a much smaller
candidate arithmetic theorem.

For `p>3`, set
\[
 r_p(M)=\deg\gcd(f_M,g_M\bmod p).                 \tag{1}
\]
Because both node polynomials split, this is exactly
\[
 r_p(M)=\sum_{c\in\mathbb F_p^\times}
 \min\bigl(\#\{m\leq M:2^m=c\},
            \#\{n\leq M:3^{-n}=c\}\bigr).        \tag{2}
\]
The companion-ring invariant-factor theorem gives
\[
 r_p(M)=\#\{i:p\mid d_{i,M}\}.                   \tag{3}
\]
In particular, if `r_p(M)=1`, every `p`-adic unit of the resultant lies in
the largest Smith factor:
\[
 v_p(d_{M,M})=v_p(R_M).                            \tag{4}
\]

Define the simple-resonance energy
\[
 E_1(M)=\sum_{r_p(M)=1}v_p(R_M)\log p.            \tag{5}
\]
Exact factorization at `M=24` gives
\[
 {E_1(24)\over24^3}=0.5558052531\ldots,           \tag{6}
\]
whereas the required Cauchy threshold is
\[
 {\log6\over6}=0.2986265782\ldots .               \tag{7}
\]
Thus simple vertical intersection points alone have a factor `1.861...`
numerical margin.  The total resultant energy at the same level is
`.933170...`; the layers `r_p=2` and `r_p=3` contribute `.112118...` and
`.049539...`, respectively.

## 1. A clean sufficient theorem

The finite arithmetic side would follow immediately from
\[
 \boxed{\liminf_{M\to\infty}{E_1(M)\over M^3}
       >{\log6\over6}.}                            \tag{8}
\]
Unlike the full two-dimensional LCM statement, (8) counts only primes for
which the special fibre has one common branch; no multibranch Smith
distribution remains.

## 2. The Wieferich caveat

It is tempting to prove (8) from an inequality
\[
 v_p(d_M)\leq2v_p(d_{M-1})\quad(r_p\geq2).        \tag{9}
\]
All primes in the exact Smith spectra through `M=20` satisfy (9), and the
worst cases attain equality.  But (9) is not a formal consequence of being
a zero-dimensional complete intersection: a local spectrum `(1,K)` is
possible in general.  In this family it would correspond to one
`p^K`-close exponential resonance together with a second merely transverse
mod-`p` resonance.  Excluding such behaviour uniformly is a higher
Wieferich/squarefull-value problem and is not proved here.

Therefore (6) is strong evidence and (8) is a sharply isolated sufficient
lemma, not a completed number-theoretic proof.  A safer route is to use the
two flattening columns and retain the top two local Smith lengths, thereby
absorbing every prime with `r_p<=2` without invoking (9).

Checker: `tools/check-note2370-simple-resonance-energy.py`.
