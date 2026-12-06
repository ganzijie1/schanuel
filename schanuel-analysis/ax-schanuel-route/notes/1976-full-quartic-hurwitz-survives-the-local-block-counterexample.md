# Note 1976. Full quartic Hurwitz survives the local-block counterexample

## 1. The correct global object

Put

\[
 C=C_4(K)=A_4(K)^{-1}A_4(K-1).
\]

For

\[
 \det(zI-C)=z^4-e_1z^3+e_2z^2-e_3z+e_4,                \tag{1.1}
\]

the eigenvalues of `C` have positive real part exactly when

\[
 e_1,e_2,e_3,e_4>0,
 \qquad
 \Delta_2=e_1e_2-e_3>0,
 \qquad
 \Delta_3=e_1e_2e_3-e_3^2-e_1^2e_4>0.                  \tag{1.2}
\]

This is the ordinary quartic Routh--Hurwitz criterion applied to
`det(sI+C)`.  It is global: no positivity is required of a diagonal
`2 x 2` block.

Moreover,

\[
 {\det(xA_4(K)+yA_4(K-1))\over\det A_4(K)}
 =\det(xI+yC)
 =x^4+e_1x^3y+e_2x^2y^2+e_3xy^3+e_4y^4.               \tag{1.3}
\]

Thus the four `e_j` are normalized mixed Hankel determinants.  The two
extra inequalities in (1.2), rather than local Jacobi signs, are the
new quantities requiring an arithmetic proof.

## 2. Exact minimal stress test

At `(n,K,d)=(4,4,4)`, the lower diagonal `2 x 2` block fails positive
stability:

\[
 \operatorname{tr}C_{\{2,3\}}={38919\over48880}>0,
 \qquad
 \det C_{\{2,3\}}=-{727\over391040}<0.                  \tag{2.1}
\]

Nevertheless the complete characteristic polynomial is

\[
 \det(zI-C)
 =z^4-{119\over80}z^3+{227\over320}z^2
  -{73\over640}z+{3\over640}.                           \tag{2.2}
\]

Its nontrivial Hurwitz determinants are

\[
 \Delta_2={24093\over25600}>0,
 \qquad
 \Delta_3={1588857\over16384000}>0.                    \tag{2.3}
\]

Hence the full `C` is positive stable and admits a full positive
Lyapunov metric, even though the proposed local block metric cannot
exist.  This is an exact separation between the false local gate and
the viable global gate.

## 3. What remains

For `d=4`, it is enough to prove the six inequalities (1.2) for the
terminating hypergeometric moments.  The coefficient inequalities
`e_j>0` are the four mixed-pencil coefficient signs already suggested
by the exact experiments.  The genuinely new part is the pair of
nonlinear Turan-type inequalities

\[
 e_1e_2>e_3,
 \qquad
 e_1e_2e_3>e_3^2+e_1^2e_4.                              \tag{3.1}
\]

These should be attacked directly by condensation, compound matrices,
or a signed path involution.  Establishing (3.1) only at `d=4` does not
finish arbitrary order, but it gives the first nontrivial global
Lyapunov rung without making the false local-block assumption.

Run

    python tools/check-note1976-full-quartic-hurwitz.py

