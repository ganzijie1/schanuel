# Note 2241. The adjugate determinant character cancels exactly in the relation ratio

**Status correction.**  The character cancellation is exact for each
declared reservoir.  It does not authorize repeating one global adjugate
on \(M_H\) scalar packets: that would repeat the global character and the
relation gain would still miss a factor \(H\).  Note 2242 replaces scalar
replication by local quadratic Hankel amplification.

## 1. Track the determinant character, not entrywise adjugate height

Put

\[
 \delta_H=\det B_H,qquad S=\sum_{i=1}^nN_i.
\]

Equation (3.1) of Note 2240 gives

\[
 C_{H,i}=\delta_HM_i.                               \tag{1.1}
\]

Hence the two inputs \(D_i,V_i\) of the homogeneous logarithm kernel each
contain one factor \(\delta_H\). By homogeneity,

\[
 \Lambda_{N_i}(D_i,V_i)=\delta_H^{N_i}
 \Lambda_{N_i}(D_i^{0},V_i^{0}),                   \tag{1.2}
\]

where the superscript zero removes the common determinant factor. Thus

\[
 W_i,Z_i\ 	ext{contain }\delta_H^{N_i},qquad
 \Omega,T_i\ 	ext{contain }\delta_H^S.            \tag{1.3}
\]

Since \(P^{\rm h}\) has degree \(d\),

\[
 \boxed{
 \mathcal R_{\mathbf N}(C_H)
 =\delta_H^{Sd}\mathcal R_{\mathbf N}(M).}          \tag{1.4}
\]

The pivot reservoir has the identical character:

\[
 (|A|\Omega)^d
 =\delta_H^{Sd}(|A|\Omega^0)^d.                    \tag{1.5}
\]

Therefore the exact ratio of Note 2238 is independent of \(\delta_H\).
No entrywise bound for \(\operatorname {adj}(B_H)\) belongs in that
normalized relation estimate.

## 2. Finite places

After the declared reference clearing, suppose \(\widetilde B_H\) has
algebraic-integer entries. Then

\[
 \operatorname {adj}(\widetilde B_H)
\]

also has algebraic-integer entries, since its entries are signed minors.
The products
\(\widetilde B_{H,i}\operatorname {adj}(\widetilde B_H)\) therefore
introduce no new denominator. Their common determinant character is
exactly \(\det(\widetilde B_H)\), as in (1.1).

The only additional denominators in the relation circuit are consequently
the pathwise lcms and the fixed coefficient ideal of \(P\), already
recorded in Note 2235. There is no separate, undeclared ``adjugate Smith
cost.''

## 3. Scaling of the reference analytic ledger

If the coupled determinant contains the character
\(\delta_H^{Sd}\), every arithmetic and analytic contribution belonging
to the reference minor is multiplied by the same fixed integer \(Sd\):

\[
 \log|\delta_H^{Sd}|_v=Sd\log|\delta_H|_v.          \tag{3.1}
\]

In particular the labelled-collision gain is multiplied by \(Sd\) along
with the center-height and finite-place costs. Its normalized margin is
unchanged. The relation factor (1.2) then adds its own strict term after
the common character has been cancelled.

This is the correct ledger. Bounding every cofactor separately would add
an artificial factor comparable to the matrix dimension and destroy the
critical scale proved in Note 2228.

## 4. Remaining gate

The algebraic character and Smith content of the adjugate exposure are
now closed. The remaining ERG/PVOC statement is analytic-combinatorial:
assemble the edge-union reservoirs into one selected top coordinate so
that, after every embedding's unit permutation, the sum of

1. the \(Sd\)-fold reference labelled-collision margin, and
2. the normalized good-edge relation factors

dominates the ordinary row norms of the non-adapted edge coordinates.
No further adjugate denominator may be charged in that comparison.

## 5. Verification

Run `python tools/check-note2241-adjugate-character.py`.
