# Note 1518. Reflection gives complementary unshifted endpoints, but not a one-step parity rescue

## 1. The reflected local Bockstein pair

Fix an odd prime \(p>D\), a Hermite fibre \(s\), a node \(0\leq k\leq s\),
and a local length

\[
                       m=D-s+1\leq p.
\]

Write \(A_m=\mathbf F_p[N]/(N^m)\).  Note 1517 gives the positive-degree
part of the first divided Bockstein operator at the node \(k\):

\[
 L_k(N)=\sum_{1\leq j<m}{(-1)^{j-1}\over j}k^{1-j}N^j,
                                                               \tag{1.1}
\]

with the convention \(L_0=0\).  Reflection sends

\[
             (s,k,N)\longmapsto(s,s-k,-N).                   \tag{1.2}
\]

On the orbit containing \(k\), put

\[
 L^{\rm dir}=L_k(N),\qquad
 L^{\rm ref}=L_{s-k}(-N),qquad
 L^- =L^{\rm dir}-L^{\rm ref},\quad
 L^+=L^{\rm dir}+L^{\rm ref}.                               \tag{1.3}
\]

Conjugation by reflection acts by \(-1\) on \(L^-\), by \(+1\) on
\(L^+\), and by \(-1\) on the nilpotent restricted-curvature symbol
\(Q=-N\).  Consequently both

\[
                    L^-Q^{r-1},\qquad L^+Q^r                 \tag{1.4}
\]

have reflection character \((-1)^r\), the character of the pure
order-\(r\) normal row.  The second expression uses one additional
nilpotent step.

## 2. Endpoint complementarity

For \(m>1\), the endpoint coefficient of (1.1) is

\[
 e_k=[N^{m-1}]L_k={(-1)^{m-2}\over m-1}k^{2-m},              \tag{2.1}
\]

again interpreted as zero at \(k=0\).  Since

\[
 [N^{m-1}]L_{s-k}(-N)=-{1\over m-1}(s-k)^{2-m},              \tag{2.2}
\]

the two parity endpoints are

\[
 \begin{aligned}
 E^-_{s,k,m}&={(-1)^{m-2}k^{2-m}+(s-k)^{2-m}\over m-1},\\
 E^+_{s,k,m}&={(-1)^{m-2}k^{2-m}-(s-k)^{2-m}\over m-1}.
 \end{aligned}                                               \tag{2.3}
\]

Here a term with zero base is zero, consistently with the actual truncated
operator rather than with a negative exponent.

### Proposition 2.1 (unshifted endpoint complementarity)

If \(s\not\equiv0\pmod p\), then \(E^-_{s,k,m}\) and
\(E^+_{s,k,m}\) cannot both vanish.  Thus every reflection orbit in a
nonzero fibre has a unit endpoint in one of the two **unshifted** parity
projections \(L^-\) and \(L^+\).

### Proof

Let \(a=e_k\) and \(b=[N^{m-1}]L_{s-k}(-N)\).  The two endpoints are
\(a-b\) and \(a+b\).  Since \(p\) is odd, their simultaneous vanishing
would give \(a=b=0\).  Formulae (2.1)--(2.2) then imply
\(k=0=s-k\) in \(\mathbf F_p\), hence \(s=0\), a contradiction. \(\square\)

At a reflection-fixed node \(2k=s>0\), the same statement says more
concretely that the endpoint lies in exactly the parity dictated by
\(m-1\): the odd part is nonzero for odd \(m-1\), and the even part is
nonzero for even \(m-1\).  At the boundary nodes \(k=0,s\), reflection
replaces the zero endpoint of one direction by the unit endpoint of the
other direction.

## 3. Correction: the extra Q-step shifts the relevant coefficient

Although the two expressions in (1.4) have the same reflection character,
Proposition 2.1 does **not** make them endpoint alternatives.  The actual
coefficient of the shifted expression is

\[
 [N^{m-1}](L^+Q^r)=(-1)^r[N^{m-1-r}]L^+,                    \tag{3.1}
\]

not \([N^{m-1}]L^+\).  Multiplication by \(Q^r=(-N)^r\)
moves the complementary top coefficient beyond the truncation \(N^m=0\).
It may therefore annihilate precisely the endpoint which Proposition 2.1
detects.

For example,

\[
 D=8,\quad p=11,\quad s=6,\quad k=3,\quad m=3,
\]

gives

\[
 L^-=2N,\qquad L^+=-{N^2\over3},\qquad L^+Q=0\quad\text{in }A_3. \tag{3.2}
\]

Thus the former claim that one extra nilpotent step rescues every parity
endpoint is withdrawn.  Note 1521 proves more strongly that the explicit
Spencer homotopy between \(L^-Q^{r-1}\) and \(L^+Q^r\) is a same-page
contraction, not an adjacent Rees extension.

What remains valid is exactly:

1. \(L^-Q^{r-1}\) and \(L^+Q^r\) have the same row character;
2. the unshifted endpoints of \(L^-\) and \(L^+\) are complementary off
   \(s=0\); and
3. this complementarity alone supplies neither the all-degree rank theorem
   nor the filtered transfer.

`tools/check-reflected-bockstein-parity-rescue.py` verifies only these
unshifted reflection characters and endpoint formulae.  The shifted
counterexample and chain-level no-go are independently checked by
`tools/check-reflected-rescue-spencer-no-go.py`.
