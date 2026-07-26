# Literature and logic audit

## The 1997 paper already contains the counterexample

Hilton and Zhao state their Conjecture 1 on page 206:

> Let \(G\) be a connected regular Class 1 graph with
> \(\Delta(G)>\frac13|V(G)|\). Let \(G^*\) be obtained from \(G\) by splitting
> one vertex into two vertices. Then \(G^*\) is critical.

The printed final sentence actually says "\(G\) is critical" rather than
"\(G^*\) is critical." This is an evident typographical slip: the preceding
setup asks when the split graph \(G^*\) is critical, the subsequent lemmas and
Theorem 2 concern \(G^*\), and every later paper states the conclusion for
\(G^*\).

Immediately before the conjecture, the paper describes Figure 1:

- \(G^*\) is obtained from a cubic graph by splitting one vertex;
- \(G^*\) is not critical;
- \(G^*-pq\) is the Petersen graph with one vertex deleted and is
  3-critical.

Contracting the split edge \(uv\) in Figure 1 gives the Wagner graph \(V_8\).
This can be checked directly from the drawing or from the edge list in
[../proof.md](../proof.md).

For a complete check, label the five unlabeled vertices \(r_1,\ldots,r_5\)
so that the clockwise boundary order in the published figure is
\[
u,v,r_1,r_2,q,r_3,r_4,p,r_5.
\]
An isomorphism to the graph in [../proof.md](../proof.md) is
\[
u\mapsto y,\quad v\mapsto x,\quad r_1\mapsto4,\quad r_2\mapsto3,\quad
q\mapsto2,\quad r_3\mapsto1,\quad r_4\mapsto5,\quad p\mapsto6,\quad
r_5\mapsto7.
\]

The missing two observations are:

1. \(V_8\) is Class 1. Its twelve edges split into the perfect matchings
   \[
   \{01,23,45,67\},\quad
   \{07,12,34,56\},\quad
   \{04,15,26,37\}.
   \]
2. Its parameters satisfy the strict hypothesis:
   \[
   \Delta(V_8)=3>\frac{|V(V_8)|}{3}=\frac83.
   \]

Therefore Figure 1 is not merely an example showing that the constant \(1/3\)
cannot be reduced. It violates Conjecture 1 exactly as stated.

The paper's sentence after Figure 1 - that the example shows the \(1/3\)
constant "cannot be reduced significantly" - is the point at which the
counterexample was misclassified as a near-boundary obstruction.

## Gap in "Overfull implies vertex-splitting"

Theorem 2 of the 1997 paper claims that the Overfull Conjecture implies
Conjecture 1.

Its proof starts with a base graph \(G\), forms the split graph \(G^*\), deletes
an edge \(e\) not incident to the split vertices, and writes
\(G_1=G^*-e\). It then supposes \(G_1\) is Class 2 and invokes the Overfull
Conjecture on \(G_1\).

The exact sentence on page 208 is: "Then, according to the Overfull
Conjecture, \(G_1\) has an overfull subgraph \(H\) with
\(\Delta(H)=\Delta(G_1)=\Delta(G)\)." No degree hypothesis for the
\((n+1)\)-vertex graph \(G_1\) is checked before this invocation.

That invocation is not justified at the endpoint created by the split.
If \(G\) has \(n\) vertices, then \(G_1\) has \(n+1\) vertices. From
\(\Delta(G)>n/3\), one cannot infer

\[
\Delta(G_1)>\frac{n+1}{3}.
\]

For the explicit witness,

\[
n=8,\qquad |V(G_1)|=9,\qquad \Delta(G_1)=3,
\]

and therefore

\[
\Delta(G_1)=\frac{|V(G_1)|}{3},
\]

whereas the Overfull Conjecture requires a strict inequality. The conclusion
"according to the Overfull Conjecture, \(G_1\) has an overfull subgraph" does
not follow.

This explains why the counterexample does **not** by itself disprove the
Overfull Conjecture. The class-2 graph \(H-26\) lies exactly at the excluded
boundary \(\Delta=|V|/3\).

## What the later papers prove

At least five papers directly state, discuss, or advance the named
vertex-splitting conjecture:

| Year | Work | Relevant contribution |
|---|---|---|
| 1997 | Hilton-Zhao, [original paper](https://doi.org/10.1016/S0166-218X(96)00125-4) | States the conjecture, includes Figure 1, and claims the Overfull implication. |
| 2002 | Zi-Xia Song, ["A further extension of Yap's construction"](https://doi.org/10.1016/S0012-365X(01)00230-8) | Repeats the conjecture and Figure 1; proves a special case with additional hypotheses. |
| 2022 | Cao-Chen-Shan, ["An improvement to the vertex-splitting conjecture"](https://arxiv.org/abs/2103.05171) | Proves the high-degree range \(\Delta\ge 3n/4\). |
| 2025/26 | Chen-Cao, ["Short Brooms in Edge-chromatic Critical Graphs"](https://arxiv.org/abs/2512.07252) | Proves another high-degree range, stated as \(\Delta\ge 2(n-1)/3\). |
| 2026 | Qi-Feng, ["On the Hilton-Zhao vertex-splitting conjecture"](https://arxiv.org/abs/2605.18783) | Independently presents the conjecture as open and proves \(\Delta\ge(2n-2)/3\). |

The Wagner witness has base ratio \(\Delta/n=3/8\), so it does not contradict
the later high-degree theorems. It contradicts only the full conjecture down to
the claimed \(n/3\) threshold.

The 2002 paper is particularly revealing: it again prints the same noncritical
graph, says that it is obtained by splitting a vertex of a cubic graph, and
describes it as evidence that the \(1/3\) constant cannot be reduced. As in
1997, it does not check that contracting the split edge gives a Class 1 Wagner
graph already satisfying \(3>8/3\).

## Bottom line

- The Hilton-Zhao vertex-splitting conjecture is false as stated.
- The original paper's own Figure 1 supplies the counterexample once its
  contracted base graph is identified and 3-edge-colored.
- The claimed proof that the Overfull Conjecture implies the vertex-splitting
  conjecture has a strict-inequality/domain gap.
- This does not settle the Overfull Conjecture.
- The published high-degree partial theorems remain unaffected.
