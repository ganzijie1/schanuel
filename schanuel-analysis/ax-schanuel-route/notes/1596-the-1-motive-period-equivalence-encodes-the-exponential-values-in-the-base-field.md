# Note 1596. The 1-motive period equivalence encodes the exponential values in the base field

## Result

The statement that Schanuel's conjecture is equivalent to the generalized
Grothendieck--Andre period conjecture for toric 1-motives is correct, but its
scope is often misstated.  For

\[
 a=(a_1,\ldots,a_n),\qquad b_i=\exp(a_i),
\]

the relevant 1-motive can be written either as

\[
 [u:\mathbf Z^n\longrightarrow\mathbf G_m],\quad u(e_i)=b_i,
\]

or, after repackaging, as a diagonal subquotient of
\([\mathbf Z^n\to\mathbf G_m^n]\).  It is defined over a field \(K\) only if
every coordinate \(b_i\) belongs to \(K^\times\).  Thus an arbitrary anchored
tuple does **not** define this 1-motive over \(\overline{\mathbf Q}\); its
natural field of definition is

\[
 K=\overline{\mathbf Q(b_1,\ldots,b_n)}.
\]

The logarithms \(a_i\) then occur among its periods, while the exponential
values \(b_i\) have already entered through the base field.  The period
conjecture counts both contributions in

\[
 \operatorname {trdeg}_{\mathbf Q}K(2\pi i,a_1,\ldots,a_n).
\]

Consequently, the motivic reformulation does not remove the selected
exponential anchor.  It packages the anchor as the field of definition and
then makes a genuinely stronger conjecture over that field.

## 1. Exact meaning of Bertolin's equivalence

Bertolin's 2002 paper formulates the generalized period conjecture for a
1-motive over an algebraically closed subfield \(K\subset\mathbf C\), not only
over \(\overline{\mathbf Q}\).  The 2022 semi-abelian paper makes the toric
specialization completely explicit: for Schanuel one takes

\[
 K=\mathbf Q(e^{x_1},\ldots,e^{x_n})^{\rm alg},\qquad
 [\mathbf Z^n\to\mathbf G_m].
\]

This gives a real equivalence of two conjectural schemes:

\[
 \text{Schanuel for all }x
 \quad\Longleftrightarrow\quad
 \text{generalized period inequality for these }M_x/K_x.
\]

It is not an equivalence with the ordinary period conjecture restricted to
motives over \(\overline{\mathbf Q}\).  If all \(e^{x_i}\) are algebraic, then
the motive is indeed defined over \(\overline{\mathbf Q}\); this is the
important logarithms-of-algebraic-numbers subcase.  For a hypothetical generic
Schanuel counterexample, however, its exponential coordinates need not be
algebraic, and passing to \(K_x\) merely records their transcendence in the
base term.

There is no circularity in the formal equivalence: the generalized conjecture
was designed to charge transcendence either to \(K\) or to the periods.  But
there is also no unconditional gain until one proves that conjecture for the
specific transcendental field \(K_x\).  The 2025/2026 Bertolin papers compute
the motivic Galois dimension and restate the required inequality; they do not
prove it for arbitrary points.  Their unconditional cases concern special
algebraic/CM/torsion data.

Primary sources:

