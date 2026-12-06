# Note 1857: zero-resultant invariant curves close the scalar dilation criterion

## 1. Result

Note 1855 proved that two actual standard-exponential zeros at
\(\lambda\) and \(r\lambda\) force ESA whenever a certain elimination
resultant is nonzero.  The zero-resultant branch is not an escape.

Let \(k=\overline{\mathbf Q}\), let \(r\ge2\), and consider
\[
 \Phi_r:\mathbf A^1\times\mathbf G_m\longrightarrow
          \mathbf A^1\times\mathbf G_m,
 \qquad
 \Phi_r(X,Y)=(rX,Y^r).                                 \tag{1.1}
\]
The irreducible curves invariant under \(\Phi_r\) are exactly
\[
 X=0
 \quad\text{and}\quad
 Y=c,\qquad c^{r-1}=1.                                 \tag{1.2}
\]

Consequently, if an irreducible polynomial
\[
 P(X,Y)\in k[X,Y]
\]
and real \(\lambda\ne0\), algebraic \(\alpha\ne0\), satisfy
\[
 P(\lambda,e^{\alpha\lambda})=0,
 \qquad
 P(r\lambda,e^{\alpha r\lambda})=0,                  \tag{1.3}
\]
then
\[
 e^{\alpha\lambda}\in\overline{\mathbf Q}^{\,*}.     \tag{1.4}
\]
Thus the scalar integer-dilation criterion of Note 1855 is unconditional
once the two actual exp zeros lie on the same irreducible algebraic curve.

The proof also identifies the precise possible loopholes: reducible equations
may place the two zeros on different components, and algebraic monodromy still
does not produce the second actual exp zero.

## 2. From zero resultant to an invariant curve

Assume first that \(P\) has positive degree in \(X\), and put
\[
 Q(X,Y)=P(rX,Y^r).                                     \tag{2.1}
\]
If
\[
 \operatorname {Res}_X(P,Q)=0,                        \tag{2.2}
\]
then \(P,Q\) have a common nonconstant factor in \(k(Y)[X]\).  Since
\(P\) is irreducible in \(k[X,Y]\), it is primitive and irreducible in
\(k(Y)[X]\) by Gauss's lemma.  Hence
\[
 P\mid Q\quad\text{in }k(Y)[X].                       \tag{2.3}
\]
Primitivity again removes denominators, so (2.3) holds in \(k[X,Y]\).

Let
\[
 C=V(P)\cap(\mathbf A^1\times\mathbf G_m).
\]
Then (2.3) says
\[
 P(\Phi_r(x,y))=0\quad((x,y)\in C),                  \tag{2.4}
\]
and therefore
\[
 \Phi_r(C)\subseteq C.                                \tag{2.5}
\]

This direction is important.  The common factor is not merely an unrelated
component of a pullback: irreducibility makes it the defining factor of
\(C\), and divisibility by \(P\) makes the restriction of \(\Phi_r\) a
self-map of that same curve.

## 3. Classification of invariant irreducible curves

We now work over any algebraically closed field of characteristic zero.

### Theorem 3.1

Let \(C\subset\mathbf A^1\times\mathbf G_m\) be an irreducible curve with
\[
 \Phi_r(C)\subseteq C.
\]
Then \(C\) is one of the curves in (1.2).

### Proof: constant \(X\)

If \(X|_C=a\) is constant, then \(C\) is the vertical curve \(X=a\).
Invariance gives
\[
 ra=a.
\]
Since \(r\ne1\), one has \(a=0\), so \(C=V(X)\).

### Proof: nonconstant \(X\)

Let \(\widetilde C\) be the smooth projective normalization of \(C\).
The restriction of \(\Phi_r\) is nonconstant because
\[
 X\circ\Phi_r=rX                                      \tag{3.1}
\]
and \(X\) is nonconstant.  It is therefore dominant and lifts to a
nonconstant self-map
\[
 \varphi:\widetilde C\longrightarrow\widetilde C.     \tag{3.2}
\]
Every rational map between smooth projective curves extends to a morphism.

Regard \(X\) as a finite morphism
\[
 X:\widetilde C\longrightarrow\mathbf P^1.
\]
Degrees of nonconstant maps of projective curves multiply, so
\[
 \deg(X\circ\varphi)=\deg(X)\deg(\varphi).             \tag{3.3}
\]
But (3.1) says that \(X\circ\varphi=rX\), and multiplication by the nonzero
scalar \(r\) is an automorphism of \(\mathbf P^1\).  Hence
\[
 \deg(X\circ\varphi)=\deg(X),
\]
and (3.3) gives
\[
 \deg(\varphi)=1.                                     \tag{3.4}
\]
Thus \(\varphi\) is an automorphism.  This is the missing justification for
the informal claim that the curve self-map has degree one.

Now regard \(Y\) as a nonzero rational function on \(\widetilde C\).  The
second coordinate of \(\Phi_r\) gives
\[
 Y\circ\varphi=Y^r,
\]
so
\[
 \varphi^*\operatorname {div}(Y)
 =r\operatorname {div}(Y).                            \tag{3.5}
\]
Because \(\varphi\) is an automorphism, pullback preserves the degree of the
positive part of a divisor.  Taking positive parts and degrees in (3.5)
gives
\[
 \deg\operatorname {div}_0(Y)
 =r\deg\operatorname {div}_0(Y).                      \tag{3.6}
\]
Since \(r\ge2\), the degree is zero.  The pole divisor has the same degree,
so \(Y\) has neither zeros nor poles on the projective curve and is constant:
\[
 Y=c\in k^*.                                           \tag{3.7}
\]
Finally, invariance gives \(c^r=c\), or
\[
 c^{r-1}=1.                                            \tag{3.8}
\]
Thus \(C=V(Y-c)\). \(\square\)

