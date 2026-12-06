# Coupled Newton shell ledger agrees with the relative-minor picture

The independent coupled Newton-shell audit at degree (L=4) passes over two
large primes:

```text
matrix size 2012, modular ranks 2012/2012
boundary-after peak 1582, final boundary-after 0
```

The leading fixed-shell ranks are

```text
9,11,13,15,17,19,21,23,25,23,21,19,17,15,13,11,9,7,4,1,
0,...,0
```

and the old-boundary contribution begins exactly when the fixed-shell rank
starts to drop.  This is the same qualitative mechanism seen in the page
four/five coupled relative minors: the full map remains maximal rank while a
single fixed triangle/half block no longer carries the rank by itself.

The checker is
`tools/check-coupled-newton-shell-elimination.py`.  This is still a finite
modular certificate for the local coupled model, not an all-degree theorem;
the useful structural target is an inductive Plücker/Schur recurrence for the
boundary-after ledger.

The total source surplus of the central staircase is already available in a
closed period-four formula.  Writing (L=4m+r), its values are

\[
\sigma(L)=
\begin{cases}
11m^2+2m,&r=0,\\
59m^2+48m+9,&r=1,\\
43m^2+54m+17,&r=2,\\
27m^2+50m+23,&r=3.
\end{cases}
\]

This is not a rank proof by itself, but it gives the exact terminal defect
that the coupled old-boundary recursion must absorb.  It also shows why a
single monotone triangular minor cannot be the all-order object: the defect
has a four-phase parity/endpoint period.

The same audit at (L=5), over (p=101), has size (4240) and full modular
rank (4240).  Its boundary-after sequence is

```text
0,18,61,134,240,380,554,762,1004,1280,1590,1916,2236,2536,
2806,3040,3236,3394,3514,3596,3610,3578,3531,3480,…,121,0
```

The fixed-shell leading ranks rise to (31), then descend through
(29,27,25,…,2,0); the old-boundary ranks supply the complementary
defect.  This extends the coupled rank ledger one page beyond the previous
audit and supports the same two-phase recurrence pattern.
