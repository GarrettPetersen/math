# Wagner-graph counterexample to the Hilton-Zhao vertex-splitting conjecture

This repository gives a nine-vertex counterexample to the Hilton-Zhao
vertex-splitting conjecture. The construction is hand-checkable and is accompanied
by a complete paper and two independent exhaustive verification paths.

![The counterexample, from the Wagner graph to a noncritical split graph](assets/counterexample-diagram.png)

## Paper

The full ten-page manuscript is available as:

- [compiled PDF](output/pdf/hilton-zhao-counterexample.pdf);
- [LaTeX source](paper/hilton-zhao-counterexample.tex);
- [BibTeX database](paper/references.bib).

In addition to the counterexample, the paper:

- proves directly that the split graph is not critical;
- identifies it with Figure 1 of Hilton and Zhao's 1997 paper;
- isolates the strict-inequality gap in the claimed deduction from the
  Overfull Conjecture;
- proves the repaired conditional implication with
  \(\Delta>(n+1)/3\);
- audits which later literature claims require correction; and
- verifies that order eight is the minimum possible base order.

To rebuild the PDF with [Tectonic](https://tectonic-typesetting.github.io/):

```console
cd paper
tectonic --outdir ../output/pdf hilton-zhao-counterexample.tex
```

## Result

Let \(W=V_8\) be the Wagner graph. It is a connected cubic Class 1 graph on
eight vertices, so

\[
\Delta(W)=3>\frac{8}{3}.
\]

Split vertex \(0\) into adjacent vertices \(x,y\), assigning \(4\) to \(x\)
and \(1,7\) to \(y\). Call the resulting graph \(H\). It has nine vertices,
maximum degree three, and thirteen edges. Consequently

\[
\chi'(H)\ge
\left\lceil\frac{13}{\lfloor 9/2\rfloor}\right\rceil=4.
\]

By Vizing's theorem, \(\chi'(H)\le4\), so \(\chi'(H)=4\).

Delete edge \(26\). Adding a new vertex \(z\) adjacent to the three degree-two
vertices \(x,2,6\) turns \(H-26\) into the Petersen graph. A 3-edge-coloring
of \(H-26\) would extend to a 3-edge-coloring of the Petersen graph, which is
impossible. Hence

\[
\chi'(H-26)=4=\chi'(H).
\]

Thus \(26\) is not a critical edge, \(H\) is not edge-chromatic critical, and
the conjecture is false as stated.

The complete proof, including the explicit edge sets, 3-edge-coloring of the
Wagner graph, and Petersen isomorphism, is in [proof.md](proof.md).

## Reproduce the verification

The verifier uses only the Python standard library:

```console
$ python3 verify.py
VERIFIED
Wagner graph: connected cubic Class 1, n=8, delta=3 > 8/3
Split graph H: chromatic index 4
H - edge(2,6): Petersen graph minus one vertex, chromatic index 4
Therefore edge(2,6) is noncritical and H is a counterexample.
```

It independently checks:

- connectedness and cubic regularity of \(V_8\);
- the displayed three-edge-coloring;
- the vertex split and every stated edge set;
- nonexistence of a 3-edge-coloring, and existence of a 4-edge-coloring, for
  \(H\), \(H-26\), and the Petersen graph;
- the explicit isomorphism obtained after restoring the deleted Petersen
  vertex.

The discovery program is preserved as [search.py](search.py). It searches
regular Class 1 graphs and all vertex splits using a SAT edge-coloring test.
It requires NetworkX and python-sat:

```console
python3 -m pip install -r requirements-search.txt
```

The minimality verifier uses NetworkX's graph atlas and checks every
admissible base graph of order below eight, every canonical vertex split, and
every edge deletion:

```console
$ python3 -m pip install -r requirements-minimality.txt
$ python3 verify_minimality.py
MINIMALITY VERIFIED
Admissible base graphs of order < 8: 6
Canonical vertex splits tested: 184
Split-graph isomorphism types: 10
Every split graph is delta-critical.
Therefore the Wagner witness has minimum possible base order 8.
```

## Why the original paper did not catch it

The same graph already appears as Figure 1 in Hilton and Zhao's 1997 paper.
The paper explicitly says that it is not critical and that deleting \(pq\)
leaves the Petersen graph minus a vertex. Contracting the displayed split edge
recovers \(V_8\).

The paper nevertheless treats the example as evidence that the constant
\(1/3\) cannot be lowered. But the base graph has
\(3>8/3\), so the example is already inside the conjecture's stated range.

There is also a precise gap in the claimed implication from the Overfull
Conjecture. The proof applies that conjecture to \(G^*-e\), a graph of order
nine and maximum degree three. Its required strict hypothesis fails:

\[
3=\frac{9}{3},\qquad\text{not}\qquad 3>\frac{9}{3}.
\]

See [notes/literature-audit.md](notes/literature-audit.md) for page references,
the later literature, and the separation between this counterexample and the
still-open Overfull Conjecture.

## Repository contents

- [output/pdf/hilton-zhao-counterexample.pdf](output/pdf/hilton-zhao-counterexample.pdf) -
  compiled research paper;
- [paper/hilton-zhao-counterexample.tex](paper/hilton-zhao-counterexample.tex) -
  complete LaTeX manuscript;
- [paper/references.bib](paper/references.bib) - BibTeX references;
- [proof.md](proof.md) - complete mathematical proof;
- [verify.py](verify.py) - dependency-free exhaustive verification;
- [verify_minimality.py](verify_minimality.py) - exhaustive minimum-order
  verification;
- [requirements-minimality.txt](requirements-minimality.txt) - tested
  dependency for the minimum-order verification;
- [graph_tools.py](graph_tools.py) - shared edge-coloring utilities;
- [search.py](search.py) - SAT search used to find the witness;
- [assets/counterexample-diagram.png](assets/counterexample-diagram.png) -
  publication/social-media diagram;
- [assets/diagram-source.html](assets/diagram-source.html) - editable rendered
  diagram source;
- [assets/qa](assets/qa) - feed, mobile, and thumbnail legibility checks;
- [notes/literature-audit.md](notes/literature-audit.md) - audit of the 1997
  argument and subsequent papers;
- [references/README.md](references/README.md) - primary-source citation,
  retrieval information, and checksum;
- [notes/social-thread.md](notes/social-thread.md) - a self-contained proposed
  X thread.

## Primary references

- A. J. W. Hilton and C. Zhao,
  ["Vertex-splitting and chromatic index critical graphs"](https://doi.org/10.1016/S0166-218X(96)00125-4),
  *Discrete Applied Mathematics* 76 (1997), 205-211.
- Y. Cao, G. Chen, and S. Shan,
  ["An improvement to the vertex-splitting conjecture"](https://arxiv.org/abs/2103.05171),
  *Discrete Mathematics* 345 (2022), 112902.
- X. Qi and Y. Feng,
  ["On the Hilton-Zhao vertex-splitting conjecture"](https://arxiv.org/abs/2605.18783),
  2026.

This repository is a reproducible research record, not a substitute for
independent mathematical review.
