# The formal-arc exit needs one horizontal adic Fitting transfer

## Status

`EXACT CRITERION / LOGICAL AUDIT / OPEN TRANSFER`.  Notes 503 and 506 give
correct sufficient conditions for passing from one fixed coherent ideal to
a nonconstant residual arc.  The exact necessary-and-sufficient condition is
slightly sharper: it is the unbounded Hilbert--Samuel truncation length of
the **fixed intersection ideal** `J+I_exp`.  Unbounded length for `J` alone
does not put the arc on the exponential leaf, while containment
`I_exp subset sqrt(J)` is a convenient stronger hypothesis rather than a
necessary one.

A nonconstant exponential arc is not by itself an Ax--Schanuel
contradiction.  One must also prove a rational-rank and algebraic-dimension
inequality.  For the selected minimal circuit this extra step is unnecessary:
Note 430 proves `I_exp=m`, so a nonconstant arc annihilating `I_exp` is
already impossible.

The present theta/Katz system supplies neither such an arc nor the fixed
complex coherent ideal.  Its missing verifiable statement is one horizontal
adic Fitting-transfer proposition from the filtered arithmetic object to the
truncations of the complex circuit ring.

## 1. Exact fixed-ideal criterion

Let

\[
 (R,\mathfrak m)=
 \mathbf C[[t_1-t_{b,1},\ldots,t_d-t_{b,d}]]                \tag{1.1}
\]

or, more generally, a complete equicharacteristic excellent local
`C`-algebra.  Let `I=I_exp` be the completed exponential residual ideal and
let `J` be one fixed closed coherent ideal.  Put

\[
 h_{J,I}(N)=\operatorname {length}
 R/(J+I+\mathfrak m^{N+1}).                                  \tag{1.2}
\]

### Theorem 1.1 (intersection length--arc equivalence)

The following are equivalent:

1. `h_(J,I)(N)` is unbounded;
2. `dim R/(J+I)>=1`;
3. there is a nonconstant local homomorphism

\[
 \sigma:R\longrightarrow\mathbf C[[u]],qquad
 \sigma(J)=\sigma(I)=0.                                     \tag{1.3}
\]

### Proof

The function (1.2) is the Hilbert--Samuel function of `R/(J+I)`.  It is
bounded exactly when this quotient is zero-dimensional.  If its dimension
is positive, choose a one-dimensional complete local domain quotient,
normalize it, and choose one branch.  Excellence makes the normalization
finite, and the branch is `C[[u]]`; the resulting map is nonconstant and
annihilates `J+I`.  Conversely, the kernel of a nonconstant map to the domain
`C[[u]]` is a nonmaximal prime containing `J+I`, so the quotient has positive
dimension.  This proves all equivalences.

This is the exact criterion.  The conditions used in Note 503,

\[
 \operatorname {length}R/(J+\mathfrak m^{N+1})\to\infty,
 \qquad I\subset\sqrt J,                                    \tag{1.4}
\]

imply Theorem 1.1: every positive-dimensional component of `V(J)` then lies
in `V(I)`.  They are stronger than necessary because `V(J)` may have other
components; it is enough that `V(J) cap V(I)` have one positive-dimensional
branch.

## 2. Exact adic effectivity

Write `R_N=R/m^(N+1)` and `I_N=IR_N`.  Suppose ideals `J_N subset R_N`
satisfy

\[
 J_{N+1}R_N=J_N.                                             \tag{2.1}
\]

Then `J=lim J_N` is one closed coherent ideal and

\[
 J_N=(J+\mathfrak m^{N+1})/\mathfrak m^{N+1}.                \tag{2.2}
\]

Consequently the following finite-level condition is necessary and
sufficient for a residual formal arc:

\[
 \boxed{\operatorname {length}
 R_N/(J_N+I_N)\longrightarrow\infty.}                        \tag{2.3}
\]

Condition (2.1) cannot be replaced by nested ideals attached to changing
`Q`, by separate jets, or by Rees powers.  Those data need not be
truncations of a fixed `J`.  Condition (2.3) also cannot be replaced by
unbounded `length(R_N/J_N)`: the missing directions may all be transverse
to the exponential leaf.

There is a module form suited to a comparison complex.  If finite modules
`H_N` satisfy

\[
 H_{N+1}\otimes_{R_{N+1}}R_N\simeq H_N,                     \tag{2.4}
\]

then they effectivize to a finite `R`-module `H`, and Fitting base change
gives

\[
 J_N=\operatorname {Fitt}_{0,R_N}(H_N)
 =\operatorname {Fitt}_{0,R}(H)R_N.                          \tag{2.5}
\]

Thus (2.3) for the ideals (2.5) is an exact coherent-module certificate.
A useful stronger package is

\[
 I^aH_N=0\quad\text{for one fixed }a,qquad
 \operatorname {length}(R_N/J_N)\to\infty.                  \tag{2.6}
\]

It implies `I subset sqrt(J)` and hence (2.3), but uniform annihilation is
not logically necessary if (2.3) can be checked directly.

## 3. What is required for an Ax--Schanuel contradiction

Suppose the formal arc (1.3) is expressed in exponential coordinates

\[
 x_i=x_i(u),\qquad y_i=\exp(x_i(u)).                          \tag{3.1}
\]

Let

\[
 r=\dim_{\mathbf Q}\langle x_1(u),\ldots,x_n(u)\rangle
       \pmod {\mathbf C}.                                    \tag{3.2}
\]

In the differential field `C((u))`, Ax's differential exponential theorem
gives

