# The finite-box amplitude-circuit complex misses logarithmic overflow

## 1. A literal relative symbol complex

Let

\[
 R_B=k[U,V]/(U^B,V^B),\qquad B=2L+1,
\]

and let (C_0) be the free (R_B)-module on amplitude faces (e_{ij}),
ordered lexicographically.  Let (C_1) have the three circuit families

\[
 Ye_{i+1,j}-Xe_{i,j+1},                                      \tag{1}
\]

\[
 e_{i,j+2}-2Ye_{i,j+1}+Y^2e_{i,j}-e_{i-1,j+1},              \tag{2}
\]

and its (X)-reflected analogue.  We tested two differentials:

1. the principal symbol (X=U, Y=V);
2. the exact in-box truncations
   (X=\log(1+U), Y=\log(1+V)pmod{(U^B,V^B)}).

For the penultimate face (e_{L,L-1}), quotient all earlier faces and retain
only relations supported in the same lex prefix.  This defines a concrete
relative (H_0), with no pivot choices.

## 2. Exact finite results

The two versions give identical dimensions:

\[
\begin{array}{c|rrrrrr}
L&1&2&3&4&5&6\\ \hline
\dim H_0&3&0&0&0&0&0\\
\dim K_L\text{ (actual)}&2&1&0&0&3&0.
\end{array}                                                 \tag{3}
\]

Thus this literal finite-box complex already fails at (L=1), and the
first new failure after its accidental zeros is (L=5).  In particular it
cannot explain the actual sequence

\[
 (2,1,0,0,3,0).
\]

Already for (L=2), the reflected relation with (i=0,j=1) has coefficient
one on (e_{2,1}) and all other faces earlier.  More generally, for
(L\ge3), relation (2) with (i=L,j=L-3) does the same for
(e_{L,L-1}).  It kills the entire target packet inside (R_B).  This is why
the naive complex predicts zero at (L=5),
contrary to the three actual boundary classes.

## 3. Why the exact truncated logarithm does not repair it

Inside (R_B),

\[
 \log(1+U)=U\left(1-U/2+U^2/3-\cdots\right)
\]

is (U) times a unit, and similarly for (V).  Replacing the principal
symbols by the truncated logarithms therefore changes neither the relevant
ideals nor (3).  The lost information is not a higher in-box log coefficient.

The missing term is the overflow beyond the source cap.  For a capped
polynomial (f(U)=\sum_{a<B}f_aU^a), its discarded logarithmic coefficients
are

\[
 [U^n]f(U)\log(1+U)
 =\sum_{a<B}{(-1)^{n-a+1}f_a\over n-a},\qquad n\ge B.       \tag{4}

These coefficients are then observed on the moving central Ferrers rows.
Setting (U^B=0) before applying that observation deletes (4), and turns the
genuine (L=5) three-class boundary homology into zero.

Hence the appropriate complex is not a Koszul complex over the Artinian box
ring alone.  It must be a mapping cone

\[
 C_1^{\rm box}\longrightarrow C_0^{\rm box}
 \longrightarrow C_{\rm exit},                              \tag{5}
\]

where (C_{\rm exit}) carries the Cauchy log-tail recurrence of Note 1347
and the central Ferrers observation.  The actual defect is homology of (5),
not of the first arrow by itself.  The fact that (K_6=0) is compatible with
this formulation: the exit differential can be injective at one degree and
have a three-dimensional kernel modulo the audited primes at the preceding
degree; no four-residue
formula follows from the circuit alone.

## 4. Verification

Run

```text
python tools/check-amplitude-circuit-ferrers-complex.py --max-L 6
```

The checker constructs both finite-box differentials over a large prime,
computes the relative (H_0), and verifies their equality.  It records the
actual nullities only for comparison; the actual values are independently
computed by the multilevel amplitude analyzers.
