# The two-slope pushout gives the universal adelic receiver

## Status

- **THEOREM:** the canonical theta extension of (A/(p^a)\), pushed out along
  (A\to A/(p^b\mu)\), is the primitive cyclic extension with middle module
  (A/(p^{a+b}\mu)\).
- **THEOREM:** after inverting (p\), the vertical theta quotient vanishes and
  the middle module becomes (A[1/p]/(\mu)\); at the (p\)-adic place it
  retains both slopes (a,b\).
- **CONSEQUENCE:** the abstract pullback--pushout part of the theta/Airy bridge
  is closed. The sole realization problem is to construct one coefficient
  \(\mu\) whose complex value is (y\exp(-x)-1\) and whose finite realization
  contains the normalized Airy second divisor (p^b\).

## 1. Canonical pushout

Let (A\) be a domain in which (p\) is a nonzerodivisor, and let
(\mu\in A\) be nonzero. Start with

\[
0\to A\xrightarrow{p^a}A\to A/(p^a)\to0.          \tag{1.1}
\]

Push out its kernel along (A\to A/(p^b\mu)\). The resulting exact sequence
is

\[
0\longrightarrow A/(p^b\mu)
\xrightarrow{\;p^a\;} A/(p^{a+b}\mu)
\longrightarrow A/(p^a)\longrightarrow0.          \tag{1.2}
\]

Injectivity of the first map follows by cancelling (p^a\) in the domain.
Its image is exactly the kernel of reduction modulo (p^a\).

The extension has presentation

\[
 Q_{a,b,\mu}=
 \begin{pmatrix}p^a&1\\0&p^b\mu\end{pmatrix}.      \tag{1.3}
\]

The upper-right unit is the primitive Yoneda class, and elementary operations
give

\[
 Q_{a,b,\mu}\sim\operatorname{diag}(1,p^{a+b}\mu).
\]

## 2. The two realizations

At a complex realization, (p\) is invertible. Therefore

\[
 (A/(p^a))\otimes A[1/p]=0,
 \qquad
 (A/(p^{a+b}\mu))\otimes A[1/p]
 \simeq A[1/p]/(\mu).                              \tag{2.1}
\]

Thus the complex support is exactly the exponential residual divisor.

At the selected (p\)-adic realization, evaluation at a nonzero residual
(\mu_0\) gives total valuation

\[
 a+b+v_p(\mu_0).                                  \tag{2.2}
\]

The first (a\) units come from the coherent Katz Bockstein tower of Notes
824--825, while (b\) is the period-normalized second Airy Smith layer. Their
coupling is nonsplit because the Yoneda entry in (1.3) is a unit.

## 3. Exact remaining theorem

The algebraic receiver and its filtration are no longer missing. What remains
is a realization theorem for one adelic coefficient \(\mu\):

1. its complex realization is a controlled unit times
   (y\exp(-x)-1\);
2. its selected finite realization is the normalized marked-Airy return
   coefficient after removing the first slope, hence has divisor (p^b\);
3. its Hermite/Padé transitions preserve the same section and have linear
   archimedean height.

If these hold with the strict inequality of Note 815, (1.2) is the required
adelic bordered complex and the minimal-circuit product-formula contradiction
follows.

