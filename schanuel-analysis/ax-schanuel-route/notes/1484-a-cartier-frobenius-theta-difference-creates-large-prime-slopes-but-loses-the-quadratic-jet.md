# A Cartier--Frobenius theta difference creates large-prime slopes but loses the quadratic jet

## 1. Outcome

Notes 1475 and 1481 leave a sharp design constraint.  A useful lift must
change the localized Ferrers module at primes `p>D`; choosing another layer
of the same restricted-jet matrix cannot work.  The smallest genuine
Cartier--Frobenius coupling does produce the missing phenomenon:

\[
             \text{nonzero Smith slopes }\geq 3
             \quad\text{at every tested }p>D.                 \tag{1.1}
\]

This is real large-prime content, not a row rescaling.  It nevertheless does
not yet help the Ax--Schanuel packet.  The zero-residue Cartier projection
divides contact order by `p`, while adjoining the identity channel makes the
complete coupling unimodular.  Thus one may have the positive slope or keep
the original quadratic jet, but this first operator does not do both.

The calculation gives a useful next target: a **balanced multi-residue
Cartier packet** whose exterior determinant retains the large-prime
congruence without throwing away the nonzero residue channels.

## 2. The minimal operator

Put

\[
 a=\log(1+c)-\log(1+b)
\]

and let `C_(p,p)` retain the coefficients whose two exponents are divisible
by `p`, then divide both exponents by `p`.  The multiplication-by-`p` map on
the exponential formal group is

\[
 \Phi_p(a,b,c)=\bigl(pa,(1+b)^p-1,(1+c)^p-1\bigr).       \tag{2.1}
\]

Define

\[
 U_p=C_{p,p}\Phi_p^*,\qquad \Theta_p=U_p-I.              \tag{2.2}
\]

Unlike an alternative Smith layer, (2.2) samples coefficients at indices
`(pr,ps)` and brings them back to `(r,s)`.  It is therefore a new localized
filtered operator.  It also respects the three degree-one generators:

\[
 U_p(1)=1,\qquad U_p(a)=a,\qquad U_p(b)=b,\qquad U_p(c)=c.\tag{2.3}
\]

For example, in one variable,

\[
 \Theta_p(b^2)=q_p b,
 \qquad q_p={2p\choose p}-2.                             \tag{2.4}
\]

Ljunggren's binomial congruence gives

\[
 q_p\equiv0\pmod {p^3}\qquad(p\ge5).                   \tag{2.5}
\]

Thus the smallest matrix, on the ordered polynomial bases
`(1,b,b^2)` and `(1,b,b^2)`, has only the entry `q_p` from the last column
to the middle row.  Its only nonzero local Smith exponent is at least three.
For `p=5,7,11`, the entries are respectively

\[
 250=2p^3,\qquad3430=10p^3,\qquad705430=530p^3.          \tag{2.6}
\]

This is the first explicit operator in the restricted model that has a
positive Smith slope at primes larger than the source degree.

## 3. Why the polynomial block has a uniform `p^3`

For one variable set `B_p(x)=(1+x)^p-1`.  The coefficient matrix of
`C_p B_p(x)^j` is

\[
 A_{rj}=\sum_{\ell=0}^j(-1)^{j-\ell}{j\choose\ell}
                    {p\ell\choose pr}.                  \tag{3.1}
\]

When `0<=r,j<p`, Ljunggren's congruence

\[
 {p\ell\choose pr}\equiv{\ell\choose r}\pmod {p^3}
                                                                    \tag{3.2}
\]

and binomial inversion imply

\[
 A_{rj}\equiv\delta_{rj}\pmod {p^3}.                   \tag{3.3}
\]

The two-variable polynomial matrix is the tensor product of these matrices,
so

\[
 (U_p-I)\mathbf Z_p[b,c]_{\le D}
       \subset p^3\mathbf Z_p[b,c]_{\le D},\qquad p>D,\ p\ge5.     \tag{3.4}
\]

Moreover its degree-`j` diagonal cancels exactly.  Hence `Theta_p` strictly
lowers polynomial degree and

\[
 \Theta_p^{D+1}=0\quad\text{on }\mathbf Q[b,c]_{\le D}. \tag{3.5}
\]

The logarithmic generator is subtler: (2.3) is exact, but `C_(p,p)` is not
multiplicative, so (3.4) does not by itself prove the same statement for all
`a^i b^j c^k`.  The exact experiment below verifies it for `D<=4` and
`p=5,7,11`.  An all-degree logarithmic Gauss-congruence theorem remains open.

