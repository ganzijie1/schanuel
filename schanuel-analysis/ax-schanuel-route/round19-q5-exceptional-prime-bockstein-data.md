# Q=5 exceptional-prime Bockstein certificate

## Status

`EXACT FINITE CERTIFICATE` for `p=103,109`, both starting weights
`K=6,48`, and all three pairs of parity sheets.

## Result

On the curve at `lambda=-1/2`, direct point counts give

\[
 a_{103}=12,\qquad a_{109}=-14.
\]

Both reductions are ordinary.  For the invariant derivation `D`, the
characteristic-`p` identity `D^p=a_pD` makes the step-six rows satisfy

\[
 R_{i+t_p}=a_pR_i\pmod p,
 \qquad t_p=\frac{p-1}{\gcd(6,p-1)}.
\]

Thus `t_103=17` and `t_109=18`.  Every one of the six `24 x 24` matrices
has the corresponding raw rank.  The checker then replaces each repeated
row by

\[
 \frac{R_{i+t_p}-a_pR_i}{p}.
\]

All twelve resulting Bockstein matrices have rank `24` modulo the relevant
prime.  It follows that

\[
 v_{103}(\det C_{5,K})=7,\qquad
 v_{109}(\det C_{5,K})=6
\]

for every sheet pair and both starting weights.  The local Smith profiles
are exactly

\[
 (0^{17},1^7)\quad\text{and}\quad(0^{18},1^6).
\]

These valuations equal the first Kummer content
`sum_c binom(L_c,2)`.  Hence `103` and `109` contribute no additional
Smith content after the correct Hasse--Bockstein saturation.

## Reproduction

Run:

```powershell
python ax-schanuel-route\check-q5-exceptional-prime-bockstein.py
```

The checker constructs the `Q=5` packet polynomials from the existing exact
division-polynomial module; it does not use stored packet coefficients.
