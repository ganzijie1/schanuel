# Note 2110. Smooth jet prolongation charges every derived equation

## 1. The selected minimal relation is smooth

Choose a nonzero relation

\[
 F\in\overline{\mathbf Q}[X_1,\ldots,X_n],qquad F(a)=0,
\]

of least total degree, after first choosing least arity.  If a nonzero
partial derivative satisfied

\[
 \partial_iF(a)=0,                                   \tag{1.1}
\]

it would be a relation of smaller degree.  Minimal arity ensures that
\(F\) genuinely depends on every retained coordinate, so at least one
partial derivative is nonzero and none of its vanishing values can occur.
In particular

\[
 \boxed{\nabla F(a)\ne0.}                            \tag{1.2}
\]

The irreducible relation hypersurface is smooth at the selected point.

## 2. First jets do not give an uncharged second equation

In first-jet coordinates \((X,V)\), the jet scheme of \(F=0\) is cut by

\[
 F(X)=0,qquad dF_X(V)=0.                             \tag{2.1}

At a smooth point these two equations have independent differentials in
the jet ambient.  Hence

\[
 \operatorname {codim}J^1(V(F))=2.                  \tag{2.2}

Although the second equation follows by differentiating a parametrized
solution of the first, the first-jet ambient has also gained the free
tangent variable \(V\).  The analytic codimension is two, exactly matching
the algebraic codimension.  Thus the pair has

\[
 a-r=0,                                              \tag{2.3}

before any weak-special charge.

This is the jet analogue of Note 2109's free-parameter conservation law.

## 3. Higher jets have the same expected codimension

For a one-parameter \(m\)-jet

\[
 X(t)=X_0+X_1t+\cdots+X_mt^m,                        \tag{3.1}

the condition

\[
 F(X(t))\equiv0\pmod {t^{m+1}}                       \tag{3.2}

gives the \(m+1\) coefficient equations

\[
 [t^j]F(X(t))=0,qquad0\leq j\leq m.                \tag{3.3}

At a smooth base point, each new equation is triangular in the new jet
variable \(X_j\), with linear coefficient \(dF_{X_0}(X_j)\).  Therefore

\[
 \boxed{\operatorname {codim}J^m(V(F))=m+1.}         \tag{3.4}

Every differentiated equation is charged by one new analytic jet
condition.  Higher osculation, Hermite interpolation, and confluent
determinants do not alter this local dimension ledger at the selected
minimal relation.

## 4. Several vector fields

If prescribed vector fields \(V_1,\ldots,V_s\) are part of a flat
connection rather than free jet variables, the equations

\[
 F=0,qquad V_1F=\cdots=V_sF=0                       \tag{4.1}

could appear to give \(s\) uncharged conormals.  But their vanishing is
exactly horizontality of the relation carrier.  Notes 2069 and 2073 show
that this is the missing normal-residue assertion, not a consequence of
repeated values or flatness of the ambient bundle.

For rational Kummer directions, \(V_i=D_{k_i}\), even one identity
\(D_{k_i}F=0\) gives arity descent.  Thus prescribed-jet AGPR is simply a
restatement of the desired conclusion.

## 5. Consequence

AGPR cannot be manufactured by ordinary jet prolongation of the minimal
relation.  A successful two-equation/one-analytic-condition construction
must use an auxiliary mixed-period equation whose second conormal is not a
formal derivative of \(F=0\), or must prove a genuinely new horizontal
carrier theorem.

## 6. Verification

Run

```text
python tools/check-note2110-smooth-jet-codimension.py
```

