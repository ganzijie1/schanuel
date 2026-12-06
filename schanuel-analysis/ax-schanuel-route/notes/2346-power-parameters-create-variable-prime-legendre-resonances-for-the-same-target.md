# Power parameters create variable-prime Legendre resonances for the same target

The resonance `3 congruent -2 mod 5` is the first member of a family that
keeps the period target fixed up to an integer multiplier.

For nonzero integers `m,n`, define
\[
 a_m={2^m+1\over2^m-1},\qquad
 b_n={3^n+1\over3^n-1}.                             \tag{1}
\]
Then
\[
 {a_m+1\over a_m-1}=2^m,qquad
 {b_n+1\over b_n-1}=3^n,                            \tag{2}
\]
so the Legendre Apéry limits satisfy
\[
 \eta_{a_m}=m\eta_3,qquad
 \eta_{b_n}=n\eta_2,qquad
 4\eta_{a_m}\eta_{b_n}=mn\log2\log3.               \tag{3}
\]
Every pair therefore represents the same rationality hypothesis, scaled by
the nonzero integer `mn`.

## 1. Resonance criterion at a variable prime

An exact calculation gives
\[
 a_m+b_n=
 {2(2^m3^n-1)\over(2^m-1)(3^n-1)}.                 \tag{4}
\]
For a prime `p` not dividing the two denominators,
\[
 \boxed{a_m\equiv-b_n\pmod p
 \quad\Longleftrightarrow\quad2^m3^n\equiv1\pmod p.} \tag{5}
\]
If the two residues are also different from `-1`, neither Legendre parameter
is `0` modulo `p`, which keeps the Frobenius boundary nondegenerate.

Thus multiplicative relations between `2` and `3` generate Legendre
two-edge resonances at varying primes while preserving the target period.
The original pair is `m=n=1` and `p=5`.

## 2. Size of the required powers

For the Hasse primes `p=7,11 mod 24`, an exact search for the minimum positive
height
\[
 h_p=m\log2+n\log3                                  \tag{6}
\]
starts with
\[
\begin{array}{c|c|c}
p&m&n\\ \hline
7&2&2\\11&2&1\\31&1&6\\59&8&1\\79&19&2\\83&10&1.
\end{array}                                        \tag{7}
\]
Empirically, for selected primes below `5000`, the median of
`h_p/sqrt(p)` is about `1.04`.  There is one structural exception below
`1000`, namely `p=683`: `ord_p(2)=22` and `ord_p(3)=31`, so their generated
subgroups have trivial intersection and no nondegenerate pair in (5).

The square-root-sized relations are promising geometrically, but they carry
a serious height cost: summing `h_p` over primes up to `P` is heuristically
of order `P^(3/2)/log P`, whereas one primitive factor `p` per prime supplies
only order `P` logarithmic content.  Therefore the resonances cannot simply
be used as independent auxiliary approximants.

## 3. Role in the rectangular route

The family (1) is useful only if the interpolation determinant amortizes the
parameter heights over a two-dimensional `(m,n)` region.  Its advantage is
that both required structures are now present in one family:

- equation (3) keeps every square tied to `log 2 log 3`;
- equation (5) lets different primes impose different two-edge congruences.

The next lemma is to extend Note 2344 from `(3,-2,5)` to a general resonant
triple `(a_m,-b_n,p)`.  At coefficient level `p^r`, Legendre Lucas
congruences make `P_{p^r}(a_m)` congruent to `a_m`, so the same derivative
argument should give a single primitive factor `p`, provided
`a_m` is not `0,+-1 mod p` and the congruence in (5) is simple.

Checker: `tools/check-note2346-variable-prime-legendre-resonance.py`.
