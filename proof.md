# A counterexample to the Hilton–Zhao vertex-splitting conjecture

**Date:** 26 July 2026

## The conjecture

The Hilton–Zhao vertex-splitting conjecture says the following. Let $G$ be a connected, $\Delta$-regular, Class 1 graph on $n$ vertices, with $\Delta>n/3$. Replace one vertex $v$ by two adjacent vertices and partition $N_G(v)$ into two nonempty sets, one assigned to each new vertex. The resulting graph $G^*$ is conjectured to be $\Delta$-critical: it has chromatic index $\Delta+1$, but deleting any edge lowers its chromatic index to $\Delta$.

This formulation appears explicitly in Cao–Chen–Shan (2022) and Qi–Feng (2026). The latter still presents it as an open conjecture and proves the partial range $\Delta\ge (2n-2)/3$.

## Counterexample

Let $W=V_8$ be the Wagner graph. Its vertices are $0,1,\ldots,7$, and its edges are

\[
  i(i+1)\pmod 8\quad(0\le i<8),
  \qquad 04,15,26,37.
\]

It is connected and cubic. It is Class 1, as witnessed by the following partition of its edges into three perfect matchings:

\[
\begin{aligned}
M_1&=\{01,23,45,67\},\\
M_2&=\{07,12,34,56\},\\
M_3&=\{04,15,26,37\}.
\end{aligned}
\]

Thus $n=8$, $\Delta=3>8/3$, and every hypothesis on the base graph is satisfied.

Split vertex $0$ into adjacent vertices $x,y$, assigning neighbor $4$ to $x$ and neighbors $1,7$ to $y$. The split graph $H$ has edge set

\[
\begin{split}
E(H)=\{&12,23,34,45,56,67,\\
       &15,26,37,\\
       &x4,xy,y1,y7\}.
\end{split}
\]

The graph $H$ has nine vertices, maximum degree $3$, and thirteen edges. Each color class in a proper 3-edge-coloring could contain at most $\lfloor9/2\rfloor=4$ edges, so three colors could cover at most twelve edges. Hence $\chi'(H)>3$. Vizing's theorem gives $\chi'(H)\le4$, and therefore

\[
  \chi'(H)=4.
\]

Now delete the edge $e=26$, and write $Q=H-e$. In $Q$, precisely $x,2,6$ have degree $2$; every other vertex has degree $3$. Add a new vertex $z$ adjacent to $x,2,6$. The resulting cubic graph is the Petersen graph. For example, an isomorphism to the standard Petersen graph on vertices $0,\ldots,9$ is

\[
x\mapsto0, y\mapsto1, 1\mapsto2, 2\mapsto3, z\mapsto4,
4\mapsto5, 7\mapsto6, 5\mapsto7, 3\mapsto8, 6\mapsto9.
\]

We claim that $\chi'(Q)=4$. Suppose instead that $Q$ had a proper 3-edge-coloring. Its twelve edges would split into three matchings, each having at most four edges; consequently every color class would have exactly four edges. Each color would therefore be missing at exactly one vertex, and the three missing colors at the degree-2 vertices $x,2,6$ would be pairwise distinct. Color $zx,z2,z6$ with those respective missing colors. This extends the coloring to a proper 3-edge-coloring of the Petersen graph, which is impossible.

For completeness, the usual short proof of that last fact is this: in a 3-edge-coloring of a cubic graph, deleting any one color leaves a spanning 2-factor whose cycles alternate the other two colors, so every cycle is even. Every 2-factor of the Petersen graph consists of two 5-cycles (the Petersen graph has girth $5$ and no Hamiltonian cycle), a contradiction.

Thus $\chi'(Q)>3$, while Vizing's theorem again gives $\chi'(Q)\le4$. Hence

\[
  \chi'(H-e)=\chi'(Q)=4=\chi'(H).
\]

The edge $e$ is not critical. Therefore $H$ is not $3$-critical, contradicting the conclusion of the Hilton–Zhao vertex-splitting conjecture.

## Conclusion

The Wagner graph $V_8$, split at one vertex as above, is a counterexample to the Hilton–Zhao vertex-splitting conjecture as stated in the current literature.

## Sources and reproducibility

- X. Qi and Y. Feng, [*On the Hilton-Zhao vertex-splitting conjecture*](https://arxiv.org/abs/2605.18783), 2026.
- Y. Cao, G. Chen, and S. Shan, [*An improvement to the Hilton-Zhao vertex-splitting conjecture*](https://par.nsf.gov/servlets/purl/10325798), *Discrete Mathematics* 345 (2022), 112902.
- A. J. W. Hilton and C. Zhao, [*Vertex-splitting and chromatic index critical graphs*](https://doi.org/10.1016/S0166-218X(96)00125-4), *Discrete Applied Mathematics* 76 (1997), 205–211.

An independent executable verifier accompanies this note. It checks the explicit 3-edge-coloring of $V_8$, the allowed vertex split, the Petersen-graph isomorphism, and the chromatic-index assertions by exhaustive backtracking.
