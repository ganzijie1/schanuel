# The terminal global anchor is a pointed Ferrers extension

## 1. Terminal data

For fixed global width \(L\), put

\[
 Q_L=\left\lfloor{8L^2+11L+4\over4}\right\rfloor,\qquad
 C_L=(L+1)^2(2L+1)^2.                            \tag{1.1}
\]

The targeted single-center Hilbert law is

\[
 \operatorname {rank}J_{L,Q_L}
 =\rho_L(Q_L)=C_L-\Delta_L,                      \tag{1.2}
\]

where the period-four formula for \(\Delta_L\) is implemented in
tools/check-explicit-total-degree-central-staircase.py.
Note 1332 supplies the missing clean separated-transition proof.  The
rank equality still requires the all-period coupled gluing from the clean
band to terminal order \(Q_L\).

The first terminal cases are

\[
\begin{array}{c|c|c|c}
L&Q_L&C_L-\rho_L(Q_L)&
\operatorname {rank}(J;A_o)-\operatorname {rank}J\\ \hline
1&5&9&1\\
2&14&17&1\\
3&27&23&1.
\end{array}                                      \tag{1.3}
\]

The rank and pointed laws pass at two unrelated primes.  They also pass
for several nonzero specializations of the log-product parameter
\(\alpha\); see tools/check-global-terminal-anchor-alpha.py.

## 2. The square-root dilation is global

Assume provisionally that
\(\alpha=\log2\log3\ne0\) is algebraic and extend

\[
 \mathbf Q[\alpha,\alpha^{-1}]
 \longrightarrow
 \mathbf Q[\beta,\beta^{-1}],\qquad\alpha=\beta^2. \tag{2.1}
\]

The dilation from Note 1314,

\[
                         s=\beta s',\qquad
                         w=w'/\beta,              \tag{2.2}
\]

is an identity of the complete radial generating functions, not only of
one critical page.  It gives

\[
 sw=s'w',\qquad {\alpha w\over s}={w'\over s'},
\qquad
 X_1=s'(\beta+w'),\quad X_2={\beta+w'\over s'}.   \tag{2.3}
\]

Thus all exponential/Newton factors in every global page are independent
of \(\alpha\), while the amplitude variable is

\[
                         \xi=\beta+w'.            \tag{2.4}
\]

Radial jets are coefficient functionals at \(w'=0\), equivalently at
\(\xi=\beta\).  The rational anchor \(A_o\) is evaluation on the
exceptional amplitude divisor \(\xi=0\).  Hence every possible
\(\alpha\)-dependence of an augmented terminal minor is a power of the
separation \(\beta\), provided the complete global filtration admits a
predecessor-compatible amplitude basis.

## 3. Exact global pointed lemma

Let \(\mathcal F_L\) be the row filtration obtained by adding the central
radial pages through \(Q_L\), after the Newton, reflection, and divided
power gauges used in the rank theorem.  Let \(\mathcal D_L\) be the
corresponding amplitude-depth filtration on the actual total-degree
staircase.

The missing rank statement is:

> **GLOBAL POINTED FERRERS (GPF).**  There is a source basis, triangular
> for \(\mathcal D_L\), in which every successive global page map is
> triangular on a Ferrers lower set and every diagonal block is one of the
> already proved RGL, FACE-1, FACE-2, exceptional-exchange, or terminal
> Toeplitz blocks.  Replacing one final coefficient row by evaluation at
> \(\xi=0\) replaces one missing coefficient functional at \(\xi=\beta\).
> The resulting Schur remainder is
> \[
>                              (-\beta)^{m_L},
> \qquad m_L\ge1.                              \tag{3.1}
> \]

GPF implies

\[
 \operatorname {rank}
 \begin{pmatrix}J_{L,Q_L}\\A_o\end{pmatrix}
 =\rho_L(Q_L)+1                                \tag{3.2}
\]

over \(\mathbf Q[\alpha,\alpha^{-1}]\), by the same faithfully flat
descent as Note 1314.

The point not supplied by the local anchor theorem is compatibility
between different global pages.  Later pages may use earlier free
amplitude cells, so one must prove that the pagewise triangular bases glue
to one predecessor filtration.  This is the \(N=1\) pointed part of the
Ferrers--Krylov sign-coherence target in Note 1320.

## 4. A block formulation suitable for induction

Write the pagewise matrix after old-row quotient as \(B_h\), and let
\(K_h\) be the kernel left after pages \(0,\ldots,h\).  GPF is equivalent
to constructing splittings

\[
 K_{h-1}=P_h\oplus K_h                            \tag{4.1}
\]

such that:

1. \(B_h|_{P_h}\) is one of the proved sign-controlled local blocks;
2. the source change from \(K_{h-1}\) to \(P_h\oplus K_h\) is triangular
   in amplitude depth;
3. the anchor functional on \(K_h\) is evaluation at the same fixed node
   \(\xi=0\); and
4. at the last nonsaturated page, one missing amplitude monomial remains.

Conditions 1--2 are the global gluing version of all-height RGL and the
critical FACE theorems.  Condition 3 is preserved by the common dilation
(2.2).  Condition 4 is the explicit surplus \(\Delta_L>0\).

This formulation avoids claiming total positivity of the whole matrix:
only the admissible Ferrers page splittings must have coherent sign.

## 5. Height after the rank theorem

Even after GPF, Jensen needs a quantitative pointed vector.  A convenient
unsaturated choice is \(T=cL^2\) with fixed \(0<c<2\).  Then

\[
 \rho_L(T)=c^2L^4+O(L^3),\qquad C_L=4L^4+O(L^3), \tag{5.1}
\]

so a constant fraction of the source remains free.  Rowwise denominator
clearing costs at most \(\log(q!)=q\log q+O(q)\) at order \(q\).
For example \(c=1\) gives asymptotic constraint/source ratio \(1/4\),
leaving a plausible strict Siegel exponent.

The pointed version still requires a verified nonconcentration statement;
the ratio alone is insufficient, as Note 1323 explains.  The triangular
GPF splitting is intended to supply exactly that missing control.

## 6. Regression

Run

    python tools/check-logproduct-center-krylov-law.py
    python tools/check-global-terminal-anchor-alpha.py

The first now includes the terminal cases \(L=1,2,3\) at two primes.
The second samples several nonzero \(\alpha\)-values.  These are finite
certificates; GPF remains the all-\(L\) theorem to prove.
