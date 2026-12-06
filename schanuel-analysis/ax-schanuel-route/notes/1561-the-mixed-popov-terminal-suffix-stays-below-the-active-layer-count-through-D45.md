# Note 1561. The mixed-Popov terminal suffix stays below the active-layer count through (D=45)

Note 1555 introduced the prime-dependent terminal suffix

\[
 b(D)=R(D)-\operatorname{lcp}\{\operatorname{LP}_{D,p}:D<p<T(D)\},
\]

where \(\operatorname{LP}_{D,p}\) is the complete shifted
Newton--Popov leading-position sequence of the first-Bockstein-saturated
matrix and `lcp` denotes the longest common prefix over all relevant primes.
Note 1559 proves that the horizontal symbol has at most two critical states
per active Newton layer, but does not prove a comparison theorem for
\(b(D)\).  This note extends the exact finite experiment and measures the
sharper candidate bound \(b(D)\le L_D\), where \(L_D\) is the number of
active layers in the retained high Ferrers window.

## 1. Direct arithmetic method

For every pair \((D,p)\), the checker constructs the compatible high-window
matrix directly over \(\mathbf Z/p^2\).  Row \(r\) is divided by \(p\)
exactly when \(pr<T\), then reduced modulo \(p\).  It next applies the full
ordinary-power to central-Newton transition and scalar row reduction in the
shifted Schreyer order

\[
                         (q+v,v,q).
\]

Thus no rational determinant, floating-point rank, sampled prime, or
predicted pivot is used.  Every prime in \(D<p<T(D)\) is included.  Parallel
workers only distribute independent primes; each completed prime can be
appended to a JSONL cache, so interruption does not change or erase the
certified profiles.

As a cross-check, a second implementation reconstructs only \(U_1\) over
\(\mathbf Z/p^2\), forms

\[
 C_p=(U_1+Q_p)/p,
\]

and generates the mixed family from \(C_pQ_p^{r-1}\) and \(Q_p^r\).  It
reproduces all five complete \(D=21\) patterns, including the \(p=41\)
boundary pivot and the \(p=73\) coupled row.  It is slower in high degree
because the reduced \(C_p\) layers become dense, so the direct arithmetic
implementation is used for the extended scan.

## 2. New exact records

The newly completed all-prime records are

\[
\begin{array}{c|c|c|c|c|c|c|c}
D&T&R&\#\{p\}&\#\text{patterns}&L_D&b(D)&b(D)/L_D\\ \hline
41&449&10&73&5&10&3&0.300\\
42&470&10&78&8&9&1&0.111\\
43&492&11&80&6&10&2&0.200\\
44&515&11&83&6&9&2&0.222\\
45&538&11&85&8&10&3&0.300
\end{array}
\]

Combined with Note 1555's complete scan through \(D=40\), the largest
observed suffix remains

\[
                         b(39)=4,
\]

where \(L_{39}=10\), hence \(b(39)/L_{39}=0.4\).  Earlier local maxima
\(b(14)=b(17)=b(28)=3\) have respectively
\(L_D=7,8,9\).  In particular, every tested degree through \(45\) satisfies

\[
                         b(D)\le L_D,
\]

and the maximum observed ratio among these listed extremal cases is
\(3/7\), at \(D=14\).  The constant conjecture \(b\le3\) remains false
because of \(D=39\), while no further growth appears at
\(D=41,42,43,44,45\).

## 3. Status of the mathematical claim

This is finite exact evidence, not an all-\(D\) theorem.  In particular it
does not show that horizontal unit cancellations lift through the complete
Newton reduction, nor that the terminal Schur determinant is a unit.  The
surviving target is the filtered comparison

\[
       b(D)\le L_D=O(D^{1/3}),
\]

followed by nonsingularity and arithmetic primitivity of the resulting
\(L_D\)-dimensional coupled Schur block.  The scan supports using one state
per active layer as the next sharp target, improving the already proved
two-critical-states-per-layer horizontal-symbol bound, but cannot replace
that comparison proof.

`tools/scan-mixed-popov-terminal-schur-block.py` performs the direct scan,
prints \(L_D,b(D),b(D)/L_D\), supports parallel all-prime enumeration and
resumable per-prime JSONL caching, and asserts the finite inequality only
over the degrees actually requested.