## 4. Polynomial classification

Theorem 3.1 immediately yields the irreducible polynomial statement.

### Corollary 4.1

If a nonconstant irreducible \(P\in k[X,Y]\), whose torus curve is
nonempty, satisfies
\[
 P(X,Y)\mid P(rX,Y^r),                                 \tag{4.1}
\]
then, up to a nonzero scalar,
\[
 P=X
 \quad\text{or}\quad
 P=Y-c,\qquad c^{r-1}=1.                               \tag{4.2}
\]

The polynomial \(Y\) itself defines the empty locus in
\(\mathbf A^1\times\mathbf G_m\) and is excluded by the nonempty-torus
hypothesis.

In particular, if \(P\) genuinely depends on both \(X\) and \(Y\), then
\[
 \operatorname {Res}_X
 \bigl(P(X,Y),P(rX,Y^r)\bigr)\ne0.                    \tag{4.3}
\]

## 5. The completed dilation theorem

### Theorem 5.1

Let \(P\in\overline{\mathbf Q}[X,Y]\) be irreducible, let \(r\ge2\), let
\(\alpha\in\overline{\mathbf Q}\cap\mathbf R\) be nonzero, and let
\(\lambda\in\mathbf R^\times\).  If (1.3) holds, then (1.4) holds.

### Proof

Put
\[
 z=e^{\alpha\lambda}.
\]
There are three cases.

1. If \(P\) is independent of \(X\), irreducibility over the algebraically
   closed field \(\overline{\mathbf Q}\) gives
   \(P\sim Y-c\).  The first equation in (1.3) gives \(z=c\), so \(z\) is
   algebraic.
2. If \(P\) is independent of \(Y\), then \(P\sim X-a\).  The two equations
   in (1.3) give \(\lambda=a=r\lambda\), contradicting
   \(\lambda\ne0\).
3. Suppose \(P\) depends on both variables.  By (4.3), the resultant
   \[
   R(Y)=\operatorname {Res}_X
   \bigl(P(X,Y),P(rX,Y^r)\bigr)                       \tag{5.1}
   \]
   is nonzero.  The two equations in (1.3) give
   \[
   P(\lambda,z)=P(r\lambda,z^r)=0,
   \]
   hence \(R(z)=0\).  Therefore \(z\) is algebraic.

All cases are complete. \(\square\)

The zero-resultant case can alternatively be seen directly: Corollary 4.1
leaves \(P=X\), which is incompatible with \(\lambda\ne0\), or a torsion
horizontal line, which already makes the exponential value algebraic.

## 6. What this does not prove

The theorem needs two actual standard-exp zeros on the **same irreducible
curve**.  Three tempting substitutions are invalid.

### 6.1 Reducible carrier

If an original rational exponential polynomial is reducible, the zero at
\(\lambda\) may lie on one irreducible component and the zero at
\(r\lambda\) on another.  Applying the theorem requires one irreducible
factor vanishing at both points.  A resultant of the full reducible equation
can mix components and conceal this requirement.

### 6.2 Algebraic monodromy

Monodromy produces another algebraic sheet over the same additive base.  By
Note 1855, a simple exponential zero is transverse to that algebraic cover,
so the new sheet is not automatically another standard exponential value.
Theorem 5.1 starts only after both points in (1.3) have been verified on the
standard exp graph.

### 6.3 A common factor not containing the selected point

For an irreducible \(P\), this loophole is absent: zero resultant forces
\(P\) itself to divide its transform.  For a reducible polynomial, a common
factor may belong to a component containing neither selected pairing.  This
is another reason to formulate the theorem componentwise.

## 7. Consequence for the ESA route

The scalar branch of the dependency graph is now
\[
 \begin{array}{c}
 \text{one simple standard-exp zero}\
 \dashrightarrow\quad
 \text{a second zero at }r\lambda
 \text{ on the same irreducible }\overline{\mathbf Q}\text{-curve}\
 \Longrightarrow\quad
 e^{\alpha\lambda}\in\overline{\mathbf Q}^{\,*}\
 \Longrightarrow\quad\mathrm{ESA}.
 \end{array}                                            \tag{7.1}
\]
The final implication no longer has a resultant exception.  The only open
arrow is production of the second actual dilation zero on the same
irreducible component.  Ordinary local covering and monodromy do not supply
it.

## 8. Reproducibility

Run

```text
python tools/check-note1857-zero-resultant-classification.py
cd lean_checks
lake env lean Note1857DegreeLedgerCheck.lean
```

The checker verifies nonzero and zero resultant examples, the map-degree and
divisor-degree ledgers, the torsion horizontal factors, an exhaustive
low-degree invariant-polynomial audit, and the completed implication
dichotomy.  It is a finite symbolic audit, not a formalization of
normalization of projective curves.

The Lean file separately certifies the numerical degree ledger: positive
`deg X` and `deg X * deg phi = deg X` imply `deg phi = 1`, after which
`deg phi * deg div_0(Y) = r * deg div_0(Y)` for `r >= 2` implies
`deg div_0(Y) = 0`.  It deliberately takes the projective-curve degree
identities as hypotheses; it does not formalize normalization, extension of
rational maps, or the classification theorem itself.