\[
 \operatorname {trdeg}_{\mathbf C}
 \mathbf C(x_1,\ldots,x_n,y_1,\ldots,y_n)\ge r+1.            \tag{3.3}
\]

Equivalently, the algebraic Zariski closure of the formal arc has dimension
at least `r+1`.  Therefore an Ax--Schanuel contradiction requires two
additional verified facts:

1. the arc is contained in a fixed algebraic variety `W`; and
2. `dim W<r+1` (or the corresponding weakly-special corrected inequality).

Nonconstancy gives only `r>=1` after at least one additive coordinate varies.
It does not by itself imply that `W` violates (3.3).  An arc in the full
exponential graph is expected and causes no contradiction.

No convergence theorem is required for the formal differential statement.
If one instead uses analytic Ax--Schanuel, Artin approximation applies when
the ideals are generated by convergent germs.  The rational-relation space
of finitely many formal series is detected by a sufficiently long finite
jet, so the approximation can preserve the required lower bound on `r`.
Artin still does not algebraize the exponential graph.

## 4. In the selected circuit the Ax step is redundant

For the minimal circuit, Note 430 proves

\[
 I=\mathfrak m.                                               \tag{4.1}
\]

Hence, for every proper `J` and every `N`,

\[
 J+I+\mathfrak m^{N+1}=\mathfrak m,qquad
 h_{J,I}(N)=\operatorname {length}R/\mathfrak m=1.           \tag{4.2}
\]

The exact arc criterion is therefore visibly false.  Any hypothetical
arithmetic transfer proving (2.1) and unbounded (2.3) contradicts (4.2)
immediately.  Equivalently, a map annihilating `I=m` kills every local
parameter and is constant.  A second invocation of Ax--Schanuel would add no
information.

This point also prevents a circular argument.  Ax--Schanuel was used earlier
in the minimal-counterexample analysis leading to the circuit.  The final
local contradiction should use the already proved full-rank Jacobian, not
silently invoke the global theorem again without checking (3.2)--(3.3).

## 5. Why the present theta/Katz objects do not meet the criterion

The current system has several genuine pieces:

1. Note 521 gives a coherent Katz--Iwasawa `48 x 48` complex over a
   `59`-adic weight algebra.
2. Note 524 proves conditionally that a Mahler certificate, a unit
   complementary minor, and a unit determinant slope would give the local
   primitive module `A/(59D)`.
3. Notes 517--518 isolate the type of filtered Ext regulator needed to map
   the primitive theta line toward the framed circuit residual.

None supplies (2.1)--(2.3):

1. a `59`-adic weight disc is not the `m`-adic completion of the complex
   circuit germ;
2. successive Hensel precisions are arithmetic congruence levels, not jet
   truncations `R/m^(N+1)`;
3. a simple zero of `D` is an isolated transverse divisor, not unbounded
   multiplicity of one fixed complex ideal;
4. the module `A/(59D)` retains the vertical component `V(59)` and, by Note
   511, cannot be uniformly supported on the full exponential residual
   locus;
5. determinant lengths and zeroth Fitting ideals do not retain the primitive
   Ext filtration or produce a map to the circuit ring; and
6. changing weights, packet levels, or primes does not provide the exact
   base-change maps (2.4).

Thus even a successful execution of Note 524 would finish the analytic
theta line, not the formal-arc exit.

## 6. The single missing verifiable proposition

The remaining bridge can be stated without mentioning a speculative arc.

### Target 6.1 (horizontal adic Fitting transfer)

From one filtered theta/Katz object and one relative exponential Ext
correspondence, construct finite modules `H_N` over
`R_N=R/m^(N+1)` such that:

1. `H_(N+1) tensor R_N = H_N` with the filtered comparison maps compatible;
2. `J_N=Fitt_0(H_N)` is computed from the horizontal circuit-side cone,
   after removing rather than hiding every vertical `p`-torsion component;
3. the arithmetic theta gain gives a verified lower bound

\[
 \operatorname {length}R_N/(J_N+I_N)\ge L_N,qquad
 L_N\longrightarrow\infty.                                  \tag{6.1}
\]

Condition (6.1) is the minimal form.  The stronger, often easier-to-type
replacement is one exponent `a` with `I^aH_N=0` for every `N`, together with
unbounded `length(R_N/J_N)`.

This proposition is finitely auditable at every order: check the transition
matrix, compute the Fitting minors, add the known residual ideal, and compute
the Artin quotient length.  Its theorem content is uniformity in `N` and the
proof that the same filtered arithmetic class causes the lower bounds.

If Target 6.1 holds, (2.4)--(2.5) produce one coherent `H` and one fixed
`J`; (6.1) invokes Theorem 1.1 and gives a residual formal arc.  In the
selected circuit (4.2) then gives the contradiction immediately.  In a more
general circuit, one must additionally verify the Ax rank/dimension test of
Section 3.

## 7. Verdict

The logical chain is now exact:

```text
compatible horizontal modules H_N
  + unbounded intersection-Fitting lengths
       <=> fixed positive-dimensional residual intersection
       <=> nonconstant formal residual arc.
```

Only after the last line, and only with the independent inequality
`dim W<r+1`, does Ax--Schanuel give a contradiction.  For the actual simple
circuit, `I=m` replaces that final theorem by the elementary identity
`length R/m=1`.

The theta/Katz work currently stops before the first arrow: it has a coherent
arithmetic weight complex but no horizontal adic Fitting transfer to the
complex circuit truncations.  Proving Target 6.1, not accumulating more
finite Smith lengths or isolated Hensel roots, is the remaining verifiable
formal-arc proposition.
