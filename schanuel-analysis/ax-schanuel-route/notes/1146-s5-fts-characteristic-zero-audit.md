# The `s=5` FTS obstruction is currently finite-field certified only

The exact `s=2,3,4` sparse certificates verify the proposed finite-terminal
support statement through page four.  At `s=5`, with `B=41` and `R=72`, the
full retained interface consists of all lower rows `q<B`, all old-wall rows
`B<=q<B+5` (deficits `2,...,71`, excluding the target), and current rows
`q=B+5`, deficits `2,...,11`.

For both primes `1000003` and `1000033`, the retained row space has rank
`2067`, while adjoining the direct FTS vector

\[
R_{B,2}+4e_{(40,0,0,4)}
\]

has rank `2068`.  The four residual coordinates from the complete-diagonal
quotient each represent the same one-dimensional quotient direction.

This is a robust two-prime obstruction, but it is not yet a characteristic
zero theorem: no rational left-annihilator or characteristic-zero rank upper
bound has been obtained.  The resumable CRT attempt is
`tools/reconstruct-s5-fts-separator.py`; after 20 primes (399 modulus bits)
the canonical nullvector has stable pivot pattern, free coordinate `2949`,
and support `1255`, but 379 coordinates still fail rational reconstruction.
The script therefore correctly stops short of declaring `FTS(5)` false over
`Q`.

Accordingly, the rigorous status is: FTS holds for `s<=4`; `s=5` is
obstructed modulo two good primes and remains under characteristic-zero
audit.  The unconditional terminal logarithm/coloop statement is unaffected.
