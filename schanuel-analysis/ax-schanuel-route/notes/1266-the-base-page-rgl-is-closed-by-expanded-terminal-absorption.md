# The base-page RGL is closed by expanded terminal absorption

The terminal injection left open in Note 1196 now follows without the
growing simultaneous Schur determinant.  It is the composition of one
rational Ferrers surjection and one unit Hermite suspension.

Put

\[
                         s=q+1,
 \qquad                  h=2q+1=2s-1.              \tag{1}
\]

## 1. Terminal injection

Note 1263 constructs first-Hermite outputs which

1. vanish on every row `Q<B-2`;
2. lie in the expanded rational terminal space `\mathcal E_s^+`;
3. project surjectively onto
   \[
   \mathcal E_s={(Q,d):Q=B-2,B-1,\ 2\le d\le4s-1\}.
   \]

Note 1265 proves

\[
                         \mathcal E_s^+
                         \subseteq\operatorname{im}V_0.             \tag{2}
\]

Therefore every output in the Hermite family is also a rational output,
and hence is in the actual common image

\[
                         W_{s,1}=\operatorname{im}V_0
                                  \cap\operatorname{im}V_1.         \tag{3}
\]

Surjectivity of its projection to `\mathcal E_s` proves

\[
 \dim\{y\in W_{s,1}:y|_{Q<B-2}=0\}
 \ge\dim\mathcal E_s=8s-4=4(2q+1).                 \tag{4}
\]

This is exactly the terminal-packet injection required in Section 4 of
Note 1196.  The extra two coordinates in `\mathcal E_s^+` are harmless:
they are used only to match the unavoidable first-Hermite high tail, while
linear independence is read from projection to `\mathcal E_s`.

## 2. Total overlap

The balanced attachment theorem of Notes 1243--1249 proves the quotient
profile required in Note 1200.  Inserting the proved pure rational,
interior, and attachment ranks gives

\[
                         \dim W_{s,1}=4s(2s-1).      \tag{5}
\]

In particular (5) supplies the total-overlap upper bound of Note 1196.
Combining (4)--(5), the low trace has dimension at most

\[
 4s(2s-1)-(8s-4)
 =4(s-1)(2s-1)
 =4q(2q+1).                                         \tag{6}
\]

The head unit packets of Notes 1197--1199 give the reverse inequality.
Consequently

\[
 \boxed{R_{q+1,q}(2)=4q(2q+1)}                     \tag{7}
\]

for every `q>=1`.  Thus the base-page `g=2` case of RGL is proved.

## 3. What this does and does not finish

This closes the base page only.  The full local RGL still requires the
ambient Hermite peeling step of Notes 1251, 1253, and 1255: the
page-to-page shifted pivot map must be proved unitriangular after guard
elimination.  The arithmetic identities and pivot shift are known, but
that support theorem is not yet complete.

After all-height RGL, the global positive-capacity/height bridge and the
final Ax--Schanuel exceptional-intersection contradiction still remain.
Therefore (7) is a genuine local theorem, not a proof of Schanuel's
conjecture by itself.

## 4. Verification ledger

The ingredients can be replayed with

```text
python tools/check-v0-terminal-ferrers-profile.py 2 3 4 5 6 7 8 9 10
python tools/check-v1-terminal-suspension-isomorphism.py --max-s 12
python tools/check-expanded-v0-terminal-surjectivity-modp.py 2 3 4
python tools/check-expanded-terminal-unit-endpoint.py 2 3 4 5 10 20
```

The arbitrary-order proof is the two-sided Ferrers theorem of Note 1210,
the exact identities of Note 1263, and the unit endpoint (9) of Note 1265;
the finite checks verify their placement in the original coefficient
matrix.

