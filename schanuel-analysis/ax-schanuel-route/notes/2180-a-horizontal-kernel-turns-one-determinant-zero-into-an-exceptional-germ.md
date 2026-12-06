# Note 2180. A horizontal kernel turns one determinant zero into an exceptional germ

## 1. Determinant zero is not enough

Let (M(s)) be an algebraic (m\times m) matrix family.  The incidence

\[
 \mathcal I=\{(s,[c]):M(s)c=0\}\subset X\times\mathbf P^{m-1} \tag{1.1}
\]

has (m) equations and (m-1) auxiliary projective dimensions.  On the
corank-one locus its projection is exactly the determinant divisor, so its
net algebraic codimension is one.  Adding the kernel vector therefore does
not by itself create the codimension-two-versus-one defect required by
TAGPRE.

For the rank-one pencil of Note 2178,

\[
 M(S)=C+Suv^t,                                        \tag{1.2}
\]

and invertible (C), the root has kernel

\[
 [c]=[C^{-1}u].                                       \tag{1.3}
\]

If (C) varies, this line generally varies.  The exact
(Q^{m-1})-content of Note 2178 controls arithmetic height but supplies no
flatness of (1.3).

## 2. Horizontal-kernel propagation

Let (E,F) be vector bundles with connections over a connected analytic
germ (T), and let (M:E\to F) be a bundle map.  In local frames assume

\[
 \boxed{D M=A M+M B}                                  \tag{2.1}
\]

for matrix-valued one-forms (A,B).  If a section (c) satisfies

\[
 D c=-Bc,                                             \tag{2.2}
\]

then

\[
 D(Mc)=A(Mc).                                         \tag{2.3}
\]

Uniqueness for the linear differential system (2.3) proves:

### Horizontal-kernel lemma

If (M(t_0)c(t_0)=0) at one point, then

\[
 \boxed{M(t)c(t)=0\quad\text{on the whole germ }T.}   \tag{2.4}
\]

Thus a single arithmetic zero becomes a positive-dimensional analytic
incidence once its kernel vector belongs to the horizontal kernel system.
This is precisely the propagation missing from an isolated determinant
zero.

The special case (B=0) says that a fixed flat coefficient vector (c)
is enough whenever (D M=AM).  More invariantly, (2.1) says that the
rank-drop ideal is preserved by the connection and its kernel subbundle is
a local subsystem.

## 3. Finite interpolation version

Let (M(T)\in M_{r,m}(K[T])) have entrywise degree at most (delta), and
let (0\ne c\in K^m) be fixed.  If at distinct points (t_j)

\[
 \partial_T^q(M(T)c)|_{T=t_j}=0
 \quad(0\le q<e_j),                                   \tag{3.1}
\]

with

\[
 \sum_j e_j>\delta,                                   \tag{3.2}
\]

then every coordinate of (M(T)c) has more zeros than its degree, hence

\[
 \boxed{M(T)c\equiv0.}                                \tag{3.3}
\]

This is the fixed-kernel vector form of Note 2047.  It is stronger than
(det M(T)\equiv0): the latter gives only a kernel over (K(T)), which
may move and need not yield a rational deck direction.

For a least algebraic-logarithm counterexample, if (M(T)c) is the packet
of Hasse evaluations of the fixed minimal relation (F(a+T\tau k)), then
(3.3) gives (F(a+T\tau k)\equiv0).  Minimal-prime divisibility and degree
drop force (D_kF=0), contradicting least arity exactly as in Note 2047.

## 4. Exceptional-intersection consequence

In a period-torsor realization, a nonzero horizontal kernel line is a
proper invariant sub-local-system.  Its algebraic stabilizer is a proper
parabolic subgroup of the ambient linear group.  Therefore a
positive-dimensional germ produced by (2.4), if Hodge generic in the
claimed quotient variation, has two incompatible descriptions:

1. its monodromy preserves the kernel line, so it lies in a proper weak
   Mumford--Tate locus;
2. Hodge genericity says that no such proper locus contains it.

Equivalently, after adjoining the kernel flag, the flat-line condition is
the missing additional incidence in TAGPRE.  Bakker--Tsimerman's
period-torsor Ax--Schanuel then supplies the weak-special conclusion; the
ordinary determinant divisor alone does not.

## 5. The exact new construction target

The arithmetic and geometric requirements can now be separated cleanly.

### HKR (horizontal-kernel realization)

Construct the combined relation/Cayley/theta interpolation map (M) so
that:

1. its period coefficient has the rank-one border and primitive content of
   Note 2178;
2. its distinguished kernel vector is the fixed coefficient vector of the
   least relation, not an adjugate vector chosen after specialization;
3. the theta lowering identities give a connection closure (D M=AM+MB),
   with that coefficient vector solving (D c=-Bc);
4. the quotient monodromy acting on the kernel flag is Hodge generic.

Then the Catalan/Cayley small determinant has a geometric exit: forcing
one exact zero invokes (2.4), produces an exceptional germ, and period-
torsor Ax--Schanuel contradicts item 4.  Alternatively, enough labelled
Hasse zeros invoke (3.3) and the finite branch-return descent.

The remaining unproved point is item 3 at the **entry level**.  Scalar
identities for the final determinant are insufficient.  The commutator
([\Theta_j,z]=\Theta_{j-1}) of Note 2173 is the candidate connection
matrix (B); the next calculation must test whether the Cayley border and
Ferrers truncation leave only (AM+MB) terms or create an uncancelled
boundary row.

Run

    python tools/check-note2180-horizontal-kernel.py

