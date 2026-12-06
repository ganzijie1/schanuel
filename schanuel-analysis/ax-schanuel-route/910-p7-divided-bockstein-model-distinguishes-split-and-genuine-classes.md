# The p=7 divided-Bockstein model distinguishes split and genuine classes

## Status

`MODEL THEOREM` / `TARGET INTERFACE`.  The calculation below is exact for the
displayed (2\times2) companion matrices.  It is not yet the numerical Airy
return calculation, because the actual p=7 return coefficients and the
cross-Fitting covector have not been extracted from the construction.

## 1. The test

Take

\[
C_{7,\tau}=\begin{pmatrix}0&1\\-7&\tau\end{pmatrix},\qquad
\alpha=e_1,\qquad \beta=e_2^t,
\]

and define

\[
D_T=\det(C_{7,\tau}^T)=7^T,
\qquad
N_T=\beta\,\operatorname{adj}(C_{7,\tau}^T)\,\alpha,
\qquad
\tau_T=N_T/D_T.
\]

The numerator is the first divided linking/Bockstein class visible through
the framed upper-right channel.  A zero means that this toy interface splits;
a unit numerator would erase the residual (p)-adic layer; a nonzero
nonunit is the desired local shape.

## 2. Exact outcomes

For τ=0 the sequence is periodic and has zeros at every even (T):

\[
N_1=7,\;N_2=0,\;N_3=-7^2,\;N_4=0,\;N_5=7^3,\ldots
\]

Thus the unperturbed toy companion is a split/periodic failure, not a proof
of a surviving residual class.  One must either choose an admissible odd
return length or use the actual nonzero Airy coupling.

For τ=1, the exact values for (1\le T\le15) have

\[
N_T\ne0,\qquad v_7(N_T)=1,
\qquad v_7(\tau_T)=1-T.
\]

Hence (N_T) is a genuine nonzero nonunit for every tested (T>1), while
the divided class has increasing negative valuation.  This is precisely the
local pattern required before an adelic/global argument can use the quotient
degree; it is not itself a global lower bound.

The result is mechanically checked by
`tools/check_p7_divided_bockstein_model.py`.

## 3. Consequence for the proof route

The local computation removes one ambiguity in Note 909: the framed upper-right
block can carry a nontrivial divided class, but only after its coupling is
proved not to vanish modulo the Airy image.  The next concrete task is therefore

1. extract the actual p=7 companion coefficients ((\delta,\tau)) from the
   Airy return construction;
2. compute the actual cross-Fitting covector \(\beta\), not merely (e_2^t);
3. prove that the resulting (N_T) represents the same first-Fitting ideal
   that controls the filtered quotient.

Until these three steps are done, the two-radius exceptional-intersection
   argument remains conditional and Schanuel's conjecture is neither proved
   nor refuted.
