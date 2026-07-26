# Proposed self-contained X thread

## Post 1

A 29-year-old graph-theory conjecture is contradicted by the same graph printed
in the paper that proposed it.

Hilton-Zhao (1997) conjectured that splitting any vertex of a connected
\(\Delta\)-regular Class 1 graph with \(\Delta>n/3\) always produces a
\(\Delta\)-critical graph.

Here is a 9-vertex counterexample:

[Attach `assets/counterexample-diagram.png`.]

## Post 2

Take the Wagner graph \(V_8\): the 8-cycle plus opposite edges
\(04,15,26,37\). It is cubic and Class 1, witnessed by the three color classes

\[
\{01,23,45,67\},\quad
\{04,12,37,56\},\quad
\{07,15,26,34\}.
\]

Thus \(n=8\) and \(\Delta=3>8/3\), exactly satisfying the conjecture's
hypotheses.

## Post 3

Split vertex \(0\) into adjacent \(x,y\), sending neighbor \(4\) to \(x\) and
neighbors \(1,7\) to \(y\). Call the result \(H\).

\(H\) has 9 vertices and 13 edges. Three matchings cover at most
\(3\lfloor9/2\rfloor=12\) edges, so \(\chi'(H)\ge4\). By Vizing's theorem,
\(\chi'(H)\le4\). Hence \(\chi'(H)=4\).

## Post 4

Now delete edge \(26\). The degree-2 vertices of \(H-26\) are \(x,2,6\).
Adding a new vertex \(z\) adjacent to all three produces the Petersen graph.

Any 3-edge-coloring of \(H-26\) would have distinct missing colors at
\(x,2,6\), and would therefore extend across \(zx,z2,z6\) to a 3-edge-coloring
of Petersen - impossible.

So \(\chi'(H-26)=4=\chi'(H)\). Edge \(26\) is not critical, contradicting the
conjecture.

## Post 5

The striking part: \(H\) is Figure 1 of Hilton-Zhao's original paper. The paper
even says the figure is not critical and that deleting \(pq\) leaves Petersen
minus a vertex. But it treats the example only as showing that the \(1/3\)
constant cannot be lowered.

Contracting the displayed split edge gives \(V_8\), which is Class 1 and has
\(3>8/3\). So their figure is already inside the conjectured range.

## Post 6

There is also a precise error in their claim that the Overfull Conjecture
implies this one.

Their proof applies Overfull to \(G^*-e\). In this example that graph has 9
vertices and maximum degree 3, so

\[
\Delta=3=9/3,
\]

not the strict \(\Delta>|V|/3\) required by Overfull. The implication cannot be
invoked at the boundary.

This falsifies the Hilton-Zhao vertex-splitting conjecture, **not** the Overfull
Conjecture.

Proof and executable verifier: https://github.com/GarrettPetersen/math
