# Note 1570. The \(D=45,p=59\) rescue minors have a two-term Bezout certificate and a reversible-window target

Note 1568 isolates the first high-degree hidden resonance. At
\((D,p)=(45,59)\), the generic last Popov minor vanishes, but the immediately
adjacent column rescues the rank. Note 1558 shows that the global Fitting
problem necessarily needs several minors and height-aware Bezout
coefficients. This note computes the complete adjacent diagonal packet at
the resonance and gives an all-ring recurrence lemma which would turn such
packets into a uniform local covering theorem.

## 1. The adjacent rescue packet

Fix the ten common leading columns

\[
\begin{split}
J={}&((549,3),(551,1),(548,3),(549,2),(550,1),\\
    & (551,0),(545,5),(547,3),(548,2),(549,1)).
\end{split}
\]

Along the next total-degree diagonal take

\[
 c_j=(544+j,5-j),\qquad 0\le j\le5,
\]

and put \(\Delta_j=\det M[J\cup\{c_j\}]\). Here \(M\) is the canonical
\([0,58]\)-integer lift of the completely Newton-reduced,
first-Bockstein-saturated matrix over \(\mathbf F_{59}\). Exact integer
determinants give

\[
\begin{array}{c|r|c}
j&\Delta_j&\Delta_j\bmod59\\ \hline
0& 381087079409886624&0\\
1& 567356292692017284&21\\
2&-392189786020653588&54\\
3&-516047549284090404&20\\
4& 195689525431513476&15\\
5&-377285907202543668&0
\end{array}
\]

Thus the first adjacent move \(c_0\to c_1\) already rescues the prime 59.
More strongly,

\[
                    \gcd(\Delta_0,\ldots,\Delta_5)=12,             \tag{1.1}
\]

and every three consecutive determinants have gcd 12. The first two alone
have the exact identity

\[
\begin{split}
 &9024216672219549\,\Delta_0\\
 &\qquad-6061468639504421\,\Delta_1=12.              \tag{1.2}
\end{split}
\]

Since 12 is a unit in \(\mathbf Z[1/45!]\), this particular lifted packet is
covered by two adjacent minors at every prime greater than 45. The Bezout
coefficients in (1.2) are large, as anticipated by Note 1558; their
logarithmic height is nevertheless below the determinant height and is
consistent with Note 1562's general effective Bezout estimate.

This integer gcd belongs to the canonical lift of the \(p=59\) saturated
matrix. It is not the characteristic-zero primitive Fitting gcd and is not
an all-prime proof.

## 2. Reversible-window Bezout lemma

The finite packet suggests the following exact mechanism.

**Lemma 2.1 (reversible minor windows).** Let \(A\) be a commutative ring,
let \(B\) be an \(R\times(R-1)\) matrix, and let \(c_j\in A^R\). Put
\(\Delta_j=\det[B\mid c_j]\). Suppose that for some \(s\), in
\(A^R/\operatorname{im}B\),

\[
 [c_{j+s}]=u_j[c_j]+\sum_{k=1}^{s-1}a_{j,k}[c_{j+k}],\qquad
 u_j\in A^\times.                                      \tag{2.1}
\]

Then the consecutive determinantal ideals

\[
 I_j=(\Delta_j,\ldots,\Delta_{j+s-1})                  \tag{2.2}
\]

are independent of \(j\).

**Proof.** Alternating multilinearity applied to (2.1) gives the identical
recurrence for \(\Delta_j\). Hence \(\Delta_{j+s}\in I_j\), so
\(I_{j+1}\subseteq I_j\). Since \(u_j\) is a unit, (2.1) can be solved for
\(\Delta_j\), giving the reverse inclusion. \(\square\)

After localization at \(\mathbf Z[1/D!]\), the lemma has the desired rescue
consequence: if one length-\(s\) anchor window generates the unit ideal,
then every window does. Modulo every \(p>D\), no isolated resonance can
annihilate all \(s\) neighbouring minors; at least one is a unit.

This is a genuine all-ring theorem. Its application to the Ferrers matrix
is conditional on constructing (2.1).

## 3. Interface with the causal Newton recurrence

Note 1567 gives an exact one-layer Schur-cokernel recurrence for the causal
Newton system. To obtain (2.1), one must strengthen that recurrence from a
dimension formula to a column identity in the terminal quotient. A
sufficient all-parameter statement is:

> After eliminating the stable prefix, consecutive terminal diagonal
> columns obey a reversible recurrence of order \(s\le L_D\) over
> \(\mathbf Z[1/D!]\), and one anchor window has \(D\)-smooth determinantal
> ideal.

The monicity of the Newton relations makes a unit endpoint plausible, while
the one-sided Hessenberg property bounds the number of live states. But
Note 1560 shows that raw horizontal Morse cancellation does not lift
unchanged through the full high-window normal form. Therefore neither the
recurrence nor the anchor unit ideal is proved here.

The recurrence formulation is still sharper than asking separately for a
rescue minor at every exceptional prime: one reversible identity transports
one Bezout certificate through the entire terminal diagonal. It also
matches Note 1558's requirement that the final proof control several minors
and their Bezout height, rather than select one fictitious universal minor.

## 4. Exact status

The unconditional Ferrers result in this note is only the exact
\(D=45,p=59\) adjacent-minor packet and its two-minor identity (1.2).
Lemma 2.1 is an unconditional abstract all-ring theorem. The two hypotheses
needed to apply it uniformly to the Ferrers matrices remain open:

1. a reversible terminal-column recurrence over \(\mathbf Z[1/D!]\);
2. one \(D\)-smooth anchor-window ideal in every degree.

Consequently this note does not prove that every isolated large prime has a
neighbouring unit Ferrers minor in all degrees.

The checker check-D45-p59-sliding-rescue-bezout.py reconstructs the
saturated matrix, computes all six integer determinants, verifies
(1.1)--(1.2), and checks the constant gcd of every sliding three-minor
window. These are finite exact facts; Lemma 2.1 is the all-order theorem;
construction of its Ferrers recurrence and anchor remains open.
