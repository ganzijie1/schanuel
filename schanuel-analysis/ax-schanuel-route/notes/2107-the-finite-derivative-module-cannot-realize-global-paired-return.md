# Note 2107. The finite derivative module cannot realize global paired return

## 1. The exact translation representation

Let

\[
 F\in\overline{\mathbf Q}[X_1,\ldots,X_n]
\]

be an irreducible least-arity relation and put

\[
 V_F=\operatorname {span}_{\overline{\mathbf Q}}
 \{D^\alpha F:\alpha\in\mathbf N^n\}.               \tag{1.1}
\]

For \(k\in\mathbf Q^n\), write \(D_k=\sum k_i\partial_{X_i}\).
The operator is nilpotent on \(V_F\), and translation by \(c k\) is

\[
 T_k(c)=\exp(cD_k)
 =\sum_{j=0}^{\deg F}{c^jD_k^j\over j!}.             \tag{1.2}
\]

All such operators commute:

\[
 [D_k,D_l]=0,qquad[T_k(c),T_l(c)]=0.                 \tag{1.3}
\]

Thus the canonical derivative module of Notes 2072--2073 is an abelian
unipotent representation.  A nonzero Heisenberg commutator in a global
point-pushing local system acts trivially on this module unless an
additional non-split coupling is supplied.

## 2. One same-divisor return already gives arity descent

Suppose a nonzero translation preserves the relation divisor on a dense
open set:

\[
 F(X)=0\quad\Longrightarrow\quad F(X+ck)=0.          \tag{2.1}
\]

Since \(F\) is irreducible, the Nullstellensatz gives

\[
 F(X)\mid F(X+ck).                                   \tag{2.2}
\]

The two polynomials have the same degree and the same highest homogeneous
part, hence

\[
 F(X+ck)=F(X).                                       \tag{2.3}
\]

Now

\[
 T_k(c)-I=cD_k\left(I+{cD_k\over2!}
 +{c^2D_k^2\over3!}+\cdots\right).                  \tag{2.4}
\]

The factor in parentheses is unipotent and invertible on \(V_F\).
Therefore

\[
 \boxed{F(X+ck)=F(X)\Longrightarrow D_kF=0.}         \tag{2.5}
\]

For nonzero rational \(k\), a rational linear change of additive
coordinates makes \(F\) independent of one coordinate.  The corresponding
Kummer change on torus coordinates reduces arity, contradicting the
least-counterexample choice.

Consequently a theorem which propagates even one translated copy of \(F\)
over the whole relation divisor has already proved the desired descent.
It cannot be used as an easier intermediate lemma.

## 3. Formal return rank versus actual vanishing

The orbit differences

\[
 R_k=(T_k(c)-I)F                                    \tag{3.1}
\]

have highest nonzero degree component \(cD_kF\).  If
\(k_1,\ldots,k_r\) are rationally independent and least arity excludes
\(D_kF=0\) for nonzero rational \(k\), then

\[
 \sum_i a_iR_{k_i}=0
 \quad\Longrightarrow\quad
 D_{\sum_i a_i k_i}F=0
 \quad\Longrightarrow\quad a_i=0.                  \tag{3.2}
\]

So the finite derivative module can contain many linearly independent
formal return differences.  This does not produce equations: at the
selected point \(a\),

\[
 R_k(a)=F(a+ck)-F(a)=F(a+ck),                         \tag{3.3}
\]

and there is no reason for it to vanish.  Requiring its vanishing along a
dense open subset of \(F=0\) invokes Section 2 and is already arity
descent.

This separates two notions which GPR must not conflate:

\[
 \text{rank of monodromy orbit in }V_F
 \ne
 \text{rank of algebraic equations containing the analytic branch}. \tag{3.4}
\]

## 4. Any number of returns inside the base ring still has codimension one

Let \(G_1,\ldots,G_s\in\overline{\mathbf Q}[X]\) vanish on a Zariski-dense
open subset of the irreducible divisor \(F=0\).  Then

\[
 G_i\in(F)\qquad(1\leq i\leq s).                    \tag{4.1}
\]

Hence

\[
 \sqrt{(G_1,\ldots,G_s)}\subseteq(F),                \tag{4.2}
\]

and these equations do not cut two independent ambient conormals along the
generic point of the divisor.  In particular, two returned polynomials in
the \(X\)-variables cannot realize Note 2099's formal ledger
\((a,r,w)=(2,1,0)\): their actual algebraic coupling codimension is at most
one.

The same conclusion holds for every finite stack of Kummer translations
and for every element of the finite derivative module.  Increasing the
number of global loops changes the orbit vector space but not the principal
ideal of the base divisor.

## 5. Why an auxiliary direct product does not help

Let \(W\) be a path-torsor or normal-function local system with nonabelian
point-pushing monodromy, and take the direct product representation

\[
 E=V_F\oplus W.                                      \tag{5.1}
\]

The vector \((F,0)\) has monodromy orbit

\[
 (T_kF,0).                                           \tag{5.2}
\]

The commutator of two point-pushing loops lies entirely in the \(W\)-block
and produces no equation in \(V_F\).  Conversely the Kummer block is
abelian by (1.3).  Thus a nonzero quotient central commutator and two
returns of \(F\) coexist in a direct product but do not couple; by Note
2098 their Ax--Schanuel slacks simply add and no contradiction results.

The needed datum is an off-diagonal extension class which transports a
marked algebraic conormal between the two blocks.  Existence of that class
is not implied by nonabelian monodromy of \(W\).

## 6. The corrected global target

GPR must therefore be replaced by an explicitly auxiliary statement.

> **Auxiliary global paired return (AGPR).**  There is an irreducible
> algebraic mixed-period space \(Y\) with auxiliary coordinates \(Z\), an
> open positive-dimensional period-graph branch \(\mathcal A\), and two
> algebraic equations
> \[
> H_1(X,Z)=H_2(X,Z)=0\quad\text{on }\mathcal A,       \tag{6.1}
> \]
> such that:
> 1. their conormals are independent in \(Y\) modulo the old relation
>    conormal;
> 2. imposing both equations costs only one analytic dimension;
> 3. restriction does not remove either relevant weak-special central
>    direction;
> 4. the global point-pushing commutator remains nonzero modulo the old
>    excess line.

The net-coupling ledger is then

\[
 a=2,qquad r=1,qquad w=0,qquad\kappa=a-r-w=1,      \tag{6.2}
\]

which is exactly the one unit needed by Note 2098.  Conditions 1 and 3
exclude respectively the principal-ideal collapse of Section 4 and the
normal-function weak-orbit loss of Note 2100.

AGPR is a genuine additional propagation theorem, not a consequence of
ordinary mixed Ax--Schanuel.  Once AGPR is constructed, Gao--Klingler plus
Note 2085 closes the defect contradiction.  Without the auxiliary
off-diagonal algebraic coupling, global point-pushing supplies topology but
no new equations.

## 7. Reproducibility

Run

```text
python tools/check-note2107-derivative-module-return-rigidity.py
```

