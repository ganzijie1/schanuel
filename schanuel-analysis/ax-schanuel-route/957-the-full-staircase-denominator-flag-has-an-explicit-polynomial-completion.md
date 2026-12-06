# The full-staircase denominator flag has an explicit polynomial completion

Status: THEOREM for the all-rank flag-preserving maps; BARRIER for a split
theta block; TARGET for a nonzero filtered Yoneda cross-class.

In the divided-power basis e_j=z^j/j!, let

    A_full(x)_(i,j)=x^(j-i)/(j-i)!  for j>=i

be the full derivative-translation matrix, and let

    T_(i,j)=(-1)^(i-j) binom(i,j)  for i>=j

be truncated multiplication by exp(-z). Both are triangular with diagonal
one. Put

    S_n(x)=A_full(x) T.

The denominator/Hermite block B(x) of Note 951 is exactly the first s rows
of S_(2s)(x). Moreover S_n and S_n^(-1) lie in GL_n(Q[x]) and have
determinant one.

For arbitrary s by s blocks C,D,E define

    W(x)=S_n(x)^(-1) [ C 0 ; D E ] S_n(x).           (1.1)

Then

    B(x)W(x)=C B(x),                                (1.2)

so W supplies the asymmetric filtered chain map required by Note 956 at
every staircase size. The polynomial identity and determinant
det(W)=det(C)det(E) are checked through n=8 in
`tools/check_full_staircase_flag_completion.py`.

This closes the purely algebraic flag-completion problem: no Quillen--Suslin
argument or growing chart denominator is needed. It also makes the remaining
obstruction precise. If D is filtered-null or the extension splits, equation
(1.1) is merely a conjugated block diagonal map and det(E) is an external
theta factor whose product-formula gain is neutral. A useful construction
must map the primitive Katz--Bockstein class into D and prove that its class
in the Airy/Padé filtered Ext quotient is nonzero and nonunit. The determinant
identity alone cannot see this cross-class.
