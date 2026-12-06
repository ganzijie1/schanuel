# Newton coordinates do not yet localize the L=5 amplitude relations

## 1. Direct construction of the Newton matrix

For a Newton order `a`,

\[
 (e^X-1)^a=a!\sum_{p\ge a}S(p,a){X^p\over p!}.   \tag{1.1}
\]

Consequently the original entry formula for a node `(u,v)` can be changed
to the tensor Newton entry simply by replacing

\[
 {u^p\over p!}{v^s\over s!}
 \quad\hbox{with}\quad
 {a!S(p,a)\over p!}{b!S(s,b)\over s!}.           \tag{1.2}
\]

The multilevel checker now implements (1.2) directly.  In degrees one and
two it was also compared entry by entry with the node matrix multiplied by
the inverse tensor-Pascal transform; the matrices agree exactly.

## 2. The L=5 certificate survives unchanged

In Newton coordinates the fixed multilevel packets have the same three
ranks as in node coordinates modulo each audited prime:

\[
 \operatorname {rank}(\hbox{non-top})=4232,\qquad
 \operatorname {rank}(\hbox{single tower})=4237,\qquad
 \operatorname {rank}(\hbox{repaired tower})=4240.               \tag{2.1}
\] 

The repaired full-rank statement lifts to characteristic zero.  The two
rank deficiencies do not lift merely from modular data and still require
exact rational relations or filtered-circuit homology.

This is expected from the unitriangular prefix theorem of Note 1338, but
the direct calculation independently audits the orientation of the Pascal
transform and the Stirling normalization.

## 3. Newtonization is not the missing localization

The augmented RREF gives a decisive negative result.  In the raw node
basis, each rejected suffix column uses 4103 coordinates and all 35
non-top faces.  After facewise Newtonization, each still uses 4015
coordinates and all 35 faces.  Thus the relation remains globally dense.

This separates two operations which had been easy to conflate:

1. the tensor Newton transform resolves repeated grid nodes and protects
   lex prefixes;
2. the amplitude Smith transform of Note 1341 resolves propagation between
   successive faces.

The first operation does not perform the second.  In particular, a generic
RREF taken after Newtonization destroys the sparse chain presentation one
hopes to expose.

## 4. Correct next computation

The next finite symbolic audit must proceed in the structured order

\[
 \text{Newton packets}
 \longrightarrow \text{adjacent-channel exterior coordinates}
 \longrightarrow \text{earlier-face quotient}
 \longrightarrow \text{diagonal endpoint homology}.             \tag{4.1}
\]

The formal channel transfer has the elementary factorization

\[
 \begin{pmatrix}1&W\\1&1\end{pmatrix}
 \sim\operatorname {diag}(1,1-W)                  \tag{4.2}
\]

but the actual pair of allowed amplitude columns has Casoratian

\[
 E_mO_{m+1}-O_mE_{m+1}=(1-W)^m.                  \tag{4.3}
\]

Thus one must carry the adjacent-column exterior reduction through the
amplitude filtration before choosing a complement.  The nontrivial blocks
are finite higher-difference chains, and the unmatched endpoint **jets**
determine the tower profile.  The dense supports above show why extracting
arbitrary nullspace vectors first cannot prove that count.

## 5. Verification

Run

```text
python tools/check-multilevel-amplitude-tower.py --basis node
python tools/check-multilevel-amplitude-tower.py --basis newton
```

Each command uses one augmented elimination.  The second command constructs
the Newton matrix from (1.2), rather than transforming a previously reduced
matrix.
