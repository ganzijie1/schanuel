# All residue Dwork channels give a nonzero linear-height numerator

## Status

- **THEOREM:** the (p\) shifted Dwork projectors
  (\psi_j(f)=\psi(z^jf)\), (0\le j<p\), jointly separate every polynomial.
- **THEOREM:** for every (m\), at least one channel of (S^m\) is nonzero,
  and all channel coefficient heights are (O(m)\) at fixed (p\).
- **CONSEQUENCE:** the operator Padé numerator of Note 828 can be made
  algebraically nonzero at linear height by retaining a fixed (p\)-channel
  carrier.
- **OPEN:** prove that relative Airy cohomology/marked reduction does not kill
  all these channels simultaneously.

## 1. Residue-channel decomposition

For (f(z)=\sum_{n\ge0}c_nz^n\), define

\[
 \psi_j(f)(z)=\psi(z^jf)(z)
 =\sum_{n+j\equiv0\ (p)}c_nz^{(n+j)/p},
 \qquad 0\le j<p.                                  \tag{1.1}
\]

Every exponent (n\) occurs in exactly one residue channel, namely
(j\equiv-n\pmod p\). Therefore

\[
 f=0\quad\Longleftrightarrow\quad
 \psi_j(f)=0\text{ for all }j.                    \tag{1.2}
\]

The direct sum (\Psi=(\psi_0,\ldots,\psi_{p-1})\) is injective.

## 2. Application to the Dwork exponent

Let

\[
 S=\pi_p(z^3+az-z^{3p}-a^pz^p).
\]

Since (S\ne0\) in characteristic zero, (S^m\ne0\) for every (m\). By
(1.2), at least one (\psi_j(S^m)\) is nonzero. Retaining all (p\) channels
avoids choosing (j\) noncanonically at each level; (p\) is fixed and hence
adds only a constant carrier rank.

The degree and logarithmic coefficient height of (S^m\) are (O(m)\): the
degree is (3pm\), and the multinomial coefficients are bounded by
(4^m\). Projection merely discards and reindexes coefficients. Thus every
channel has coefficient height (O(m)\).

Combining with Note 828 gives a nonzero vector numerator

\[
 2(-1)^{n+1}\Psi(S^{2n-1})                       \tag{2.1}
\]

of linear height.

## 3. Remaining quotient problem

The actual marked Airy return is obtained after quotienting the Dwork
cochain lattice by the twisted differential and reducing to three relative
cohomology generators. Injectivity of (\Psi\) before quotient does not imply
injectivity after that reduction. The next exact target is therefore

\[
 \text{the images of all }\psi_j(S^{2n-1})
 \text{ cannot vanish in the marked return quotient}.       \tag{3.1}
\]

This is now a finite-rank cohomological nonvanishing problem, not a height or
algebraization problem.

