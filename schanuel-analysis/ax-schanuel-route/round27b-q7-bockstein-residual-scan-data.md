# Round 27b: finite `Q=7` Bockstein residual scan

## Scan definition

This finite scan covers good ordinary primes

\[
 47\leq p\leq400,qquad
 t_p=(p-1)/\gcd(6,p-1)\geq24,                                  \tag{1.1}
\]

all three sheet pairs `01,02,12`, and starting weights `K=4,6` at the fixed
fibre `lambda=-1/2`.  There are 52 eligible primes and 312
prime/pair/weight cases.

The test is not `rank(C mod p)`: that detects the expected comparison
defect.  Every repeated row is first replaced by

\[
 \frac{R_{c+t_p}-a_p^{,6/\gcd(6,p-1)}R_c}{p},                 \tag{1.2}
\]

and the resulting saturated first-Bockstein matrix `B` is tested modulo
`p`.  Because `t_p>=24`, every residue class has length at most two, so one
divided page exhausts the forced Hasse repetitions.

The scanned primes are:

```text
53,59,71,83,89,101,107,113,131,137,149,151,157,163,167,173,
179,181,193,197,199,211,223,227,229,233,241,251,257,263,269,
271,277,281,283,293,307,311,313,317,331,337,347,349,353,359,
367,373,379,383,389,397
```

## Unique residual hit

Exactly one of the 312 matrices is singular:

\[
 (p,\text{sheets},K,\operatorname{rank}B\bmod p)
 =(59,12,4,47).                                                 \tag{2.1}
\]

Here

\[
 a_{59}=-4,qquad t_{59}=29,qquad
 a_{59}^3=-64.                                                  \tag{2.2}
\]

An exact lift through `59^8`, checked independently at precisions six and
seven, gives

\[
\begin{array}{c|ccc}
K&\operatorname{Smith}(C)&\operatorname{Smith}(j)&
  \operatorname{Smith}(B)\\ \hline
4&(0^{29},1^{18},2)&(0^{29},1^{19})&(0^{47},1)\\
6&(0^{29},1^{19})&(0^{29},1^{19})&(0^{48}).
\end{array}                                                     \tag{2.3}
\]

Thus the `K=4` fixed-fibre residual length is one.  Lengths add as
`20=19+1`, but the middle quotient is not the split module
`(R/59)^20`: one comparison class and the residual class glue into an
`R/59^2` elementary divisor.  Its local two-dimensional model is the same
formal transmission block as in Round 26,

\[
 \begin{pmatrix}59&1\\0&\mu\end{pmatrix}
 \sim\operatorname{diag}(1,59\mu),                              \tag{2.4}
\]

with `mu=59` at this fixed fibre.  This establishes an internal nonsplit
linking mechanism; it does not construct an exponential normal function or
identify `mu` with an exponential residual.

## Global-content warning

Equation (2.3) is fixed-fibre evaluation data.  Round 24 found that the raw
lowest-frequency row factor for `Q=7,K=6` contains `59^19`, but such an
explicit Cauchy--Binet factor is not the collected primitive q-series
content.  No collected `Q=7,p=59` Tate-series determinant has been computed
here, and `K=4` was not covered by that Round 24 factor table.

Therefore (2.1) is a genuine saturated fixed-fibre residual within this
finite scan, but it is not yet proved to be a specialization-only divisor.
That comparison requires a collected global q-series computation analogous
to Round 25.

No claim is made outside the stated prime range, sheet pairs, or weights.

## Reproduction

```text
python ax-schanuel-route/check-q7-bockstein-residual-scan.py
```

The checker uses exact arithmetic modulo `p^2` for the scan and `59^8` for
the unique hit.  It reconstructs the level-seven packets and runs in about
25 seconds on the current machine.
