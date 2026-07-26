# Publication checklist

## Recommended route

1. Post a versioned preprint to arXiv after the independent proof audit.
2. Archive the exact code and manuscript release in Zenodo and add its DOI.
3. Submit to *Discrete Applied Mathematics* as a **Note**.
4. If the fit is declined, submit to *Discrete Mathematics* as a short
   communication or research article.

The first target is a strong fit because it published the 1997 paper being
corrected, and its current author guide defines a Note as a self-contained
original article of at most ten pages. The present manuscript is ten pages.

Official guidance:

- *Discrete Applied Mathematics* author guide:
  https://www.sciencedirect.com/journal/discrete-applied-mathematics/publish/guide-for-authors
- *Discrete Mathematics* journal page:
  https://www.sciencedirect.com/journal/discrete-mathematics
- arXiv submission help:
  https://info.arxiv.org/help/submit/index.html
- Zenodo GitHub integration:
  https://help.zenodo.org/docs/github/enable-repository/

## Completed repository checks

- [x] The dependency-free verifier passes.
- [x] The minimum-order verifier passes with NetworkX 3.6.1.
- [x] The PDF has been rendered and visually checked page by page.
- [x] The conjecture statement and recent degree ranges have been checked
  against the 2022, 2025, and 2026 papers.
- [x] The Overfull Conjecture's original 1986 citation has been corrected.
- [x] Submission highlights and a cover-letter draft are present.
- [x] The AI disclosure identifies the tool, its uses, human review, and
  author responsibility.

## Required before public submission

- [ ] Have at least one graph-edge-coloring expert audit the proof, especially
  Lemma 3.2 and Theorem 5.2.
- [x] Verify the page-specific claims against a retained copy of the 1997
  article, including the complete isomorphism of its Figure 1.
- [ ] Add the author's durable email address and full postal address required
  by the target journal; add an ORCID if available.
- [ ] Decide whether to keep the broad literature audit in the journal version
  or move some of it to an appendix.
- [ ] Create a signed or annotated release tag for the submitted version.
- [ ] Choose and add a license for the verification code and repository
  materials; public visibility alone does not grant reuse rights.
- [ ] Mint a Zenodo DOI and replace the bare repository link with a citation to
  the archived release while retaining the live repository link.
- [ ] Add a `CITATION.cff` file after the release DOI and final author metadata
  are known.
- [ ] Choose the arXiv license and complete any endorsement requirement.
- [ ] Rebuild the PDF from a clean checkout and confirm there are no LaTeX
  warnings, missing references, or overfull boxes.
- [ ] Run both verification commands from a clean environment.
- [ ] Check every highlight is at most 85 characters for the Elsevier form.
- [ ] Replace any cover-letter statements that no longer match the submission
  state, especially exclusivity and preprint/archive details.

## Courtesy and priority

Before or immediately after posting the preprint, send a concise private note
with the manuscript to the original authors and to the authors of the recent
vertex-splitting papers. This is a professional courtesy and may produce a
valuable independent check; it should not substitute for establishing a clear,
versioned public record.
