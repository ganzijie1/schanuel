# Note 1603. The isolated-point gap is now an arithmetic codimension-one compression problem

## 1. Setup

Assume Schanuel's conjecture in arities below $n$, and suppose that

\[
P=(a,e^a),\qquad
V=\operatorname{Zcl}_{\overline{\mathbf Q}}(P),\qquad
\dim V\le n-1
\]

is a minimal-arity counterexample.  By Note 1579, the germ of
$V\cap\Gamma_n$ at $P$ is zero-dimensional.  Notes 1599--1602 now give a
complete ledger for the three most natural ways of trying to promote this
isolated point to a functional intersection.

## 2. The geometric trichotomy

### 2.1. Infinitesimal promotion

Classical jets and arcs of the local intersection remain a point.  The
derived intersection has one excess conormal class, but it lies in degree
$-1$ and has no classical one-parameter truncation.  Even the compatible
formal arc

\[
t\longmapsto(t,e^t)
\]

over $\mathbf Q$ does not algebraize to an algebraic curve in the
exponential graph.  Thus jets record the defect but do not create a branch.

### 2.2. Finite-type algebraic promotion

Suppose an $r$-dimensional algebraic family of varieties of fibre dimension
at most $n-1$ contains a $d$-dimensional moving graph germ through $P$.
The one-extra-parameter theorem of Note 1602 gives

\[
r\ge d+1.                                                \tag{2.1}
\]

Hence every finite-type lift that genuinely creates a graph branch pays at
least one more algebraic parameter than the dimension of that branch.  The
first possible case, $(r,d)=(2,1)$, saturates differential Ax--Schanuel and
produces no contradiction.

### 2.3. Infinite scalar promotion

Let $S\subset\mathbf Q^\times$ have a nonzero complex accumulation point.
The fixed Zariski closure

\[
Z_S=\operatorname{Zcl}_{\overline{\mathbf Q}}
       \{[q]P:q\in S\}
\]

contains the analytic radial curve $t\mapsto(ta,e^{ta})$.  Since the
coordinates of $a$ are rationally independent, differential
Ax--Schanuel gives

\[
\dim Z_S\ge n+1.                                        \tag{2.2}
\]

Finite rational configurations retain the original defect $-1$; passing to
an accumulating infinite configuration creates the desired branch, but its
natural algebraic envelope has already paid exactly the missing dimensions.

## 3. Codimension-one compression theorem

The preceding ledger isolates a sufficient theorem with no hidden analytic
step.

### Theorem 3.1 (arithmetic compression bridge)

If there exist a set $S\subset\mathbf Q^\times$ with a nonzero complex
accumulation point and a fixed $\overline{\mathbf Q}$-subvariety
$W\subset G_n$ such that

\[
[q]P\in W\quad(q\in S),\qquad \dim W\le n,              \tag{3.1}
\]

then the assumed minimal counterexample cannot exist.

### Proof

Every equation of $W$ restricts along $t\mapsto(ta,e^{ta})$ to an entire
function.  Its zeros at the accumulating set $S$ force it to vanish
identically.  Thus the radial curve is contained in $W$.  Differential
Ax--Schanuel then gives $\dim W\ge n+1$, contradicting (3.1).  \(\square\)

The same conclusion follows from a sequence of projective envelopes
$W_M$ if all of the following hold:

1. $W_M$ contains the first $M$ points of one fixed accumulating scalar
   sequence;
2. the ambient projective space, dimension bound $\dim W_M\le n$, and
   geometric degree are uniform;
3. the normalized Chow points have uniformly bounded field degree and Weil
   height.

Indeed Northcott finiteness leaves only finitely many possible Chow points.
One envelope occurs for unbounded $M$, hence contains every point of an
infinite subsequence and Theorem 3.1 applies.

## 4. Why the missing cut must be arithmetic

The standard anchor is the condition

\[
c=b e^{-a}=1.
\]

It is an analytic first integral, not an algebraic regular function on
$G_n$.  Translation, normalized jets, local differential equations, and
$p$-curvature all see the leaves $b=ce^a$ uniformly and therefore cannot
single out $c=1$.  Conversely, specializing the jet coefficients to an
algebraic point restores number-field height but loses the equality
$c=1$.

Consequently the missing codimension-one cut cannot come merely from a
Hilbert scheme, a jet scheme, a deformation to the normal cone, or a finite
isogeny packet.  It must use an input that distinguishes the selected
transcendental value arithmetically.  There are now two exact positive
targets:

1. **height compression:** construct the $W_M$ above with uniform Chow
   height and field degree;
2. **equality-case rigidity:** prove that equality
   $\dim\operatorname{Zcl}(t a,e^{t a})=n+1$ forces an algebraic subgroup
   relation incompatible with the rational independence of $a$ or with
   $\dim V=n-1$.

Either target supplies precisely one additional algebraic relation.  No
larger geometric promotion theorem is required.

## 5. Status

This note is a reduction, not a proof of Schanuel's conjecture.  It shows
that the remaining isolated-point problem has been narrowed to an
arithmetic codimension-one compression statement.  Ordinary functional
Ax--Schanuel is already sharp on every currently constructed lift, so any
successful continuation must establish height/Galois control or a strict
equality classification rather than add more formal parameters.

The checker `tools/check-arithmetic-codimension-one-compression.py` verifies
the parameter-tax threshold, the fixed-envelope dimension contradiction,
and the nested finite-recurrence ledger.