## 4. Exact restricted-Ferrers experiment

For every source monomial `a^i b^j c^k`, `i+j+k<=D`, the checker computes

\[
 C_{p,p}\left(p^i a^i B_p(b)^jB_p(c)^k\right)
       -a^ib^jc^k                                      \tag{4.1}
\]

through output degree `D`, using exact rational coefficients.  Because
`p>D`, all denominators in this window are `p`-units.  Clearing them
columnwise therefore preserves the local Smith exponents.

The complete output is:

| `D` | `p` | rank | minimum entry valuation | nonzero Smith valuations |
|---:|---:|---:|---:|:---|
|2|5,7,11|4|3|`3,3,3,3`|
|3|5,7,11|9|3|nine copies of `3`|
|4|5,7,11|14|3|fourteen copies of `3`|

Thus every nonzero invariant is exactly `p^3` times a local unit in all nine
matrices.  This is evidence for a logarithmic extension of (3.4), but the
note uses it only as a finite theorem.

## 5. The two exact obstructions

### 5.1 The full graph coupling is unimodular

Let `M_p` be any integral matrix for `Theta_p` after clearing only `p`-unit
denominators.  Keeping both the original and theta channels gives the graph
matrix

\[
 G_p=\begin{pmatrix}I&0\\M_p&I\end{pmatrix}.             \tag{5.1}
\]

It has determinant one over `Z_p`.  Consequently the complete coupled
module has exactly the same Fitting ideals as the uncoupled module.  The
positive slopes in `M_p` become useful only after the identity channel is
discarded or independently made small.  Merely adjoining the theta equation
creates no adelic degree.

This is a general no-go, not finite evidence: a graph of an integral
operator is an integral change of basis.

### 5.2 Discarding the identity channel divides contact by `p`

If a series `h` has order `T`, then `Phi_p^*h` still has order `T`, but
Cartier can send its first surviving coefficient to order

\[
                 \left\lceil{T\over p}\right\rceil.     \tag{5.2}
\]

The subtraction of `h`, whose order is `T`, does not restore the missing
orders.  Hence generically

\[
 \operatorname {ord}(\Theta_ph)=\left\lceil{T\over p}\right\rceil.\tag{5.3}
\]

At the restricted terminal scale `T~D^2` and at a new prime `p>D`, this is
only `O(D)`.  Iterating the multilevel difference gives at best a factor
`p^(3r)` but lowers the order to `ceil(T/p^r)`.  No `r>=1` preserves a
quadratic contact window.

This is the decisive height ledger.  In a degree window below `p`, one theta
level contributes `3 log p` of finite-place content and no Hasse `p`-cost;
but it has spent a factor `p` of jet length.  To keep an output window of
length `~D^2`, the input would need length `~pD^2`, beyond the proven
terminal order.  If instead (4.1) is globalized before Cartier extraction,
the binomial substitution has archimedean logarithmic norm `O(pD)`, much
larger than the gain `3 log p`.  The local and global ledgers therefore agree
that the one-channel construction has no Massold surplus.

## 6. The next candidate: all Cartier residues, then an exterior theta wedge

For `0<=rho,sigma<p`, define

\[
 C_{\rho,\sigma}\left(\sum h_{mn}b^mc^n\right)
   =\sum h_{pr+\rho,ps+\sigma}b^rc^s,\qquad
 U_{p,\rho,\sigma}=C_{\rho,\sigma}\Phi_p^*.             \tag{6.1}
\]

The direct sum of all `p^2` residue channels does not lose jet order: it is
the full coefficient decomposition.  It is also too large to help by
itself, because the unsummed residue decomposition is a permutation of the
coefficient lattice.  The next nontrivial test is therefore precise:

1. choose a small character/Pascal combination of the residue channels;
2. take an exterior determinant rather than one zero-residue projection;
3. prove that the `p^3` congruence survives in that wedge;
4. retain enough complementary residue channels that total contact remains
   quadratic; and
5. include the Fourier/ramification determinant in the local height ledger.

Failure of the exterior wedge would extend (5.1) to a full multi-residue
no-go.  Success would be the first lift that simultaneously changes the
localized Ferrers module, has `p>D` positive slopes, and keeps the required
quadratic jet scale.

## 7. Reproducibility

Run

```text
python tools/check-cartier-frobenius-theta-lift.py
```

The checker constructs (4.1), verifies all nonzero entries have valuation
at least three, computes the complete local Smith list after `p^3`, checks
nilpotence of the polynomial block, and verifies the determinant-one graph
identity (5.1).  All arithmetic is exact.