- [Bertolin, *Periodes de 1-motifs et transcendance* (2002)](https://iris.unito.it/bitstream/2318/103562/1/JournalOfNumberTheory1.pdf).
- [Bertolin--Philippon--Saha--Saha, Section 4.1 (2022)](https://arxiv.org/abs/2010.15170).
- [Bertolin, *A conjecture in Schanuel style for 1-motives*, v3 (2026)](https://arxiv.org/abs/2509.08700).
- [Bertolin, *Dimension of the motivic Galois group of a 1-motive*, v3 (2026)](https://arxiv.org/abs/2604.24128).

## 2. Why the geometric period theorem does not specialize the anchor

Bakker--Tsimerman prove a geometric, function-field Andre--Grothendieck
inequality.  Their Theorem 4.25 concerns finitely generated complex function
fields \(k\subset K\), an analytic arc embedding, and an admissible variation;
their main Ax--Schanuel theorem controls positive-dimensional intersections in
the period torsor.  This is precisely a functional theorem.  It does not assert
the numerical generalized period conjecture for an individual complex point.

For the exponential graph, the family theorem controls a horizontal germ or a
Zariski-dense arc.  Our minimal counterexample has already been reduced to an
isolated transverse point.  Evaluation at that point is not a differential
specialization preserving the equation \(b=e^a\).  Therefore the geometric
period theorem agrees with Note 1579 on positive-dimensional branches but does
not cross the remaining zero-dimensional anchor gap.

Primary source: [Bakker--Tsimerman, Theorems 1.3 and 4.25 (2023)](https://arxiv.org/abs/2208.05182).

## 3. The Hexagon CM result has a disjoint scope

Hexagon 2611.01273v1 treats rational de Rham--Betti classes of abelian
varieties over \(\overline{\mathbf Q}\) with abelian CM.  Its inputs are pure
\(H^1\), a finite packet of CM types, rational Galois-stable character
lattices, and full faithfulness.  A toric Kummer 1-motive with arbitrary
\(b=e^a\) is mixed and is generally defined over
\(\overline{\mathbf Q(b)}\), not over \(\overline{\mathbf Q}\).  The paper
therefore neither proves the generalized period conjecture for this motive nor
changes the anchor ledger.  Its coefficient and Galois-packet obstruction was
audited separately in Note 1584.

Primary source: [Krisman, Hexagon 2611.01273v1 (2026)](https://hexagonmath.org/2611.01273v1).  The host labels the text primarily AI-generated and with no human-understood parts, so it should not be treated as a reviewed theorem without independent verification.

## 4. Consequences for the concrete targets

### \(\pi+e\)

Schanuel applied to \(1,i\pi\) implies that \(e\) and \(\pi\) are
algebraically independent, hence \(\pi+e\) is transcendental.  In motivic
language, however, the corresponding toric 1-motive is defined over a field
containing \(e\): its point is \((e,-1)\).  The generalized period inequality
must still prove the missing independence between that base-field coordinate
and the Tate period \(2\pi i\).  None of the cited results proves this case.

Thus the 1-motive formulation gives no unconditional advance on \(\pi+e\).

### \(\log 2/\log 3\)

If the intended expression is the ratio, it is already known to be
transcendental.  Rationality is excluded by unique factorization, and an
algebraic irrational value would contradict the Gelfond--Schneider theorem
because \(2^{\log 3/\log 2}=3\).  This target is therefore not a useful first
test for Schanuel.

### \((\log 2)(\log 3)\)

If the intended expression is the product, the situation is different.  The
1-motive with points \(2,3\) is genuinely defined over
\(\overline{\mathbf Q}\), so the base-field anchor obstruction disappears.
Schanuel would make \(\log2,\log3\) algebraically independent and hence make
their product transcendental.  Current linear-forms-in-logarithms theorems do
not establish this quadratic assertion, and the period conjecture for this
mixed Tate 1-motive remains conjectural.  This is a cleaner arithmetic target
than \(\pi+e\), but it is not advanced unconditionally by Bertolin,
Bakker--Tsimerman, or the CM paper.

## 5. Boundary for the present route

The period language sharpens, rather than closes, the outstanding step:

\[
 \boxed{\text{prove a numerical period inequality for }M_p/
 \overline{\mathbf Q(b(p))}\text{ that couples base and periods}.}
\]

Equivalently, one needs a theorem preventing transcendence already counted in
the defining point \(b(p)\) from absorbing the whole motivic lower bound while
the chosen logarithm \(a(p)\) remains algebraically dependent with it.  The
known geometric theorem controls variation; the known pure CM theorem controls
rational Galois packets.  Neither supplies this base--period coupling at an
isolated transcendental point.
