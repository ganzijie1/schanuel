# Note 2111. Period-torsor Ax--Schanuel is an exact closure theorem for AGPR

## 1. The stronger available theorem

Bakker--Tsimerman's 2025 period-torsor formulation works directly with
flat and algebraic coordinates of an admissible graded-polarizable integral
VMHS.  Let

\[
 \Omega_{\mathcal V}\to S
\]

be its algebraic period torsor, \(\Sigma_{\mathcal V}\) a horizontal leaf,
and \(\mathbf G\) the algebraic monodromy group.  Their Theorem 1.3 states:
if \(W\subset\Omega_{\mathcal V}\) is algebraic and a component
\(U\subset W^{\rm an}\cap\Sigma_{\mathcal V}\) satisfies

\[
 \operatorname {codim}_W U<\dim\mathbf G,             \tag{1.1}
\]

then the projection of \(U\) to \(S\) lies in a weak Mumford--Tate
subvariety.

More directly for auxiliary coordinates, their Proposition 5.5 considers
a balanced twisting map and its analytic image \(\Delta\) inside an
algebraic space \(\operatorname {img}\mu\).  If

\[
 U\text{ is a component of }W^{\rm an}\cap\Delta,
\]

and

\[
 \boxed{
 \operatorname {codim}_{\Delta}U
 <\operatorname {codim}_{\operatorname {img}\mu}W,}  \tag{1.2}
\]

then the projection of \(U\) is contained in a weak Mumford--Tate
subvariety.

This is exactly the algebraic-versus-analytic codimension comparison used
in Notes 2098--2110, but it already allows auxiliary algebraic spaces,
relative families, flat trivializations, and jet twisting.

## 2. AGPR closes immediately

Suppose AGPR supplies an algebraic \(W\) cut generically by two independent
auxiliary equations and an analytic component \(U\) on which they impose
only one condition.  Then

\[
 \operatorname {codim}_{\operatorname {img}\mu}W=2,
 \qquad
 \operatorname {codim}_{\Delta}U=1.                  \tag{2.1}
\]

Hence (1.2) is the strict inequality

\[
 1<2.                                                 \tag{2.2}

Proposition 5.5 forces the projection of \(U\) into a proper weak
Mumford--Tate locus unless the supposedly retained monodromy direction is
actually lost.

Therefore the final AGPR condition can be stated without an informal
\(w=0\) ledger:

> the projection of \(U\) is Hodge generic for the quotient VMHS whose
> point-pushing commutator survives modulo the old excess line.

Under this condition, Proposition 5.5 contradicts (2.2).  This supplies a
published closure theorem stronger and more flexible than applying the
bare exponential Ax--Schanuel theorem factor by factor.

## 3. Jets are included but do not supply the strict inequality

The same paper explicitly constructs twisting maps on jet spaces for every
Artinian jet algebra.  Horizontal jets are preserved by the monodromy
group, so derivatives of mixed period maps fall under the theorem.

This does not evade Note 2110.  For an ordinary smooth hypersurface jet,

\[
 \operatorname {codim}_{\Delta}U
 =\operatorname {codim}_{\operatorname {img}\mu}W=m+1, \tag{3.1}

so the strict inequality (1.2) fails.  The torsor theorem detects a jet
defect once it exists; it does not make differentiated equations free.

Likewise, relative Ax--Schanuel is obtained by adding a family parameter to
the twisting construction, but Note 2109's free-parameter dimension
conservation still applies.

## 4. Why geometric André--Grothendieck does not create the entrance

The same work proves a geometric André--Grothendieck period inequality over
complex function fields.  Its setup begins with a positive-dimensional
algebraic model and a local analytic section whose image is Zariski dense.
It then bounds the transcendence degree of the resulting period *functions*
by the relative motivic Galois group.

Our selected Schanuel counterexample is an isolated complex point.  To use
the function-field theorem, one must first spread it into a Zariski-dense
analytic section on which the relation persists.  Notes 2067, 2109, and
2110 show that the obvious suspensions are respectively split, expected,
or fully charged.  Thus the geometric period theorem does not provide the
missing propagation from one numerical zero.

This is the same constants-versus-functions boundary as classical Ax's
theorem, now expressed in the full period torsor.

## 5. Revised exact theorem target

The remaining entrance statement is:

> **Torsor AGPR entrance (TAGPRE).**  From a least Schanuel counterexample,
> construct a geometric admissible VMHS, a balanced algebraic twisting map,
> an algebraic codimension-two subvariety \(W\), and an analytic divisor
> component \(U\subset W^{\rm an}\cap\Delta\), such that the projection of
> \(U\) is Hodge generic for a quotient with nonzero point-pushing
> commutator.

TAGPRE plus Bakker--Tsimerman Proposition 5.5 is a contradiction.  No
additional log-boundary Ax--Schanuel theorem is needed, and no separate
dimension heuristic remains.

The whole proof gap has therefore been reduced to construction of
\((\mathcal V,\mu,W,U)\), not proof of another functional-transcendence
inequality.

## 6. Verification

Run

```text
python tools/check-note2111-period-torsor-agpr-ledger.py
```

## Reference

Benjamin Bakker and Jacob Tsimerman,
*Functional Transcendence of Periods and the Geometric
Andr\'e--Grothendieck Period Conjecture*, Forum of Mathematics, Sigma 13
(2025), e97, Theorem 1.3 and Proposition 5.5,
<https://doi.org/10.1017/fms.2025.10036>.

