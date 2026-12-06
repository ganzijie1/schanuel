# Note 2194. The beta block preserves the confluent theta leak only as a direct sum

## 1. An integral logarithmic connection

Let

\[
 L=\log(1+z),\qquad \mathcal D=(1+z)\frac d{dz}.
\]

On the ordinary power basis of the unipotent module
\(\mathcal U_q=\langle1,L,\ldots,L^q\rangle\),

\[
 \boxed{\mathcal D(L^r)=rL^{r-1}.}                    \tag{1.1}
\]

Thus its connection matrix is the integral nilpotent matrix with entries
\(1,2,\ldots,q\) on one subdiagonal.  In particular, horizontal
propagation introduces no new moving lcm and no powers of \(2\) coming
from repeated use of \(L'=1/(1+z)\).  Rational gauges used to express the
specific functions \(I_n(z)^\ell\) have only the already declared beta
denominators; Note 2168 clears those before its strict estimate.

## 2. Direct sum versus tensor product

Write a truncated theta jet as

\[
 \mathcal D J_K=N_KJ_K+(K+1)j_{K+1}e_K,              \tag{2.1}
\]

after the harmless rescaling from \(d/dz\) to \(\mathcal D\).  The last
term is Note 2181's unique boundary leak.

The nested determinant of Note 2186 places the theta and beta--Hankel
rows in separate row layers.  Its connection is therefore the direct sum

\[
 \begin{pmatrix}N_K&0\\0&C_q\end{pmatrix},            \tag{2.2}
\]

where \(C_q\) is the integral matrix from (1.1).  The defect vector is

\[
 \boxed{((K+1)j_{K+1}e_K,0),}                        \tag{2.3}
\]

still of rank one for a scalar jet.  More generally, the actual
degree-\(r\) polynomial--exponential packet of Note 2182 has \(r+1\)
independent confluent column covectors.  Direct sum with the beta layer
preserves this rank exactly at \(r+1\); it does **not** reduce it to one.
The beta layer is horizontal and creates no additional boundary
coordinate.

This direct-sum placement is essential.  If one instead tensorizes every
theta jet coordinate with \(\mathcal U_q\), the omitted theta row becomes

\[
 (K+1)j_{K+1}e_K\otimes\mathcal U_q,                 \tag{2.4}
\]

of rank \(q+1\) in the scalar case, and rank \((r+1)(q+1)\) for the
actual confluent packet.  That would multiply the necessary Cayley-border
family.  Hence the product-Hankel gain must enter
through the block-lower-triangular nested completion of Note 2186, not by
entrywise multiplication with the theta jet.

## 3. Consequence for the common completion

Combining Notes 2186, 2187, 2190, and 2193 now yields the following exact
interface.

* The theta block carries the fixed relation and exactly \(r+1\)
  confluent boundary covectors on a degree-\(r\) labelled slice.
* The confluent Cayley commutators must supply the same \(r+1\) labelled
  derivative rows; only on the scalar slice \(r=0\) is this a single row.
* The beta--Hankel block is a separate horizontal row layer and supplies
  the already-cleared margin
  \(\ell(2\log(1+\sqrt2)-3/2)m^2\).
* The only new finite-place obstruction to placing its columns inside the
  theta kernel is

\[
 J=\frac{\Delta_{k+m}(A_\theta,A_H)}
          {\Delta_k(A_\theta)}.                       \tag{3.1}
\]

No extra connection denominator and no beta-induced multiplication of the
theta leak must be charged.  The existing Cayley cost \(D_N^{r+1}\) from
Note 2182 remains mandatory.  The remaining common-completion theorem is
therefore
precisely the estimate

\[
 \limsup\frac{\log J}{m^2}
 <\ell\bigl(2\log(1+\sqrt2)-3/2\bigr),                \tag{3.2}
\]

together with the labelled equality identifying the unique Cayley border
with (2.3).

## 4. Verification

Run

```text
python tools/check-note2194-direct-sum-connection.py
```

It checks at representative orders that direct sum preserves a confluent
defect of rank \(d=r+1\), whereas tensor product inflates it to
\(d(q+1)\).  This is a linear-algebra interface theorem; it does not prove
(3.2) or CRBC.
